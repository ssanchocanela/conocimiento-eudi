---
tema: Modelo de confianza, trusted lists y registros de Relying Party
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: ETSI TS 119 602 V1.1.1; ETSI TS 119 475; ISO 18013-5; OpenID4VCI/OpenID4VP
actualizado: 2026-11-12
responsable: (por asignar)
tags: [trust, trusted-lists, lote, lotl, rpac, wrpac, rprc, status-list, cebsi, aead]
capa: interno             # interno | curado
---

# Modelo de confianza, trusted lists y registros de Relying Party

## En una frase
Cómo el stack (CEBSI dev + AEAD + wallet EUDI de referencia) decide en quién confiar: qué listas de confianza (LoTE/LoTL) se consumen, dónde viven los certificados de acceso (RPAC/WRPAC) y de registro (RPRC) de un Relying Party, y qué desajustes de modelo de confianza rompen la emisión/presentación hoy.

## Contexto / dónde encaja
Toca tres piezas que suelen confundirse y viven en sitios distintos del despliegue:
- **Trust list / anclas** → son **config** (configmaps): lo que el AS/issuer/verifier consideran raíces de confianza.
- **RPAC/WRPAC** (certificado de acceso de un Relying Party / wallet-RP) → **material de keystore** (secrets P12).
- **RPRC** (certificado de registro, en el `issuer_info`/`registration_cert`) → **dato en BD** del issuer, no hay knob de config.

Se relaciona con el flujo PDI (presentación durante emisión) y con la validación de la WIA (atestación de instancia de wallet) y de la status list de revocación. Ver también las notas internas de PDI/mDL y de firma mdoc por credencial en la memoria del proyecto.

## Cómo funciona (lo real, no la teoría)

### Dónde se configura cada pieza (entorno `cebsi-aks-dev`, ns `eaa-provider`)
- **Trust list (AS pre-auth)**: cm `pre-authorized-code-authorization-server-config`, claves `PROVIDER_TRUST_LIST_DATA` / `PROVIDER_TRUST_LIST_FORMAT`. Hoy apunta a `int-list-cd.redsara.es/whitelists/LOTE|LOTL/...` (`etsi_lote`/`etsi_lotl`). **`MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true`** → hoy NO valida de verdad.
- **Trust list (issuer)**: cm `issuer-config`, claves `WP_TRUST_LIST_DATA` / `WP_TRUST_LIST_FORMAT` / `FALLBACK_TRUSTED_WALLET_PROVIDER` (fallback `classpath:trusted-wallet-providers.json` empaquetado en el jar). **`MOCK_KA_TRUST_CHAIN_ENABLED=false` y `MOCK_WIA_TRUST_CHAIN_ENABLED=false`** → el issuer SÍ valida trust.
- **Trust anchors (verifier)**: cm `verifier-trust-anchors` montado en `/trust-anchors`, PEMs inline (`eudi-pid-issuer-ca-02-eu.pem`, `...-ut.pem`). El resolver `TrustAnchorResolverUtils` soporta **inline** (claves `trust_anchors` / `trusted_certificates` / `root_certificates`) y formatos LoTE (`etsi_lote`, `es_wp_lote`, `es_eaaprovider_lote`).
- **Publicación de listas**: no hay `nginx-whitelists` en el clúster; las listas se sirven externas en `int-list-cd.redsara.es`.

### RPAC / WRPAC (Wallet-Relying Party Access Certificate)
- Material como **P12 en secret**. En `eaa-provider`: `secret-eaa-provider-wrpac-keystore` (+ `-pass`, `-key-pass`), creados pero **aún no montados** por ningún deployment. El issuer sí monta `pid-provider-wrpac-keystore` → `/etc/keystores/ntres-localpidprovider001-wrpac.p12`, con keystore firmante `/etc/keystores/pid-provider-chained.p12`. En `pid-provider`: `secret-pid-wrpac-keystore`.
- La **validación de un RPAC entrante** se hace contra las anclas de la CA de acceso (trust anchors / LoTE de access-cert providers).

### RPRC (Registration Certificate)
- Vive en el `issuer_info` / `registration_cert` del metadata del issuer. Lo construye `WellKnownService.createIssuerInfo` a partir de la entidad `RegistrationCertificate` (`es.aead.carteradigital.lib.database...`), campos **`dataset`** (JSON) + **`cert`** (bytes), ligada a cada `CredentialConfiguration`. **No hay clave en `issuer-config`** para esto (comprobadas las 47). Si sale vacío → WARN `No registrar dataset found...` → metadata sin `issuer_info` → la app de Cartera Digital lo rechaza.

### App Cartera Digital (Flutter) — código, no config
- Namespaces `cd-*` vacíos. La capa de confianza *legacy* (whitelists) solo valida `x509_hash` (SHA-256 de `x5c[0]` vs `client_id`); no PKIX/revocación/anclaje. Validación "de verdad" de RPAC/RPRC en la app = **GAP-083** (modelo objetivo `TrustFrameworkOrchestrator`, `AccessCertificateValidator`, `RegistrationCertificateValidator`, RNPU).

### Listas de confianza de la CE (DEV / Launchpad) y artefactos AEAD
Contra `https://development.trust.tech.ec.europa.eu/lists/eudiw/` hay 5 listas (**wallet-providers, pid-providers, wrpac-providers, wrprc-providers, mdl-providers**), todas **firmadas por la Comisión** (JAdES/JWS RS512, `CN=TEST European Commission`), firma OK y vigentes (`NextUpdate` ~abril 2027).
- Se validó por artefacto AEAD: buen formato, vigencia, encadenamiento a un **anchor notificado** (`openssl verify -partial_chain -purpose any`, confirmado por **AKI↔SKI**) y, para los RPRC, la **firma propia del JWT (ES384)**.
- Resultado: los 8 artefactos (RPRC×3, RPAC×3, Firma PID, Firma Wallet) son de confianza y bien formados. RPRC encadenan a `AC FNMT EUDIWRPRC PROVIDER SW TEST`; RPAC a `AC FNMT EUDIWRP TEST`.

## Qué dice la norma vs qué hacemos nosotros
- **Formato LoTE conforme (ETSI TS 119 602 V1.1.1)**: `LoTELegalNotice` "shall be multilingual character strings" (§6.3.11, §6.1.4) → objeto `{value, lang}` con tag RFC 5646, no string plano. CEBSI emite el formato **conforme**; es la lib de la wallet la que lo modela como `String` (no conforme). Ver Gotchas.
- **RPRC (ETSI TS 119 475)**: JWS compacto `typ=rc-wrp+jwt`, `alg=ES384`, `cty=b64`; `srv_description` como **array de objetos**; `x5c` con solo la CA firmante (la raíz no viaja porque la CA ya es anchor).
- **Validación estricta vs atajo de la referencia**: el verifier (Kaytrust/stack FNMT) exige que el firmante de la token-status-list de una atestación de *wallet-provider* sea un servicio de revocación de *wallet-provider* notificado en la LoTE; la **wallet de referencia EUDI** firma esa status-list con el **DS del emisor** (`PID Issuer CA - UT 02`), compartiendo infra de firma. Ambas posturas tienen base → punto de interop a aclarar, no mala config nuestra.
- **Mocks de TEST**: hoy se relaja la validación de trust-chain de wallet-provider con flags mock (ver Gotchas). Es relajación de test, no el modo conforme.
- **Revocación**: no comprobada (hosts FNMT dev internos no accesibles). Por norma debería validarse; aquí queda pendiente.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El redeploy revierte los flags mock a `false`.** Tras cada despliegue hay que reaplicar: `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true` en `pre-auth` y `auth-server-pid`; `MOCK_WIA_TRUST_CHAIN_ENABLED=true` y `MOCK_KA_TRUST_CHAIN_ENABLED=true` en `issuer`. Estos flags omiten el trust-chain de wallet-provider **incluida la confianza de la status-list**.
- **El fallo de WIA "Attestation status list is not trusted" NO es mala config.** Todo el verdict es VALID salvo `status`: la cadena de la WIA (`trust_chain`) es de confianza; el único desacuerdo es **quién firma la revocación** de la WIA. La status-list referencia `issuer.eudiw.dev` firmada por `PID DS - 003 → PID Issuer CA - UT 02`, que no encadena con ninguna CA `...CA02 * Revocation` de la LoTE `wallet-providers`.
- **La wallet de referencia rompe al parsear trust lists conformes** (`JsonDecodingException: Expected JsonPrimitive, but had JsonObject at $.LoTELegalNotice`). El bug está en la **lib** `eudi-lib-kmp-etsi-1196x2` (`PolicyOrLegalNotice.LegalNotice.legalNotice: String`), que debería ser `MultilanguageString`. Reproducido con `etsi-119602-*:0.4.0-alpha.4` (repro Kotlin en `wrpac-repro/`). **No "arreglar" convirtiendo la lista a string plano: eso la vuelve no-conforme.** Interop ahora: (A, recomendada) omitir `PolicyOrLegalNotice` (es opcional), o (B) sustituir por `LoTEPolicy` (URI multilingüe). Ambas conformes y parseables.
- **Bug secundario silencioso**: la lib espera `PointerToOtherLoTE` (singular); las listas reales emiten `PointersToOtherLoTE` (plural) → el puntero se **ignora en silencio**.
- **WRPAC bloqueaba compartir el PID** (`InvalidJarJwt(cause=Untrusted x5c)`) porque cada `ServiceInformation` de `WRPACProviders.jwt` **no** incluía `ServiceInformationExtensions.ServiceUniqueIdentifier` (que `WalletProviders.jwt` sí lleva, p. ej. `urn:eudi:wallet-solution:aead-test-wallet`). Sin ese campo no se cargan anchors → x5c del verifier `Untrusted`. Fix: añadir `ServiceUniqueIdentifier` (p. ej. `urn:eudi:wrpac:fnmt-test-wrp-access-cert-issuer`) a cada servicio y **regenerar + re-firmar** el `.jwt` con la **misma clave** que `WalletProviders.jwt` (`x5t#S256 = BGTTjvqb2CPQC24GGpEqxi1VuA19OROqLdVqS5Rce1g`). No es hot-compile: es contenido de trust list firmado, requiere la clave de firma de las trust lists.
- **`openssl verify` por defecto falla estos certs por chequeo de propósito (EKU)**; con `-purpose any` verifican OK. El encadenamiento real se confirma por **AKI↔SKI**, no por el `verify` directo.
- **Los 3 RPAC ECC (.p12) requieren `openssl ... -legacy`** (PBE antiguo; con OpenSSL 3 sin `-legacy` → `error:0308010C`). Los P12 "Firma" traen leaf+CA+raíz (3 certs).
- El issuer con mocks a `false` **valida de verdad** contra la lista: si la trust list/CA inyectada es incorrecta, la emisión falla directamente.

## Preguntas abiertas / sin confirmar
- **Revocación sin comprobar**: los RPRC referencian Token Status List en `wrprc.dev.credenciales.fnmt.es` y los X.509 publican CRL/OCSP en `crl-va.integ.cert.fnmt.es`, ambos hosts dev internos de FNMT no accesibles desde el Mac ni desde el clúster NTT. ¿Cómo validar revocación? (¿egress a esos hosts / hacerlo desde dentro de la red FNMT?).
- **AV (Acreditación de Edad)** queda fuera de la validación de listas CE: va contra otra lista (pub-eaa / pendiente de aportar). ¿Cuál y dónde?
- Para los **ficheros nuevos de RPAC/RPRC/trust list a validar desde local**: formato exacto de cada uno (PEM/DER/JWT/P12/JSON) y rol (ancla CA vs hoja vs lista firmada vs keystore).
- ¿El RPRC nuevo debe aparecer en el `issuer_info`? Si sí, hay que meterlo en **BD** (entidad `RegistrationCertificate`, `dataset`+`cert`) para `MDOC_POR`/`MDOC_MDL`; decidir dataset+cert.
- "Validar desde local" ¿implica retirar los mocks (pasar a inline) o mantener redsara/CE?
- Para la **app**: ¿validación real (código, GAP-083) o solo actualizar las whitelists JSON que consume?
- El desacuerdo de interop (quién firma la revocación de la WIA de un wallet-provider: servicio de wallet-provider vs PKI del emisor de la referencia) queda **a aclarar en el evento**; no hay resolución.
- ¿Confirmar que el patrón `LoTELegalNotice`/`PointerToOtherLoTE` se corrige en origen (issue upstream en `eu-digital-identity-wallet/eudi-lib-kmp-etsi-1196x2`) o se parchea solo la generación de listas?

## Referencias
- Fuente oficial: ETSI TS 119 602 V1.1.1 (§6.1.4, §6.3.11); ETSI TS 119 475 (RPRC); listas DEV de la CE `https://development.trust.tech.ec.europa.eu/lists/eudiw/`; listas redsara `int-list-cd.redsara.es/whitelists/`.
- Material interno relacionado:
  - `config-rpac-rprc-trustlist-cebsi.md` (mapa de dónde vive cada pieza en cebsi).
  - `VALIDACION-certs-AEAD-vs-listas-CE.md` (validación de 8 artefactos AEAD contra listas CE).
  - `INTEROP-WIA-statuslist-trust.md` (gap de confianza de la status-list de la WIA; parte de trust).
  - `wrpac-trustlist-fix/` (fix `ServiceUniqueIdentifier` en WRPACProviders → x5c Untrusted).
  - `trustlist-legalnotice-fix/` (bug `LoTELegalNotice` string vs multilingüe en la lib de la wallet; variantes A/B).
  - `wrpac-repro/` (repro Kotlin del parseo con `etsi-119602-*:0.4.0-alpha.4`; variantes A/B/C).
- Personas que saben de esto: (por asignar) — pendiente el compañero que entrega los ficheros de RPAC/RPRC/trust list.

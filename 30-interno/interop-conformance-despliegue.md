---
tema: Interoperabilidad, conformance y despliegue (visión general FNMT/EUDI)
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: OpenID4VCI (draft), IETF Token Status List (draft-ietf-oauth-status-list), EUDI Key Attestation (TS3), ISO 18013-5 (mdoc)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [interop, conformance, despliegue, jenkins, key-attestation, token-status-list, trust, pki-eudi, mdoc, openid4vci]
capa: interno             # interno | curado
---

# Interoperabilidad, conformance y despliegue (visión general FNMT/EUDI)

## En una frase
Cómo nuestro stack (authorization server pre-authorized-code + issuer + verifier Kaytrust) interopera con la **EUDI Reference Wallet** sin modificar, qué hay que arreglar en código/confianza para que funcione, y qué se necesita (accesos, CI/Jenkins, entornos, decisiones) para llevarlo a FNMT en producción.

## Contexto / dónde encaja
- Caso validado: emisión de la credencial **POR (`MDOC_POR`, Power of Representation, mdoc)** vía `pre-authorized_code` + `attest_jwt_client_auth`, a una EUDI Reference Wallet oficial sin tocar.
- Entorno de pruebas: `cebsi-aks-dev.emeal.nttdata.com` (AKS dev, namespace `eaa-provider`). Relacionado con la memoria de CEBSI redeploy y PDI/POR.
- Resultado (3–5 oct 2026): interoperabilidad de protocolo/criptografía/confianza **demostrada end-to-end** hasta la obtención de datos. La emisión final queda bloqueada por integración interna de datos (datasource CORPME), **no** por la wallet.
- Wallet de referencia: EUDI Reference Implementation (Android), Wallet Core 0.30.2, openid4vci 0.13.1.

## Cómo funciona (lo real, no la teoría)

### Flujo que ya interopera (todos OK contra la wallet de referencia)
Credential Offer + metadatos issuer/AS → token endpoint (`attest_jwt_client_auth`: WIA + PoP + DPoP, ES256) → nonce → credential request (proof JWT con `key_attestation`) → validación completa de la Key Attestation (firma, cadena de confianza EUDI, fechas, `attested_keys`, `key_storage`, `key_storage_status`) → vinculación de la clave del titular (`attested_keys[kid]`). Último paso (datos de CORPME) ❌ por causa interna.

### Cambios de código que se convierten en fixes de producto (7 en total)
Validados en dev sobre tags `verifier v17008.0.4-service` e `issuer v17007.1.2-service`. Deben entrar por PR + tests y publicarse como imágenes por Jenkins.

**Verifier** (`microservices/verifier`, `id.kaytrust.provider.service.verifier`, módulo `application-v17`):
1. `CredentialStatusVerifierService.checkAttestationRevocation` — no exigir que el `x5c` de la Status List coincida con el de la attestation (en EUDI son emisores distintos: Wallet Provider firma la WIA, servicio de listas firma la Status List). Pasar `null` en vez de `extractX5cList(...)`.
2. `VerifierService` (`extractStatusListType` + `getStatusValue`) — implementar **IETF Token Status List** (`typ: statuslist+jwt`, `status_list:{bits,lst}`): base64url → DEFLATE/zlib → bit del índice. Antes solo `statusList2021` y `bitstringStatusList` (W3C).
3. `ExtractorService.extractPublicJwkImproved` — resolver la clave del proof desde `key_attestation` cuando el proof no trae `jwk` y el `kid` es índice numérico en `attested_keys`.
4. `TrustAnchorResolverUtils.resolveTrustAnchors` — cargar anclas de confianza locales además de las listas, y no abortar si una lista no es alcanzable. (Mecanismo que permite confiar en la PKI EUDI.)
5. `KaValidationService.validateKeyStorageStatus` — tratar `preferred_key_storage_status_period` como preferencia (OID4VCI), no requisito duro.
6. `ProviderTrustChainValidationService.validate` — fallo al descargar/parsear la lista de proveedores no fatal.

**Issuer** (`issuance/issuer`, `es.aead.carteradigital.service.issuer`):
7. `ImprovedIssuanceService.resolveProofSigningKeyThumbprint` — resolver la clave del titular desde `key_attestation.attested_keys[kid]` con `kid` índice numérico (antes fallaba con *"Could not resolve the proof signing key..."*).

### Confianza / PKI EUDI (config, no código)
El verifier debe confiar en los CA de la EUDI Reference PKI (no están en la lista de wallet providers del entorno `int-list-cd.redsara.es`, además inalcanzable). En dev se montaron como anclas en `/trust-anchors` (ConfigMap `verifier-trust-anchors`):
- `PIDIssuerCA02-EU` (`preprod.pki.eudiw.dev/aia/PIDIssuerCA02-EU.cacert.pem`) — firma attestation/WIA.
- `PIDIssuerCA02-UT` (`.../PIDIssuerCA02-UT.cacert.pem`) — firma las Status Lists.

### Entornos y pipeline (Jenkins / artefactos)
- **Jenkins:** construye y empaqueta la imagen de cada componente; FNMT despliega imágenes, **no** parches (en dev se compiló "en caliente" con initContainers que recompilan solo la clase cambiada contra el JAR — mecanismo **solo demo**).
- **Registro de imágenes:** `acrcdebbbva.azurecr.io` (push/pull).
- **Nexus** (Maven) para compilar local/CI; build local: JDK 17, Maven con `settings.xml` de Nexus, BouncyCastle (`bcprov`/`bcpkix`), Jackson.
- **Promoción** dev→test→prod con convención de versionado/tags.
- Repos: `verifier` (`umane.emeal.nttdata.com/git/EUDIKAYTRUST/KayTrust/back/verifier`), `issuer` (`.../EUDIPUBLICES/sgad/cartera-digital/issuance/issuer`), AS pre-authorized-code (`.../issuance/authorization-servers/pre-authorized-server`, confirmar URL), libs compartidas (`jwt`, `ssisecurity`, `verifier-library`, `core-library`, `verification-library`), e internos FNMT `datasource-corpme` e `issuance-request`.
- Tags desplegados de referencia: verifier `v17008.0.4-service`, issuer `v17007.1.2-service`, AS `17003.0.0`, issuance-request `17006.1.0`, datasource-corpme `~17006.x`.

## Qué dice la norma vs qué hacemos nosotros
- **Token Status List** (`draft-ietf-oauth-status-list`): la norma permite que el emisor de la lista sea distinto del emisor del token referenciado → por eso el fix 1 elimina la exigencia de coincidencia de hoja `x5c`. Correcto por norma.
- **OID4VCI**: `preferred_key_storage_status_period` es preferencia, no requisito duro (fix 5); defendible, pero en producción debe ser **política configurable por entorno**, no fijo.
- **EUDI TS3 §2.4**: el `preferred_key_storage_status_period` en la config de credencial es correcto (periodo mínimo de estado de la KA alineado con expiración) y **no** se toca.
- **Desviaciones solo-dev que NO deben ir a producción** (endurecer antes de FNMT):
  - `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true` (AS) → sustituir por confianza real (anclas EUDI / lista oficial).
  - Fix 5 (key_storage advisory) → política configurable, no fija a 0.
  - Fix 6 (lista de proveedores inalcanzable = no fatal) → la lista debe ser alcanzable y contener al proveedor; no conceder confianza ante fallo de red.
  - Anclas por directorio local `/trust-anchors` → mecanismo de config soportado y provisión controlada.
  - **Key Attestation desactivada para iOS** (`key_attestations_required=false` en `MDOC_POR`): el build iOS no genera aún KA; al no exigirla emite con JWT proof simple → issuer emite **`non-device-bound`** = downgrade de seguridad, **no conforme EUDI**. Correcto: iOS habilita KA y se vuelve a `true`. Revert: `ka-on-por.sql`. PID/MDL quedaron con KA activa.
  - **Client Attestation (WIA) desactivada en el cliente iOS** (lado wallet): su build usa cliente público + DPoP porque con WIA daba `unauthorized_client` por el `aud` del PoP (token endpoint vs issuer del AS). Correcto: alinear el `aud` y reactivar attestation-based client auth.
  - Fix real (no relajación): `credential_signing_alg_values_supported` `-9` → `[-7]` (`-9` no es alg COSE válido).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Status List inalcanzable por `Accept`**: el verifier descarga la Token Status List de `issuer.eudiw.dev` con `Accept` por defecto y recibe **404**; la EUDI exige `Accept: application/statuslist+jwt`. En dev se sorteó con un proxy que reescribe la cabecera; el **fix de producto** es que el verifier envíe ese `Accept` (candidato a incluirse con el fix 2). El proxy es apaño de dev.
- **`bits` asumido = 1**: la decodificación de dev asume `bits=1` (valor de la EUDI de referencia); la spec admite 1/2/4/8 bits por índice. Hay que leer `bits` del claim y extraer en `i*bits` (LSB primero). Pendiente de producción.
- **Compresión**: EUDI usa zlib (RFC1950); `InflaterInputStream` por defecto lo cubre. Confirmar si hace falta soportar también DEFLATE crudo (RFC1951).
- **Cliente estático por wallet provider**: en dev hubo que dar de alta `eudiw-abca` en `OAUTH2_REGISTERED_CLIENT` (clon de `eudi-wallet`) porque el AS liga el pre-auth code a `WALLET_PUBLIC_CLIENT_ID` e ignora el `client_id` del cuerpo; con `attest_jwt_client_auth` el `client_id` es el `sub` de la WIA. **Lo correcto** es aceptar el `sub` de cualquier WIA de un wallet provider de confianza (cambio de producto en el AS).
- **`VERIFIER_AUTHORIZATION`** debe llevar prefijo `Bearer` (el AS llamaba sin él y el verifier lo exige).
- **Redis**: tanto AS como issuer tuvieron Redis mal provisionado (contraseña errónea; `/data` de root → Redis no escribía el RDB; issuer apuntaba a host inalcanzable `10.108.23.14:7008` en vez de `redis-dev-service.oid10:6379`).
- **Seeds incompletos**: `ISSUANCE_REQUEST_STATE` sin `RECEIVED`, `PROOF_TYPE` sin `JWT` → catálogos de referencia desalineados con la versión del servicio.
- **TTL del pre-authorized code = 300 s**: la wallet debe pedir el token en <5 min; documentar.
- **Esquema de la oferta**: usar `openid-credential-offer://` (estándar) en vez de `eu-eaa-offer://` (`CREDENTIAL_OFFER_SCHEME`), que en Android lo captura otra app.
- **Sin readiness probe** en el deployment del verifier (y otros): un rollout se da por bueno aunque el proceso tarde ~100 s en estar listo.
- **Fugas de detalle interno** en `error_description` (expone excepción y "Redis" en 500, p. ej. `/issuer/nonces`); en producción error genérico con identificador de correlación.
- **`DEFAULT_CREDENTIAL_OFFER_URI_HOST`** del AS apunta a `.../isssuer/...` (tres eses).
- **Bloqueo interno real (no wallet)**: `datasource-corpme-service:8085/credential/getCredentialInfo → 500 CORPME_TECHNICAL_ERROR`, causa `Missing requestId claim in Authorization token` → contrato de token entre microservicios internos, probable desajuste de versión issuer↔datasource. Secundarios: fallo al actualizar estado de Issuance Request (`/requests/{id}/state`) y `ORA-12899: value too large for column ISSUANCE_REQUEST.ERROR_DESCRIPTION (max 1000)` (ampliar columna).

## Preguntas abiertas / sin confirmar (para el compañero)
- **Eventos de interop/conformance**: ¿a qué eventos EUDI (interop events, plugtests, conformance) nos presentamos o queremos presentarnos? Ningún informe lo menciona; falta confirmar calendario y contactos.
- **Test suites e implementaciones de referencia**: hoy solo se usa la **EUDI Reference Wallet (Android)** como implementación de referencia end-to-end; ¿existe una **suite de conformidad EUDI** oficial a la que conectarse? Se pide "idealmente un entorno de conformidad/test EUDI". Confirmar cuál y acceso.
- **Decisiones de dirección pendientes** (desbloquean los PRs): (1) versión de perfiles EUDI a soportar (drafts de Attestation-Based Client Auth, Key Attestation, IETF Token Status List); (2) modelo de confianza — qué PKI EUDI (preprod `preprod.pki.eudiw.dev` vs prod) y qué wallet providers se aceptan; (3) alcance del piloto (solo POR/pre-authorized_code, o más tipos/flujos — SD-JWT, authorization_code).
- **Accesos a confirmar**: URL del authorization-server pre-authorized-code; credenciales git (ramas/PR) y quién revisa/mergea; Jenkins + registro (`acrcdebbbva.azurecr.io`) + Nexus; kubeconfig/VPN a un dev/test iterable.
- **Coordinación FNMT**: owners de `datasource-corpme` e `issuance-request`, versiones esperadas de cada microservicio en el release (para cerrar el `requestId`), acceso a esquema/seed de BD y a su CD, y datos reales de CORPME / sujeto de prueba con POR real.
- **Contactos, foros y roadmap EUDI**: sin datos en las fuentes — pendiente de aportar por el compañero.
- **Build iOS**: ¿cuándo habilita el equipo iOS la generación de Key Attestation y la Client Attestation (WIA)? Condiciona volver a `key_attestations_required=true` y a conformidad plena.

## Referencias
- Fuente oficial: OpenID4VCI (draft); `draft-ietf-oauth-status-list` (IETF Token Status List); EUDI ARF / Key Attestation (TS3); ISO/IEC 18013-5 (mdoc); PKI EUDI `preprod.pki.eudiw.dev`.
- Material interno (este repo, raíz `02_EUPLAT-Claude`):
  - `informe-final-eudi-interop-y-despliegue-fnmt.md` (informe completo + guía de despliegue FNMT)
  - `informe-jenkins-verifier-eudi.md` (cambios del verifier, evidencia de validación, despliegue por Jenkins)
  - `requisitos-para-implementar-y-desplegar.md` (checklist de accesos/herramientas/decisiones)
  - `resumen-ejecutivo-eudi.md` (resumen de dirección)
  - `preauth-401-registro-cambios.md` (bitácora cronológica de cambios dev y reversión)
  - `verifier-statuslist-fix/`, `issuer-keyatt-fix/` (diffs y scripts `desplegar`/`revertir`), `incidencia-kaytrust-verifier-status-list.md`
- Fichas relacionadas: CEBSI redeploy PDI/mDL, firma mdoc por credencial en CEBSI, PDI POR (ver MEMORY).
- Personas que saben de esto: (por asignar) — equipo Kaytrust (verifier/issuer), owners FNMT de `datasource-corpme` e `issuance-request`, equipo wallet iOS.

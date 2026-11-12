---
tema: CEBSI — despliegue, redeploy que rompe emisión y contenido de credenciales mdoc (PID/POR/mDL)
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: ISO 18013-5:2021 (mDL) / OpenID4VCI (draft) / ARF
actualizado: 2026-11-12
responsable: (por asignar)
tags: [cebsi, mdoc, mso_mdoc, openid4vci, pdi, trust-chain, fnmt, revocacion, p-384]
capa: interno             # interno | curado
---

# CEBSI — despliegue, redeploy que rompe emisión y contenido de credenciales mdoc (PID/POR/mDL)

## En una frase
CEBSI es el entorno dev/TEST de la plataforma EUDI (eaa-provider) donde emitimos credenciales en formato
`mso_mdoc` (PID, POR, mDL); cada redespliegue del cluster revierte parches críticos y vuelve a romper la
emisión, y el contenido de cada credencial (namespaces y claims) vive como JSON en una tabla Oracle que se
actualiza a mano con scripts SQL.

## Contexto / dónde encaja
- **Entorno:** CEBSI dev, namespace `eaa-provider` (cluster `cebsi-aks-dev`, API `10.3.1.4`). Es **TEST**,
  no producción. Acceso vía bastión: `ssh -S ~/.ssh/cm-euplat asanchte@10.3.1.4 'kubectl -n eaa-provider …'`.
- **BBDD:** Oracle en ns `oid10`, `localhost:1521/XEPDB1`, usuario `appuser`.
- Servicios implicados en la cadena de emisión: `pre-auth-code-authorization-server`, `issuer`,
  `auth-server-pid` (AS de presentación para PDI), `inbox` (`inbox-oid4vp-v10`), `verifier-mdoc`.
- Relacionado: [[cebsi-mdoc-signing-per-credential]] (firma por credencial), [[cebsi-redeploy-pdi-mdl-fixes]],
  [[pdi-por-presentation-during-issuance]] (POR presentando PID durante emisión), [[issuer-schema-drift-ddl-validate]].

## Cómo funciona (lo real, no la teoría)

### El redespliegue del 2026-10-27 y lo que revierte
Un redeploy del cluster (último conocido: 2026-10-27 ~17:56 UTC) deja la emisión rota porque revierte a
estado "de serie" cuatro cosas que en TEST teníamos parcheadas (fuente: `HANDOFF-CEBSI-redeploy-fixes.md`):
1. Pone a `false` los flags `MOCK_*_TRUST_CHAIN_ENABLED` (reactiva validación real de trust-chain).
2. Bumpea la imagen del inbox (`inbox-oid4vp-v10:17004.0.2` → `17004.1.0`), **revirtiendo** el parche plan-B
   de soporte de curva P-384.
3. Deja el trust list del PID (en PDI) apuntando a la lista **local** de cebsi en vez de a la de la CE.
4. Deja al descubierto un *schema drift* en `REVOCATION_BATCH` y una incoherencia de config del mDL.

### Fixes tras el redeploy (clasificación)
| Fix | Tipo | ¿Permanente? |
|---|---|---|
| Mocks trust-chain | config (configmap) | No — relajación de TEST, no para prod |
| Soporte P-384 inbox | imagen (hoy plan-B hot-compile) | Kaytrust debería soportarlo de serie |
| Schema `REVOCATION_BATCH` | esquema BBDD | Reconciliar columnas huérfanas / ORM |
| `max_issued_credentials` mDL | config de credencial (BBDD) | Sí — mDL no es revocable aquí |
| Trust list PID → CE + array | datos BBDD (seed del receiver) | Sí — apuntar a CE es lo correcto |

**A) Emisión mDL directa**
- *WIA rechazada en `/oauth2/token`* ("status-list Provider is not trusted"): la wallet de referencia firma la
  status-list de su client-attestation con el PKI del emisor (`PID Issuer CA - UT 02`), no con una CA de
  revocación de wallet-provider → `unauthorized_client`. Mock: `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true`
  en `pre-authorized-code-authorization-server-config` + rollout.
- *Key Attestation falla* ("requires status_trust_context of a Wallet Provider"): al mockear la WIA el
  `status_trust_context` queda `null`; hay que mockear también en el issuer:
  `MOCK_WIA_TRUST_CHAIN_ENABLED=true`, `MOCK_KA_TRUST_CHAIN_ENABLED=true` en `issuer-config` + rollout.
- *`ORA-01400 ... REVOCATION_BATCH.METHOD`* (schema drift): la tabla tiene dos generaciones de columnas; 4
  huérfanas `NOT NULL` sin FK ni default (`METHOD/STATUS/TYPE/REASON_ID`) que el código no rellena. Workaround:
  `ALTER TABLE APPUSER.REVOCATION_BATCH MODIFY (… NULL)`.
- *`EISSUER046 - Error revoking old attestations`*: `MDOC_MDL` tiene `credential_status:null` (no revocable)
  pero `max_issued_credentials:1`; al reemitir intenta revocar el viejo y no puede. Fix: subir el límite
  (`max_issued_credentials` a 1000 vía `JSON_TRANSFORM`) en `MDOC_MDL` y `MDOC_MDL_PRESENTATION`.

**B) PDI (presentar PID → emitir mDL)**
- *WIA rechazada en el AS de presentación* (igual que arriba): `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true`
  en `auth-server-pid-config` + rollout.
- *Inbox no firma el Request Object* ("Unsupported curve type: P-384"): el RP de presentación firma con RPAC
  ECC P-384 (`rpac-emisor-credenciales-fnmt-ecc`, ES384); `KeyStoreManager.convertCurveType` del inbox Kaytrust
  solo mapea P_256/SECP256K1 (switch hardcodeado, no configurable; la 1.0 tampoco lo soporta). Workaround plan-B:
  initContainers recompilan `KeyStoreManager` con P_384/P_521 (scripts en bastión `~/inbox-p384-fix/`). **Cada
  redeploy lo revierte**; ajustar el nº de versión del jar si vuelve a bumpear.
- *`verifier-mdoc /eaa/mso-mdoc` → 400* ("trusted_certificates must contain at least one certificate"): el trust
  list del PID presentado se guarda en `APPUSER.EAA_RECEIVER_INBOX.EAA_PROVIDER_TRUST_LIST` (CLOB por receiver
  `PRESENTATION_QUERY_ID`). Había 2 receivers `pid_mdoc_fnmt` duplicados (uno local sin certs, otro con
  `trusted_certificates` como string). El modelo espera `List<String>`. Fix: poner en ambas filas el valor CE
  con `trusted_certificates` como **array** y reiniciar inbox.

**Estado final conocido:** mDL directo emite y entrega; PDI presenta PID (validado contra pid-providers CE,
`verifier-mdoc` 200) y emite mDL. Las trust lists de la cadena apuntan a las listas de la CE
(`development.trust.tech.ec.europa.eu/lists/eudiw/…`).

### Contenido de las credenciales mdoc (namespaces, claims, dónde se define)
Cada credencial es una fila en `APPUSER.CREDENTIAL_CONFIGURATION` (columna `CONTENT` = CLOB JSON), con clave
`CONFIGURATION_ID`. El JSON tiene siempre la misma forma: `format: "mso_mdoc"`, `scope`, `authorization`
(grant + authorization_server), `automatic_issuance_key` (key_source=KEY_STORE, key_reference=alias del
keystore, signing_algorithm COSE, x5c = cadena de certs), `proof_types_configuration` (jwt ES256,
`key_attestations_required:true`), `display` (es-ES/en-GB), `credential_status` y `claims` (lista de
`{path:[namespace, claim], mandatory, display[]}`).

| Credencial (`CONFIGURATION_ID`) | scope | grant / AS | namespace | nº claims | issuance_key (SQL/NEW) | sign_alg |
|---|---|---|---|---|---|---|
| `MDOC_PID` | `PID_ISSUANCE` | pre-authorized_code / `/pre-auth` | `eu.europa.ec.eudi.pid.1` | 20 | `pid-provider-chained` | [-7,-9] |
| `MDOC_POR` | `POR_ISSUANCE` | pre-authorized_code / `/pre-auth` | `es.murcata.edtp.pox.power_of_representation.2` | 27 | `pubeaa-corpme-chained` | [-7] |
| `MDOC_MDL` | `MDL_ISSUANCE` | pre-authorized_code / `/pre-auth` | `org.iso.18013.5.1` | 18 | `mdl-provider-chained` | [-7] |
| `MDOC_MDL_PRESENTATION` | `MDL_ISSUANCE_PRESENTATION` | authorization_code / `/auth-pid` | `org.iso.18013.5.1` | 18 | `mdl-provider-chained` | [-7] |

- **PID** (`eu.europa.ec.eudi.pid.1`): family_name, given_name, birth_date, age_over_18, age_in_years,
  birth_place, nationality y bloque resident_* (address/country/state/city/postal_code/street/house_number),
  gender, issuance_date, expiry_date, issuing_authority, issuing_country, document_number.
- **POR** (`es.murcata.edtp.pox.power_of_representation.2`, namespace propio español): claims agrupados por
  prefijo — `NaturalEntityProxy.*` (el representante persona física), `LegalEntity.*` (Euid, LegalName),
  `Proxy.*` / `ProxyPosition.*` (cargo, fecha inscripción, autoridad emisora, fuente auténtica, assurance
  level, país) y datos registrales planos (FechaNombramiento, Registro, Hoja, Tomo, Folio, NumInscripcion,
  IdTramite, NifSociedad). Es la credencial más rica (27 claims) y la ligada al flujo POR-con-PID→CORPME.
- **mDL** (`org.iso.18013.5.1`, ISO 18013-5): family_name, given_name, birth_date, issue_date, expiry_date,
  issuing_country, issuing_authority, document_number, portrait, un_distinguishing_sign, driving_privileges,
  sex, nationality, resident_country, age_over_18/21/65, age_in_years. `MDOC_MDL_PRESENTATION` es el mismo
  contenido pero con grant `authorization_code` contra el AS de presentación (`/auth-pid`) — es la variante
  que se emite tras presentar el PID.

**Ficheros origen del contenido** (en la raíz del repo):
- JSON "snapshot" (lo que había / referencia de estructura): `cebsi-MDOC_PID-content.json`,
  `cebsi-MDOC_POR-content.json`, `cebsi-MDOC_MDL-content.json`, y versiones `*.NEW.json`
  (`cebsi-MDOC_POR-content.NEW.json`, `cebsi-MDOC_MDL-content.NEW.json`,
  `cebsi-MDOC_MDL_PRESENTATION-content.NEW.json`) = contenido corregido a aplicar.
- SQL que realmente escribe la BBDD (PL/SQL que trocea el CLOB por el límite de SQL*Plus y hace `UPDATE … SET
  CONTENT = v WHERE CONFIGURATION_ID = …`): `update-mdl-content.sql`, `update-por-content.sql`,
  `update-mdl-presentation-content.sql`. Cada uno termina con un `SELECT JSON_VALUE(... key_reference)` de
  verificación.

## Qué dice la norma vs qué hacemos nosotros
- **mDL** usa el namespace estándar ISO 18013-5 `org.iso.18013.5.1`; **PID** el namespace ARF
  `eu.europa.ec.eudi.pid.1`. Encajan con la norma.
- **POR** usa un namespace **propio español** `es.murcata.edtp.pox.power_of_representation.2` (no el esquema
  POR del ARF); incluye claims registrales locales (Tomo, Folio, Hoja…) específicos del Registro Mercantil.
- **Trust-chain mockeado:** en TEST se omite la validación real del trust-chain de wallet-provider con los
  flags `MOCK_*_TRUST_CHAIN_ENABLED=true`. Es una **relajación de TEST**, no conforme para producción; cualquier
  resultado que dependa de ello debe marcarse como "trust mockeado". La causa de fondo (la wallet de referencia
  firma su status-list con el PKI del emisor, no con una CA de wallet-provider) es comportamiento de la
  implementación de referencia de la CE, no se corrige desde la plataforma.
- **P-384:** la norma/los certs FNMT firman con ECC P-384 (ES384), pero el inbox Kaytrust solo soporta P-256
  de serie → necesitamos recompilar. Es limitación de implementación, no de norma.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Cada redeploy rompe la emisión.** Hay que reaplicar: mocks trust-chain (4 configmaps), plan-B P-384 del
  inbox, trust lists CE y `max_issued_credentials`. No es idempotente: el deploy revierte todo.
- **Firma por credencial** (ver [[cebsi-mdoc-signing-per-credential]]): aunque los JSON "snapshot" committeados
  muestran `pid-provider-chained` para todas, el estado correcto (que aplican los SQL/`.NEW`) es que **cada
  credencial firma con el cert de su propio provider**: mDL con `mdl-provider-chained`, POR con
  `pubeaa-corpme-chained`, PID con `pid-provider-chained`. El `key_reference` es el alias en el keystore y el
  `x5c` su cadena. Si se mezcla, el mdoc queda firmado con el cert equivocado.
- **mDL no es revocable aquí** (`credential_status:null`) pero tiene `max_issued_credentials`; si el límite es
  bajo, al reemitir intenta revocar y falla (`EISSUER046`). Por eso el límite va alto (1000), no porque haya
  que emitir 1000.
- **`REVOCATION_BATCH` tiene columnas huérfanas** (`METHOD/STATUS/TYPE/REASON_ID`, sin FK) además de las reales
  con FK (`*_ID`). El ORM solo rellena las de FK → las huérfanas `NOT NULL` revientan si no están NULLABLE.
- **El CLOB se trocea** en los SQL (`v := v || '…'`) por el límite de longitud de literal de SQL*Plus; no es
  casualidad de formato, es obligatorio.
- `MDOC_MDL_PRESENTATION` usa grant `authorization_code` y AS `/auth-pid` (presentación), no `pre-auth` como
  las de emisión directa.

## Preguntas abiertas / sin confirmar
- ¿Los `MOCK_*_TRUST_CHAIN_ENABLED` deben quedarse como default de TEST o resolverse de otro modo (seed/CA real)?
- ¿Se eliminarán las 4 columnas huérfanas de `REVOCATION_BATCH` o se rellenarán en el ORM? (decidir antes de prod).
- ¿Kaytrust soportará P-384/P-521 en la imagen del inbox (y demás servicios que firmen ECC P-384) para retirar
  el plan-B hot-compile? ¿Quién/cuándo?
- ¿El namespace POR `es.murcata.edtp.pox.power_of_representation.2` es el definitivo o migrará al esquema POR
  del ARF? ¿Impacto en interoperabilidad con verificadores externos?
- Confirmar que los JSON "snapshot" committeados (`cebsi-MDOC_*-content.json` sin `.NEW`) reflejan el estado
  deseado o están desactualizados respecto a los `.NEW`/SQL (parecen tener el `key_reference` antiguo).
- ¿Hay un proceso/seed versionado que reaplique todo esto tras un redeploy, o es íntegramente manual hoy?

## Referencias
- Fuente oficial: ISO 18013-5:2021; ARF (PID rulebook `eu.europa.ec.eudi.pid.1`); OpenID4VCI;
  trust lists CE `https://development.trust.tech.ec.europa.eu/lists/eudiw/…`.
- Material interno relacionado: `HANDOFF-CEBSI-redeploy-fixes.md`; `cebsi-MDOC_{PID,POR,MDL}-content.json` y
  `*.NEW.json`; `update-mdl-content.sql`, `update-por-content.sql`, `update-mdl-presentation-content.sql`;
  fichas [[cebsi-mdoc-signing-per-credential]], [[cebsi-redeploy-pdi-mdl-fixes]],
  [[pdi-por-presentation-during-issuance]], [[issuer-schema-drift-ddl-validate]].
- Personas que saben de esto: (por asignar) — equipo CEBSI / infra Kaytrust.

---
tema: Emisión OpenID4VCI (FNMT) — credential offer, pre-auth vs auth code, PAR/resource y los 401
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: OpenID4VCI (draft), RFC 8707 (Resource Indicators), IETF Token Status List, OAuth Attestation-Based Client Auth
actualizado: 2026-11-12
responsable: (por asignar)
tags: [openid4vci, emision, fnmt, pre-authorized_code, authorization_code, par, resource, 401, trust-chain, status-list, por, pid]
capa: interno             # interno | curado
---

# Emisión OpenID4VCI en FNMT — credential offer, pre-auth vs auth code, PAR/resource y los 401

## En una frase
Cómo emite credenciales la plataforma FNMT (issuer `es.aead` + AS de pre-auth + AS de presentación + verifier Kaytrust) vía OpenID4VCI, de dónde salen los datos (FNMT / CORPME / `getByPersonNif`), y por qué la emisión se atasca en una cascada de errores 401/4xx y cómo se han ido desbloqueando.

## Contexto / dónde encaja
- Dos variantes de emisión conviven:
  1. **Pre-authorized_code** — emisión directa de `MDOC_POR` / `MDOC_MDL` / `MDOC_PID`. La wallet resuelve el credential offer y canjea un `pre-authorized_code` en el token endpoint. La "seguridad" la aporta ese código, no un gateway.
  2. **Authorization_code con presentation-during-issuance (PDI/POR)** — emisión de `MDOC_POR_PRESENTATION`: la wallet presenta primero un PID, de él se extrae el NIF, y con ese NIF se consulta CORPME para construir el POR. Usa un AS de presentación distinto (`auth-server-pid`) con PAR. Ver nota de memoria "PDI POR (presentation during issuance)".
- Piezas que aparecen repetidamente: issuer (`es.aead...`), AS pre-auth (`pre-authorized-server`), AS presentación (`authorization-server-pid-presentation`), **Verifier Microservice v17 de Kaytrust** (valida attestation, trust chain y status list; componente SEPARADO del issuer), Redis (nonces + anti-replay de `jti`), Oracle (clientes OAuth, catálogos de referencia), y trust-lists de RedSARA (`int-list-cd.redsara.es`).
- Entornos vistos: `corpme.dev.credenciales.fnmt.es` (dev FNMT, restringido por IP), AKS `AZAKSCDEBBBVA`/ns `eaa-provider`, y `cebsi-aks-dev`/ns `eaa-provider`.

## Cómo funciona (lo real, no la teoría)

### Flujo pre-authorized_code (emisión directa)
1. `GET /issuer/credential-offer?...` → **200**. Debe ser **público**.
2. `GET /.well-known/openid-credential-issuer/issuer` y `GET /.well-known/oauth-authorization-server/pre-auth` → **200**. Resolución del offer OK (issuer, AS, endpoints).
3. `POST /pre-auth/oauth2/token` con `pre-authorized_code` + **DPoP** + cabeceras **OAuth-Client-Attestation / -PoP**. Aquí el AS llama al **verifier** para validar la client attestation (firma, fechas, trust chain, **status list**) y comprueba el `jti` anti-replay en **Redis**.
4. Con token OK: `POST /issuer/nonces` (Redis) → `POST /issuer/credential/issue` → `issuance-request-service` (catálogos en Oracle) → validación del **proof jwt** (otra vez el verifier).
- El `pre-authorized_code` caduca en **300 s**. Los fallos `invalid_client`/`invalid_dpop_proof` **no** consumen el código.
- Endpoints que deben ir en `permitAll` (flujo pre-auth): `/credential-offer`, `/.well-known/**`, `jwks`, `/pre-auth/oauth2/token`, `/nonce`. El **credential endpoint** sí va protegido, pero validando el `access_token`, no con "Not Authenticated".

### Flujo authorization_code + PDI (POR por presentación)
- Oferta `MDOC_POR_PRESENTATION` / `MDOC_MDL_PRESENTATION`, grant `authorization_code`, va al AS de presentación `/auth-pid` con **PAR** (`POST /oauth2/par`).
- La wallet manda `resource` (RFC 8707, el id del credential issuer) en el PAR.
- Tras presentar y validar el PID, `datasource-corpme` (`CORPME_MOCK=true`, `CORPME_PRESENTATION=true`) extrae el NIF del access token del PID con el JSONPath `corpme.accessTokenPersonalAdministrativeNumberClaimPath` y llama a:
  `GET http://representative-credential-request-service:8086/representative-credential/request/getByPersonNif/{personNif}`.
- Ese servicio devuelve el DTO `RepresentativeCredentialFormResponse` (`personNif`, `companyNif`, `role`, etc.) con el que se construye el POR.

### De dónde salen los datos
- **NIF**: del PID presentado (claim extraído por JSONPath). Antes tenía un bug (`}` de más) ya corregido por env `CORPME_ACCESS_TOKEN_PERSONAL_ADMINISTRATIVE_NUMBER_CLAIM_PATH` (ver `corpme-nifpath-fix/`).
- **Datos del representante (POR)**: tabla `representative_credential_request` en CORPME (columnas `person_nif`, `company_nif`, `role`...). Un mismo `person_nif` puede tener **varias** solicitudes.
- **Clientes OAuth**: tabla `OAUTH2_REGISTERED_CLIENT` en Oracle. Los ids de `AUTH_CLIENT_IDS` **deben existir** en esa tabla o el servicio no arranca.
- **Catálogos de referencia** (estados, proof types): tablas Oracle (`ISSUANCE_REQUEST_STATE`, `PROOF_TYPE`).

## Qué dice la norma vs qué hacemos nosotros
- **OID4VCI**: el `/credential-offer` es público (la seguridad es el `pre-authorized_code`). FNMT lo tenía protegido por el `auth-gateway-issuance` → 401. Se corrigió añadiéndolo a `permitAll`.
- **RFC 8707 (`resource`)**: es estándar en OID4VCI; la wallet lo envía en el PAR. El AS de presentación de FNMT no lo contemplaba y lo rechazaba. Fix: **tolerar e ignorar** `resource` (para un AS de un único issuer basta ignorarlo).
- **IETF Token Status List** (`typ: statuslist+jwt`, `status_list:{bits,lst}`): lo usa la EUDI; el verifier Kaytrust solo implementaba `statusList2021` / `bitstringStatusList` (W3C). Hubo que implementarlo.
- **Attestation-Based Client Auth**: el AS anuncia `token_endpoint_auth_methods_supported: ["none","attest_jwt_client_auth"]`. Como workaround, usar cliente público (`none`) + DPoP evita la validación de attestation que cuelga/falla (así se hizo en iOS).
- **Workarounds de dev** (mocks, proxies, parches de código) relajan seguridad y son **solo para dev/demo**; en producción el verifier debe soportar de verdad trust chain, status list y key attestation.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El 401 de `/credential-offer` se disfraza de parseo**: el servidor devuelve 401 con **cuerpo vacío** y la wallet falla con `NonParseableCredentialOffer: Expected '{' but had 'EOF'`. La causa real es el gateway protegiendo una ruta que debe ser pública. Usar la **ruta efectiva tras la reescritura** (`/credential-offer`, sin `/issuer`) en el matcher.
- **401 `invalid_client` "client_id does not match the pre-authorized code client"**: el `register` liga el código al cliente de `WALLET_PUBLIC_CLIENT_ID`, **ignorando** el `client_id` del cuerpo. La wallet se presenta como `eudiw-abca` (el `sub` de su Wallet Attestation) pero el código está ligado a `eudi-wallet`. Solución: crear fila `eudiw-abca` en `OAUTH2_REGISTERED_CLIENT` (clon de `eudi-wallet`) **+** `WALLET_PUBLIC_CLIENT_ID=eudiw-abca`. **Solo cabe un cliente de wallet a la vez**: al activarlo, las wallets que se presenten como `eudi-wallet` dejan de funcionar.
- **Orden al dar de alta un cliente**: primero la fila en Oracle, luego `AUTH_CLIENT_IDS`/`WALLET_PUBLIC_CLIENT_ID`. Nunca al revés: el servicio no arranca (`Oauth client not found`). Además el deployment del AS **no tiene readiness/liveness probe**, así que un rollout en CrashLoop se da por bueno.
- **El token endpoint se cuelga (read-timeout, no es red)**: los GET van a ~150-200 ms pero `POST .../token` no responde ~18-100 s. Causa: el **verifier** hace un **GET bloqueante** a `http://int-list-cd.redsara.es/whitelists/LOTE/json/WalletProviders.jwt` (host **interno** de RedSARA, el pod resuelve DNS pero el TCP connect expira). Poner connect-timeout corto.
- **`MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED` / `MOCK_WIA_TRUST_CHAIN_ENABLED` NO cubren todo**: corren en el issuer `es.aead`, no en el **verifier Kaytrust** (`id.kaytrust.provider...`, "Verifier Microservice v17"). El verifier sigue haciendo sus fetches y colgándose/fallando. Hay que tocar la config del propio verifier.
- **Status list → 404 por cabecera `Accept`**: el verifier pide la lista con el `Accept` por defecto de RestTemplate (`application/json`) y `issuer.eudiw.dev` responde **404**; con `*/*` o `application/statuslist+jwt` responde 200. Workaround: proxy nginx que fuerza `Accept: application/statuslist+jwt` (caduca el cert a 30 días — ojo).
- **"Status list is not trusted" (E809336) es un bug del verifier**: `checkAttestationRevocation` pasa el `x5c` de la **propia attestation** como cadena externa y exige que su hoja coincida con la de la lista de estado. En la EUDI la attestation la firma el wallet provider y la lista la firma `CN=PID DS - 003` → nunca coinciden. Fix de código (pasar `null` en vez del x5c de la attestation).
- **Redis, tres fallos distintos**: (a) `WRONGPASS` por contraseña mala en `REDIS_PASSWORD` del AS → anti-replay del `jti` falla con `server_error`; (b) `MISCONF ... Permission denied` escribiendo RDB (`/data` era `root:root`; `chown redis:redis /data`) → con `stop-writes-on-bgsave-error` Redis rechaza **toda** escritura; (c) el issuer apuntaba a un `REDIS_HOST` caído y además con secreto desfasado → `/issuer/nonces` 500.
- **El `error_description` expone la excepción interna y "Redis"** — no hacerlo en producción.
- **Proof jwt con `key_attestation`**: el verifier solo extrae la clave de `jwk`/`x5c`/DID, no de `key_attestation` (`kid:"0"`). Workaround de demo: quitar `key_attestations_required` de la metadata del MDOC_POR (relaja seguridad). Colateral: `ORA-12899` al persistir el error (columna `ERROR_DESCRIPTION` de 1000 — ampliarla).
- **Catálogos de referencia incompletos en Oracle**: faltaban `ISSUANCE_REQUEST_STATE='RECEIVED'` y `PROOF_TYPE='JWT'` → 400. Seed de dev incompleto respecto a la versión desplegada.
- **`getByPersonNif` no existe**: mismatch de contrato (no falta de datos). `datasource-corpme` llama a `getByPersonNif/{personNif}` pero `representative-credential-request:17000.0.10` solo expone crear y `GET /{requestId}`. Los datos sí están en la tabla.
- **Red/TLS dev FNMT**: `corpme.dev.credenciales.fnmt.es` solo es alcanzable por **WiFi** (por datos móviles da connect-timeout, parece restringido por IP) y sirve un **cert TLS self-signed** (solo pasa con `-k`).
- **`-9` no es alg COSE válido**: `MDOC_MDL` anuncia `credentialSigningAlgorithmsSupported=[-7,-9]`; debe ser solo `-7` (ES256).

## Preguntas abiertas / sin confirmar
- **Token endpoint colgado (FASE 2 de CORPME dev)**: pendiente en FNMT — ¿arreglada la conectividad del pod del verifier hacia `int-list-cd.redsara.es:80`? ¿O se bajó a cliente público (`none`) + DPoP también en Android?
- **`getByPersonNif`**: ¿qué solicitud devuelve cuando hay varias para el mismo NIF? (recomendado: la más reciente por `created_at`). ¿Hace falta desambiguar por `company_nif`/`role`? ¿Se añade estado/"consumida" para no reemitir? Falta implementarlo/desplegarlo en el servicio.
- **Parches de código del verifier (x5c + IETF Token Status List + key attestation)**: aplicados por plan-B hot-compile en dev; **falta el informe/PR a Jenkins** para incorporarlos como release compatible con cualquier EUDI Wallet (leyendo `bits` del claim, no asumiendo 1; y soportando key attestation con validación del attester en vez de desactivarla).
- **Fix del `resource` en el AS de presentación**: ¿aplicado como fix de 1 línea en el repo (`PARProvider`, tag `17001.0.1`) + rebuild, o sigue en hot-compile? El decompilado no se garantiza que recompile tal cual.
- **`issuerRegistration=null` en el offer resuelto**: el certificado de registro (RPRC) sigue ausente — ¿bloquea algo aguas abajo?
- **Higiene pendiente**: rotar la contraseña de Oracle (`DATASOURCE_PASSWORD`) que se pegó en chat; cert del proxy de status-list caduca 2026-11-02 (revisar); secreto `secret-pid-provider-cache-db` desfasado compartido por `status-list`.
- **Confirmaciones end-to-end pendientes** (según registro): emisión completa de credencial con la wallet real tras los seeds y parches; emisión de `MDOC_POR_PRESENTATION` tras implementar `getByPersonNif`.

## Referencias
- Fuente oficial: OpenID4VCI (draft), RFC 8707 (Resource Indicators), IETF Token Status List, OAuth Attestation-Based Client Authentication, ISO 18013-5 (mDL).
- Material interno relacionado:
  - [[HANDOFF-fnmt-credential-offer-401]] — `HANDOFF-fnmt-credential-offer-401.md` (POR pre-auth: 401 en `/credential-offer` + token colgado por verifier).
  - [[HANDOFF-getByPersonNif-fnmt]] — `HANDOFF-getByPersonNif-fnmt.md` (POR por presentación: falta `getByPersonNif`).
  - [[preauth-401-registro-cambios]] — `preauth-401-registro-cambios.md` (registro completo de diagnóstico/cambios del AS pre-auth: cliente `eudiw-abca`, mock trust-chain, Redis, status list, proxy, parches de código del verifier, catálogos Oracle).
  - `auth-pid-par-resource-fix/README.md` + `plan-b-hotcompile/` — fix del parámetro `resource` en el PAR del AS de presentación (`PARProvider`).
  - Carpetas de workaround referenciadas: `workaround-statuslist/`, `verifier-statuslist-fix/plan-b-sin-registro/`, `corpme-nifpath-fix/`.
  - Notas de memoria relacionadas: "PDI POR (presentation during issuance)", "CEBSI redeploy: PDI/mDL fixes", "Firma mdoc por credencial en CEBSI".
- Personas que saben de esto: equipo FNMT (verifier Kaytrust, representative-credential-request), (por asignar).

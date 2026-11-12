---
tema: ADR-000 Compatibilidad 100% con EUDI Wallet (plan de PRs)
estado: borrador
actualizado: 2026-11-12
responsable: (por asignar)
tags: [decision, arquitectura, eudi, oid4vci, interop]
capa: interno
---

# ADR-000 — Compatibilidad con la EUDI Reference Wallet: llevar los parches de demo a producto

> **Borrador a renumerar.** Destila las decisiones de arquitectura/compatibilidad ya tomadas al convertir
> los parches de la demo `cebsi-aks-dev` en cambios de producto para FNMT. Varias decisiones son
> independientes entre sí; se listan por separado. Los puntos marcados **(DUDOSO)** quedan para confirmar
> con el compañero.

## Estado

Propuesta. Conjunto de decisiones aceptadas a nivel de diseño (esbozos de PR revisados), pendientes de
implementación y de renumeración de este ADR.

## Contexto

En la demo `cebsi-aks-dev` se logró interoperar con la EUDI Reference Wallet aplicando parches en caliente
(`plan-b`: initContainers que compilan al vuelo), mocks de confianza y relajaciones marcadas "no-fatal" o
"advisory". Nada de eso es entregable a FNMT. El objetivo es la compatibilidad de extremo a extremo
(oferta → token → nonce → credential con proof de key attestation → **MDOC_POR emitida**) con una wallet de
referencia **sin modificar**, entregando únicamente **imagen de CI + configuración**, sin parches en caliente,
sin mocks y sin relajar seguridad. Las normas/perfiles que lo motivan: OID4VCI (key attestation, proofs),
IETF Token Status List, y el perfil de confianza EUDI (WIA attestation-based, anclas de CA EUDI).

Afecta a tres repos propios (verifier Kaytrust, issuer Kaytrust, Authorization Server pre-authorized-code) y a
dos componentes internos de FNMT (`datasource-corpme`, `issuance-request`).

## Decisión

### D0 · Principio rector: lo relajado en dev se vuelve política configurable con default seguro

- **Contexto:** en dev varias validaciones se pusieron permisivas (advisory=0, `true` por defecto, mocks) para
  avanzar.
- **Decisión:** en producción no se relaja seguridad. Cada relajación de dev se reimplanta como **política
  configurable por entorno con default seguro**, y cada PR entrega cambio + tests + nota de configuración +
  criterios de aceptación, sin romper los flujos existentes (W3C statusList2021/bitstringStatusList, clientes
  no-wallet, `client_credentials`).
- **Consecuencia:** el criterio de cierre ("100% compatible") exige el flujo completo con confianza EUDI
  configurada, sin mocks ni parches, y suite de tests verde (unit + integración con fixtures).

### D1 · Resolver la clave del titular desde `key_attestation.attested_keys[kid]` (OID4VCI)

- **Contexto:** la wallet EUDI manda proofs cuyo header no trae `jwk`; `kid` es un **índice numérico** a
  `attested_keys` dentro del `key_attestation` (JWT del header). Verifier e issuer fallaban al no resolver la
  clave ("Could not resolve the proof signing key from proof header jwk/kid"). (PR-V1 en verifier
  `ExtractorService`; PR-I1 en issuer `ImprovedIssuanceService.resolveProofSigningKeyThumbprint`.)
- **Decisión:** si no hay `jwk` y `kid` es índice numérico, resolver la clave pública desde
  `key_attestation.attested_keys[kid]`, usando `JWTHeader.getKeyAttestation()` + `JsonWebToken` de la propia
  librería. Se mantienen intactos los caminos `jwk`/`x5c`/`did:key:`.
- **Alternativas descartadas:** el parche de demo parseaba los bytes del header a mano y hacía early-return; se
  descarta por frágil y poco testeable. Se encapsula en un helper package-private y se integra en el punto donde
  se decide la clave.
- **Consecuencias:** índice fuera de rango / key_attestation no parseable → `empty()` y cae al error "no
  resoluble" existente **(DUDOSO:** decidir si se prefiere un error específico "attested_keys[kid] inexistente"
  en vez de caer al genérico**)**. La firma del proof y la validación de la propia KA no se tocan.

### D2 · Decodificar IETF Token Status List leyendo `bits` del claim

- **Contexto:** el verifier solo soportaba W3C `statusList2021`/`bitstringStatusList`; la EUDI usa IETF Token
  Status List (`typ: statuslist+jwt`, payload `status_list:{bits,lst}`). La demo asumía `bits=1`. (PR-V2.)
- **Decisión:** añadir tipo `TokenStatusListJWT` y un decodificador
  `getTokenStatusListValue(index, bits, lst)` en `verification-library`: base64url → DEFLATE/zlib (RFC1950) →
  leer `bits` bits en el índice, LSB primero. Leer `bits` ∈ {1,2,4,8} del claim, no asumir 1.
- **Alternativa descartada:** asumir `bits=1` (demo) — incorrecto para listas con más de un bit por entrada.
- **Consecuencias:** errores específicos (no el genérico `E809306`) para índice fuera de rango (`IndexOutOfBounds`)
  y `bits` inválido. Sin regresión en los formatos W3C.

### D3 · La Status List puede estar firmada por un emisor distinto de la attestation

- **Contexto:** `checkAttestationRevocation` exigía que la hoja del `x5c` de la Status List coincidiera con la
  de la attestation; en EUDI son emisores distintos (→ `E809336`). (PR-V3, `CredentialStatusVerifierService`.)
- **Decisión:** no pasar el `x5c` de la attestation como cadena externa al validar la Status List; la lista se
  valida con su propio `x5c` y, si hay, contra las anclas de confianza (ver D4).
- **Alternativa descartada:** mantener la suposición de mismo emisor — incompatible con el modelo EUDI.
- **Consecuencia:** attestation (p. ej. CA-EU) y status list (CA-UT) con CAs distintas validan correctamente;
  caso de mismo emisor sin regresión.

### D4 · Modelo de confianza: anclas EUDI configurables + resolución resiliente (decisión transversal)

- **Contexto:** la demo usaba un `/trust-anchors` hardcodeado y, si una lista no era alcanzable, abortaba o
  concedía confianza en silencio. (PR-V4, `TrustAnchorResolverUtils`; reutilizado por AS1-B y coherente con V7.)
- **Decisión:** (a) anclas de confianza **adicionales configurables** por mecanismo soportado (propiedad
  `trust-anchors.pemLocations` / secret / volumen con PEM de CAs EUDI), default vacío; (b) el fallo al resolver
  **una** lista no aborta las demás ni las anclas configuradas. Nunca se concede confianza en silencio: solo se
  añaden anclas **explícitamente** configuradas.
- **Alternativas descartadas:** `/trust-anchors` hardcodeado (demo); abortar toda la resolución por una lista
  inalcanzable.
- **Consecuencias:** con los CA EUDI configurados, la cadena de la Key Attestation y de las Status Lists valida
  aunque la lista oficial no sea alcanzable; sin config, comportamiento estándar. Es el mecanismo base que
  reutilizan el AS (D9) y la política de proveedores (D8). **(DUDOSO:** aprovisionamiento y rotación de CAs
  EUDI, y decisión preprod vs prod para el piloto FNMT.)**

### D5 · Enviar `Accept: application/statuslist+jwt` al descargar Status Lists

- **Contexto:** el cliente usaba el `Accept` por defecto e `issuer.eudiw.dev` respondía 404; en dev se sorteó
  con un proxy que reescribía la cabecera. (PR-V5, `VerificationClient.getStatusList`.)
- **Decisión:** fijar `Accept: application/statuslist+jwt` (y `+cwt` si aplica mdoc) en el cliente HTTP.
- **Alternativa descartada:** el proxy reescritor de cabeceras de dev (`workaround-statuslist/`) — se elimina.
- **Consecuencia:** descarga directa sin proxy (200).

### D6 · `preferred_key_storage_status_period` es preferencia, no requisito duro

- **Contexto:** el verifier exigía que el `key_storage_status.exp` de la KA siguiera vigente ≥ 31.536.000 s
  (1 año = el `PT8760H` que declara la credential config). La KA de la wallet de referencia trae ~90 días →
  rechazo `EISSUER039` / `KEY_STORAGE_STATUS`. En OID4VCI es una **preferencia**. (PR-V6 + HANDOFF
  key-storage-status; `KaValidationService.validateKeyStorageStatus`.)
- **Decisión:** dos vías equivalentes para el fix inmediato y una vía limpia a futuro:
  - **(A) Config, sin código (recomendada):** quitar o bajar `preferred_key_storage_status_period` en el CONTENT
    de la `CREDENTIAL_CONFIGURATION` (vía panel admin o re-escribiendo el CLOB; corregir también el DML de seed
    para que no reaparezca). El issuer lee ese valor, así que basta con esto.
  - **(B) Código (lo hecho en cebsi):** en `validateKeyStorageStatus`, exigir solo que el status **no esté
    caducado** (`minimumExpiration = 0`).
  - **Vía limpia a futuro:** umbral **configurable por entorno**
    (`verifier.key-storage-status.minimum-period-seconds`, default razonable), sin hardcodear 0 ni 1 año.
- **Alternativa descartada:** tratar la preferencia como requisito duro (comportamiento stock que rechaza la
  wallet de referencia).
- **Consecuencia:** la KA con status ~90 días valida; un status **caducado** sigue rechazándose. (A) no toca
  código pero vive en datos; (B) necesita redeploy del verifier.

### D7 · Fallo controlado en la resolución de la lista de proveedores

- **Contexto:** la demo devolvía `true` cuando la lista de proveedores era inalcanzable, concediendo confianza
  en silencio. (PR-V7, `ProviderTrustChainValidationService.validate`.)
- **Decisión:** distinguir "lista inalcanzable/ilegible" de "proveedor no está en la lista", con política
  configurable; en producción, inalcanzable **no** concede confianza (default: no concede).
- **Alternativa descartada:** conceder confianza por defecto ante fallo de red (demo).

### D8 · AS: cliente dinámico por WIA (`client_id = sub`) y retirada del mock de confianza

- **Contexto:** el Authorization Server pre-authorized-code exigía dar de alta estáticamente el `client_id` de
  la wallet (`eudiw-abca`) en `OAUTH2_REGISTERED_CLIENT` y usaba `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true`
  para saltar la validación de la cadena de confianza de la WIA. (PR-AS1; AS inspeccionado por **descompilación**.)
- **Decisión:** (Parte A) aceptar dinámicamente, en `attest_jwt_client_auth`, el `client_id` cuando coincide con
  el `sub` de una WIA válida de un wallet provider de confianza (`client_id == sub(WIA) == iss(PoP)`),
  construyendo un `RegisteredClient` en memoria con los métodos/grants/scopes del flujo, sin alta estática por
  wallet provider. (Parte B) retirar el mock: la confianza de la WIA se valida de verdad contra las anclas EUDI
  configuradas (las mismas de D4).
- **Alternativas descartadas:** alta estática de cliente por cada wallet provider (demo); mock de confianza.
  **Alternativa mínima registrada** (si no se quiere tocar el binding del pre-authorized code): tratar
  `WALLET_PUBLIC_CLIENT_ID` como **lista** de providers de confianza y resolver el `RegisteredClient` por el
  `sub` contra esa lista.
- **Consecuencias:** depende de D4. El diff línea a línea requiere **clonar el repo del AS** (tag `17003.0.0`).
  **(DUDOSO:** `VERIFIER_AUTHORIZATION` requiere prefijo `Bearer` — documentar o validar al arranque; mecanismo
  exacto de provisión de `provider_trust_lists` vs anclas configuradas.)**

### D9 · Contrato de token issuer → datasource: claim `requestId` (por decidir el lado)

- **Contexto:** `datasource-corpme` devuelve 500 `CORPME_TECHNICAL_ERROR` / `Missing requestId claim in
  Authorization token`; el token se valida pero falta el claim `requestId` (= `xCorrelationId`). Síntoma de
  desajuste de versión issuer ↔ datasource. (PR-DS1, componentes FNMT.)
- **Decisión (pendiente de confirmar el lado):** alinear versiones y fijar el contrato.
  - **Opción A (preferida si el contrato lo exige):** el **issuer** incluye `requestId = xCorrelationId` al
    construir el token de servicio (`authorization_token`).
  - **Opción B:** el **datasource** hace `requestId` opcional o lo deriva de `X-Correlation-Id`.
- **Consecuencia / (DUDOSO):** decidir qué componente lo pone según las versiones acordadas para el release
  FNMT; evitar divergencia de versiones. Requiere los repos/owners de `datasource-corpme` e `issuance-request`.
  Además, emitir de verdad necesita **dato real de CORPME** (POR) para un sujeto de prueba (PR-DATA1, entorno).

### D10 · Esquema y seeds de `issuance-request` por migración idempotente

- **Contexto:** `ERROR_DESCRIPTION` (1000) se trunca con `ORA-12899`; los catálogos `ISSUANCE_REQUEST_STATE`
  (sin el estado inicial `RECEIVED`) y `PROOF_TYPE` (vacío, sin `JWT`) estaban desalineados con el código, y en
  dev se insertaron a mano. (PR-SR1.)
- **Decisión:** ampliar `ERROR_DESCRIPTION` a `VARCHAR2(4000)` (o CLOB; opcional truncar defensivamente antes de
  persistir) y sembrar los catálogos vía **migración/seed idempotente** (`INSERT ... WHERE NOT EXISTS`),
  reconciliando la máquina de estados (incluir `RECEIVED`) con la versión del servicio desplegada.
- **Alternativa descartada:** inserciones manuales en cada despliegue (dev).
- **Consecuencia:** un despliegue limpio en FNMT arranca con los catálogos completos y persiste errores largos
  sin excepción.

## Alternativas consideradas (resumen transversal)

- **Parches en caliente / `plan-b` (initContainers que compilan al vuelo):** descartados para entrega; solo
  demo. Todo debe ir por imagen de CI + configuración.
- **Mocks y relajaciones "advisory=0 / true por defecto":** descartados en producción; se sustituyen por
  política configurable con default seguro (D0).
- **Proxy reescritor de cabeceras para status lists:** descartado (D5).

## Consecuencias

- **Positivas:** una EUDI Reference Wallet sin modificar completa el flujo hasta `MDOC_POR` emitida, con
  confianza EUDI real y sin parches; base de confianza (D4) reutilizada por verifier, issuer y AS.
- **Negativas / deuda técnica asumida:** dependencia de clonar repos aún no disponibles (AS, `datasource-corpme`,
  `issuance-request`) para producir diffs definitivos; decisiones de versión/propiedad FNMT pendientes (D9);
  provisión/rotación de CAs EUDI por definir (D4); el fix D6-A vive en datos (credential config) y debe
  protegerse en el DML de seed.
- **Qué revisar si cambia la norma / el ARF:** umbrales y preferencias OID4VCI (D6), formato de Token Status
  List y valores de `bits` (D2), perfil de confianza EUDI y anclas de CA (D4, D8), esquema de oferta
  (`openid-credential-offer://` estándar, no `eu-eaa-offer://`) y TTL del pre-authorized code (300 s)
  **(DUDOSO: documentar o revisar)**.

## Pendientes para preguntar al compañero (DUDOSO)

- D1: ¿error específico para `attested_keys[kid]` inexistente o caer al genérico?
- D4/D8: mecanismo y rotación de CAs EUDI; preprod vs prod; `provider_trust_lists` vs anclas configuradas;
  prefijo `Bearer` en `VERIFIER_AUTHORIZATION`.
- D9: ¿qué lado pone `requestId` (issuer vs datasource)? Versiones acordadas para el release FNMT.
- Transversal: TTL del pre-authorized code (300 s); conservar como *fixtures* los vectores que caducan
  (WIA + PoP + DPoP + proof con key_attestation + Status Lists + CAs EUDI) para los tests V1–V7 e I1.

## Referencias

- Norma / perfiles: OID4VCI (key attestation, proofs, `preferred_key_storage_status_period`),
  IETF Token Status List, perfil de confianza EUDI (WIA attestation-based), ARF.
- Ficheros origen (en la raíz del repo `02_EUPLAT-Claude`):
  - `plan-prs-eudi-compatibilidad.md`
  - `pr-v1-esbozo.md`
  - `pr-v2-v5-i1-esbozo.md`
  - `pr-as1-esbozo.md`
  - `pr-ds1-sr1-esbozo.md`
  - `HANDOFF-key-storage-status-period.md`
  - (citado por el plan) `informe-final-eudi-interop-y-despliegue-fnmt.md`

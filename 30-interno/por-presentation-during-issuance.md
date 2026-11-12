---
tema: POR (Power of Representation) y Presentation During Issuance (PDI)
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: OpenID4VCI (presentation-during-issuance) / ETSI TS 119 602 V1.1.1 / PID rulebook
actualizado: 2026-11-12
responsable: (por asignar)
tags: [por, pdi, openid4vp, openid4vci, corpme, mdoc, trust, authorization-server]
capa: interno             # interno | curado
---

# POR (Power of Representation) y Presentation During Issuance (PDI)

## En una frase
Emitir la credencial de representante (**MDOC_POR**) exigiendo que el titular **presente su PID**
durante la emisión: del PID se extrae el **DNI**, se consulta **CORPME** y se emite (o se rechaza si
no hay poderes). El "presentar una credencial para poder obtener otra" es el patrón **Presentation
During Issuance (PDI)**.

## Contexto / dónde encaja
- Es el **mismo patrón PDI** que ya está diseñado/probado para la **credencial de EDAD** (presentar
  PID → el AS mete `birth_date` en el token → datasource calcula `age_over_16/18`). POR cambia
  "calcular edad desde `birth_date`" por "consultar CORPME desde el DNI".
- Toca casi todo el stack `eaa-provider` (`cebsi-aks-dev`): issuer (OID4VCI), authgateway
  (vc-presentation), AS de presentación (`auth-server-pid` / `/auth-pid`), inbox (OID4VP),
  verifier/verifier-mdoc, datasource-corpme, attestation-mdoc + signer, y las **trust lists** de la CE.
- Fichas relacionadas: [[cebsi-mdoc-signing-per-credential]] (firma por credencial),
  [[cebsi-redeploy-pdi-mdl-fixes]] (redeploy que rompió emisión), [[eudiplo-engine-gotchas]].

## Cómo funciona (lo real, no la teoría)
Flujo objetivo (oferta `MDOC_POR_PRESENTATION`, grant `authorization_code`):
1. **Inicio** de solicitud de POR (portal/app) → oferta de `MDOC_POR_PRESENTATION`.
2. El issuer apunta la autorización al **AS de presentación** (`.../auth-pid`), **no** al
   pre-authorized-code. La wallet va a `/oauth2/par` → `/oauth2/authorize`.
3. El AS **pide presentar el PID** (consulta OpenID4VP vía inbox; `INBOX_PRESENTATION_QUERY_ID=pid_mdoc_fnmt`),
   lo **verifica** y **emite el access token con los claims del PID** (el DNI).
4. El issuer llama a **`datasource-corpme`**, que (objetivo) toma el **DNI del token** y consulta CORPME
   (hoy mock en dev; real en FNMT).
5. Con datos → forma+firma **MDOC_POR** (`attestation-mdoc` + `signer`) y entrega; sin datos → **rechazo**
   claro (camino `EISSUER…` ya observado en logs).

Estado real del wiring (config dir `por-presentation-config/`, 2026-10-09):
- `auth-server-pid` ya **mapea** `POR_ISSUANCE_PRESENTATION` → `MDOC_POR_PRESENTATION`; el cliente
  `eudiw-abca` ya incluye el scope `POR_ISSUANCE_PRESENTATION`; la presentación del PID ya está cableada.
- **Faltaba** la fila `CREDENTIAL_CONFIGURATION` del issuer para `MDOC_POR_PRESENTATION` +
  `authorization_code` (sin ella → `EISSUER035 ... are not valid`). Se resuelve con
  `alta-MDOC_POR_PRESENTATION.sql` (CONTENT = el de `MDOC_POR` con `authorization=authorization_code`
  → `/auth-pid`, `scope=POR_ISSUANCE_PRESENTATION`, manteniendo claims de poderes, datasource CORPME,
  `automatic_issuance_key.x5c`). También existe `scripts_presentacion_POR_only.sql` (datasource "Corpme
  con Presentación").
- El AS de presentación (`auth-server-pid`, imagen `authorization-server-pid:17001.0.1`) **sí se desplegó**
  (~2026-10-07, como estaba planificado) — ya no es el gap que señalaba la viabilidad del 2026-10-06.
- El 2026-10-08 se **desbloqueó el flujo PDI** end-to-end para `MDOC_MDL_PRESENTATION` hasta el paso de
  confianza de la wallet (ver Gotchas: fueron 4 eslabones). POR comparte ese mismo camino.

## Qué dice la norma vs qué hacemos nosotros
- **Autorización por presentación (PDI):** nos ceñimos al patrón OpenID4VCI/OpenID4VP (authorization_code
  + presentación), reutilizando el que ya existe para EDAD. Convive con el flujo antiguo de POR por
  `pre-authorized_code` + **formulario** (DNI tecleado, `person_nif` en `representative-credential-request`),
  pero **PDI es otro modo de autorización** y no conviene mezclarlos.
- **`resource` (RFC 8707):** la wallet manda `resource` en el PAR; el `auth-server-pid` lo rechazaba
  (`unsupported authorization request parameter 'resource'`). Workaround/fix: **tolerar** `resource`.
- **`Accept` (negociación de contenido HTTP):** la wallet manda una **lista** válida; el inbox comparaba
  con `equals`. Fix conforme = negociar por tipo/subtipo (no `contains`, que sería inseguro).
- **Trust list `LoTELegalNotice` (ETSI TS 119 602 §6.3.11):** cebsi lo emite como **objeto multilingüe**
  `{"value","lang"}` — que es **LO CONFORME**. La lib de la wallet lo modela como **String plano** → no
  parsea → `Untrusted x5c`. **El bug está en la app, no en la lista.** Interop sin romper conformidad:
  (A) omitir `PolicyOrLegalNotice` (opcional), o (B) usar `LoTEPolicy` multilingüe `{uriValue,lang}`.
- **Firma de MDOC_POR:** cada credencial firma con el cert de su `automatic_issuance_key` (alias keystore
  + x5c). POR debe pasar a firmarse con el DS **FNMT pub-EAA CORPME** (`pubeaa-corpme-chained`), pero la
  wallet **no confiará** hasta que la CE publique `pub-eaa-providers.json` con ese cert (hoy HTTP 403).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El linchpin NO era config, era el AS de presentación.** La viabilidad (2026-10-06) descubrió que en
  cebsi solo había **UN** authorization server (el pre-authorized-code); el "AS PID" que convierte la
  presentación en token con claims **no estaba desplegado** (gap de especificación **GAP-076**). Se
  desplegó ~2026-10-07; a partir de ahí el trabajo es config + 4 fixes.
- **Los 4 eslabones del desbloqueo PDI (2026-10-08), muchos en caliente/plan-B** → **cualquier redeploy
  limpio los borra** (scripts `revertir-*.sh` en el bastión):
  1. `auth-server-pid`: tolerar `resource` en el PAR (código, 1 línea; owner AEAD/FNMT).
  2. `authgateway`: `ROUTE_SERVICE_INBOX=http://inbox-service:8080` (config; la var estaba con nombre
     equivocado `ROUTE_ENDPOINT_INBOX` → default `localhost:8092` → 500). Mismo fallo en
     `authgateway-in-person-config` si se usa in-person.
  3. `inbox` (OID4VP): `Accept` por negociación, no `equals` — **código de Kaytrust (vendor externo)**.
  4. trust list `LoTELegalNotice` como objeto multilingüe (ver arriba).
- **`LoTELegalNotice` tumba PID, POR y mDL a la vez.** El campo está también en `PIDProviders.jwt` y
  `WalletProviders.jwt`; por eso la build "MODIFIED REFERENCE BUILD" de la wallet bloquea **incluso la
  emisión del PID** pre-autorizada. Es la **raíz común**. Aplicar la variante A/B al menos a
  `PIDProviders.jwt` y `WalletProviders.jwt`.
- **mDL:** falta publicar `MDLProviders.jwt` (tipo de lista propio `EUMDLProvidersList`, namespace
  `trust.ec.europa.eu`); sin ella el provider mDL "no puede ser verificado".
- **Firma POR bloqueada por lista pub-EAA:** `pub-eaa-providers.json` da **HTTP 403** (no publicada). Es
  **precondición dura**: hasta que dé 200 y contenga el SKI `ZSN33+iUont4FnqM/sbsjeQGqbg=`, **no disparar**
  el cambio de firma a `pubeaa-corpme-chained`. Ver [[cebsi-mdoc-signing-per-credential]].
- **`datasource-corpme` todavía lee el DNI del formulario**, no del token (objetivo: `subject_* = NOTUSED`
  como en AV). Es **cambio en componente FNMT**.
- **Gotcha SQL*Plus** en las altas: líneas <2499 (troceado a 2000) + `SET DEFINE OFF`; CLOB troceado
  (`v := v || '…'`) para evitar SP2-0341; altas idempotentes.

## Preguntas abiertas / sin confirmar
- **Estado actual exacto tras el redeploy del 2026-10-27** (que rompió emisión, ver
  [[cebsi-redeploy-pdi-mdl-fixes]]): ¿qué plan-B siguen vivos y cuáles se perdieron? ¿`MDOC_POR_PRESENTATION`
  llega hoy a emitir end-to-end o está bloqueado por trust lists?
- **¿Se publicó ya `pub-eaa-providers.json`** con el cert CORPME (pasa de 403→200)? Sin eso, POR no firma
  con el cert notificado ni la wallet confía.
- **Fix upstream de `LoTELegalNotice`**: ¿se pidió el issue a la lib `eudi-lib-kmp-etsi-1196x2`? Mientras
  tanto vivimos de la variante A/B en las listas.
- **Fix del `Accept` del inbox**: ¿lo asume Kaytrust (vendor) o se mantiene plan-B/overlay?
- **Claim exacto del DNI en el PID** (`personal_administrative_number` vs `document_number`) para la DCQL
  y el mapeo a CORPME.
- **¿Quién cambia `datasource-corpme`** (FNMT) para leer el DNI del token, y cuándo hay **CORPME real**?
- **Mismo dispositivo vs cross-device** (uso real del `inbox`) y quién orquesta el inicio (portal vs app).

## Referencias
- Material interno:
  - `viabilidad-presentation-during-issuance-POR.md` (veredicto, mapeo de componentes, GAP-076, plan ruta B).
  - `HANDOFF-pdi-fixes-dev.md` (los 4 eslabones del desbloqueo PDI, 2026-10-08).
  - `HANDOFF-por-pubeaa-corpme.md` (firma POR con cert FNMT pub-EAA CORPME; bloqueo lista 403).
  - `por-presentation-config/` (README + `alta-MDOC_POR_PRESENTATION.sql`, `scripts_presentacion_POR_only.sql`,
    `MDOC_POR.json`, `MDOC_MDL_PRESENTATION.json`).
  - Patrón EDAD: `03-proveedor-eaa/02-funcionalidades/verificacion-edad-mayoria-16.md`.
- Fuente oficial: OpenID4VCI (presentation during issuance) · OpenID4VP · RFC 8707 · ETSI TS 119 602
  V1.1.1 (§6.3.11/§6.1.4) · PID rulebook.
- Personas que saben de esto: (por asignar) — equipos FNMT (datasource-corpme, trust lists), AEAD/FNMT
  (`auth-server-pid`), Kaytrust (inbox, vendor externo), CE (publicación de listas pub-EAA/MDL).

---
tema: Status Lists / revocación (Token Status List) y sus bloqueos
estado: borrador          # borrador | revisado | curado
fuente: mixto
version_norma: IETF draft-ietf-oauth-status-list (Token Status List)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [revocacion, token-status-list, trust, tls, rprc, wia, verifier, workaround]
capa: interno             # interno | curado
---

# Status Lists / revocación (Token Status List) y sus bloqueos

## En una frase
La **Token Status List** (IETF) es el mecanismo por el que una credencial/atestación publica su
estado de revocación: un documento firmado que la wallet o el verifier descarga y del que leen un bit
por índice; hoy nos bloquea en tres sitios distintos (TLS del host, cabecera `Accept`, y quién firma
la lista), y arrancamos con workarounds de TEST.

## Contexto / dónde encaja
Afecta a tres validaciones de confianza distintas, que conviene no mezclar:
- **RPRC del emisor** (la wallet valida la revocación del certificado de registro del emisor) →
  [[HANDOFF-wallet-RPRC-statuslist-TLS-block]].
- **WIA / Wallet Attestation** (el verifier/`pre-auth` valida la revocación de la atestación de la
  wallet) → [[incidencia-kaytrust-verifier-status-list]] y [[INTEROP-WIA-statuslist-trust]].
- Relacionadas: [[cebsi-redeploy-pdi-mdl-fixes]] (redeploy revierte flags; "plan B inbox P-384"),
  [[HANDOFF-IOS-TLS-CT-fnmt]] (mismo origen TLS/FNMT, síntoma iOS/CT distinto).

## Cómo funciona (lo real, no la teoría)
- **Formato:** Token Status List IETF; lista firmada (JWT con cabecera `x5c`, o variante CWT),
  decodificada como base64url + zlib/DEFLATE, `bits=1`, se lee el bit del índice (valor EUDI).
- **Descarga:** por HTTP GET a la `uri`/`status` que trae la propia credencial. La spec exige pedirla
  con `Accept: application/statuslist+jwt` (o `+cwt`).
- **Dónde se publican las que consumimos (todas de referencia/terceros, no nuestras):**
  - RPRC del emisor FNMT → `https://wrprc.dev.credenciales.fnmt.es/token-status-list/...`.
  - WIA de la wallet de referencia EUDI → `https://issuer.eudiw.dev/token_status_list/...`,
    firmada por `PID DS - 003` → `PID Issuer CA - UT 02`.
- **Validación de confianza (verifier Kaytrust):** `StatusListTrustValidationService` selecciona
  entradas ETSI LoTE por rol de proveedor y valida el `x5c` de la lista contra la LoTE de la CE
  (`wallet-providers.json`, servicios `… CA02 * Revocation`).

## Qué dice la norma vs qué hacemos nosotros
La norma IETF separa al **Status Issuer** del emisor del token (pueden ser entidades distintas) y
fija la cabecera `Accept`. Nuestros bloqueos vienen justo de implementaciones que no respetan eso:
el verifier pide con `Accept` por defecto y asume que la lista la firma la misma clave que la
atestación. Arrancamos con workarounds de TEST (proxy + parche de fuente) hasta que corrijan upstream.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **[RPRC/TLS] El bloqueo no es la status-list ni el RPRC: es el TLS del host que la sirve.** FNMT rotó
  el cert de servidor a `AC SERVIDORES SEGUROS TIPO2 G2R` (root `AC RAIZ FNMT-RCM SERVIDORES SEGUROS
  G2R`), raíz **no presente** en trust stores. La wallet autentica el RPRC OK pero no puede leer la
  lista → `CertPathValidatorException: Trust anchor ... not found` (en JWT y reintentando en CWT) →
  `REVOCATION_STATUS_UNKNOWN` → `issuerRegistration=Failed` → **bloquea la emisión del PID**.
  `curl -k` da 200 (el servicio existe); `curl -v` falla por CA. Arreglo real = servidor; desbloqueo
  TEST = añadir la raíz G2R como anchor **solo** para `*.dev.credenciales.fnmt.es`.
  Fuente: `HANDOFF-wallet-RPRC-statuslist-TLS-block.md`.
- **[WIA/Accept] El verifier 17008.0.4 pide la lista con `Accept` por defecto de `RestTemplate`**
  (`text/plain, application/json, ...`) y `issuer.eudiw.dev` devuelve **404** por negociación de
  contenido en cuanto aparece `application/json`. Sin cabecera o con `application/statuslist+jwt` → 200.
  Resultado: `unauthorized_client` aunque la WIA y el PoP sean válidos.
  Fuente: `incidencia-kaytrust-verifier-status-list.md`.
- **[WIA/firma x5c] Segundo bloqueo tras sortear el 404:** el verifier exige que la hoja del `x5c` de
  la **lista** coincida con la de la **atestación** (`validateCertificateChains`), y si difieren lanza
  "externally supplied x5c leaf key does not match", reetiquetado como **E809336 "not trusted"** (el
  motivo real no se loguea). Pero la lista la firma `PID DS - 003`, no el wallet provider → falla.
  Fuente: `incidencia-kaytrust-verifier-status-list.md`.
- **[WIA/trust LoTE] Tercer ángulo (gap de interop, no config nuestra):** incluso validando bien, el
  verifier exige que el firmante de la status-list de una atestación de *wallet-provider* sea un
  servicio de revocación **notificado en la LoTE `wallet-providers.json`** (`… CA02 EU Revocation`).
  La wallet de referencia la firma con el **PKI del emisor** (`PID Issuer CA - UT 02`) → "Attestation
  status list is not trusted". Todo el resto del verdict (integrity, trust_chain, dates, claims, PoP)
  sale VALID; el único fallo es `status`. Fuente: `INTEROP-WIA-statuslist-trust.md`.
- **El flag mock se revierte en cada redeploy.** `MOCK_WALLET_PROVIDER_TRUST_CHAIN_ENABLED=true` (en
  `pre-auth` y `auth-server-pid`) + `MOCK_WIA_TRUST_CHAIN_ENABLED` / `MOCK_KA_TRUST_CHAIN_ENABLED`=true
  (en `issuer`) omiten la validación de trust-chain **incluida la confianza de la status-list**.
  Reaplicar tras cada despliegue. Fuente: `INTEROP-WIA-statuslist-trust.md` §4.

## Plan B / workarounds disponibles (TEST, no producción)
- **Proxy que reescribe `Accept`** (`workaround-statuslist/`): nginx `statuslist-proxy` en namespace
  `eaa-provider`, escucha 8443 TLS (secreto autofirmado `statuslist-proxy-tls` para `issuer.eudiw.dev`)
  y sobre `/token_status_list/` fuerza `Accept: application/statuslist+jwt` hacia `issuer.eudiw.dev`.
  `aplicar.sh paso1` crea cert+proxy y prueba; `paso2` repunta el verifier. Resuelve solo el 404.
  Fuente: `workaround-statuslist/01-proxy.yaml`, `aplicar.sh`, `revertir.sh`.
- **Parche de fuente del verifier** (`verifier-statuslist-fix/`): dos cambios en el verifier Kaytrust:
  (1) `CredentialStatusVerifierService` deja de pasar el `x5c` de la atestación como cadena externa
  (`extractX5cList(...)` → `null`); (2) `VerifierService` soporta el formato IETF Token Status List
  (typ `statuslist+jwt`, `status_list{bits,lst}`, decodifica base64url+zlib y lee el bit). Dos vías de
  despliegue: imagen reconstruida y subida a ACR (`construir-desplegar.sh`, tag `17008.0.4-statuslistfix`)
  o, **sin registro**, compilar dentro del clúster vía initContainers (`plan-b-sin-registro/`:
  `apply-edits.py`, `desplegar.sh`). Deja backups `.before-planb.yaml`; `revertir.sh` vuelve a la imagen
  original sin tocar el proxy. Fuente: `verifier-statuslist-fix/` y `plan-b-sin-registro/`.

## Preguntas abiertas / sin confirmar
- **¿Quién debe firmar la revocación de una WIA?** Postura verifier (servicio de revocación de
  wallet-provider notificado en LoTE) vs. referencia EUDI (PKI del emisor). A aclarar en el evento de
  interop; ambas tienen base. (`INTEROP-WIA-statuslist-trust.md` §3/§5.)
- **"Plan B inbox P-384 1.0":** mencionado en memoria/[[cebsi-redeploy-pdi-mdl-fixes]] pero **no
  aparece** en estos ficheros de status-list. ¿Es el mismo plan B o uno distinto (mocks de trust-chain)?
  Verificar con el compañero y enlazar la fuente correcta.
- **TLS FNMT (RPRC):** ¿hay fecha para que el servidor reencadene a una raíz distribuida o se distribuya
  la raíz G2R? ¿Se aplicó ya el anchor acotado de TEST en alguna build de wallet?
- **Formato esperado por el verifier:** ¿`+jwt` o `+cwt`? El proxy fuerza `+jwt`; confirmar que es el
  que espera siempre el verifier.
- ¿Existe ya opción de config upstream para hacer **no bloqueante** la comprobación de `status` de la
  WIA (pedida en la incidencia) o seguimos dependiendo de proxy/parche?

## Referencias
- Fuente oficial: IETF draft-ietf-oauth-status-list (Token Status List), sección "Status List Request".
- Material interno relacionado: `HANDOFF-wallet-RPRC-statuslist-TLS-block.md`,
  `incidencia-kaytrust-verifier-status-list.md`, `INTEROP-WIA-statuslist-trust.md`,
  `workaround-statuslist/`, `verifier-statuslist-fix/` (+ `plan-b-sin-registro/`).
- Personas que saben de esto: (por asignar) — autor de los HANDOFF; soporte Kaytrust Provider (verifier).

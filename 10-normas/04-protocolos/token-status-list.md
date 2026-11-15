---
tema: Token Status List (IETF) — estado/revocación de credenciales
estado: borrador          # borrador | revisado | curado
fuente: "norma: draft-ietf-oauth-status-list (IETF OAuth WG)"
version_norma: draft-ietf-oauth-status-list-21 (21 jun 2026, título "Token Status List (TSL)"); en cola del RFC Editor
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [status-list, revocacion, estado, jwt, cwt, oauth, revocation]
capa: curado             # interno | curado
id: token-status-list
node_type: Estandar
in_force: true
provenance: { instrumento: "IETF Token Status List", version: "draft-ietf-oauth-status-list-21 (2026-06-21)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: usa, destino: cwt-rfc8392 }
  - { tipo: referencia, destino: norevavail-rfc9608 }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
---

# Token Status List (IETF) — estado/revocación de credenciales

## En una frase
Mecanismo compacto para publicar el **estado (válido / revocado / suspendido)** de muchas credenciales a la vez usando una lista de bits comprimida; es la base de **revocación** en la EUDI Wallet.

## Contexto / dónde encaja
- Resuelve la revocación/estado de las credenciales emitidas por [[openid4vci]] y comprobadas en una presentación [[openid4vp]].
- Cada credencial (mdoc, SD-JWT VC) referencia una posición dentro de una **Status List**; el verificador consulta esa lista para saber si sigue válida.
- Preserva privacidad: en lugar de un endpoint "¿está revocada esta credencial?" (que delataría al titular), se descarga una lista agregada y se mira un índice.

## Cómo funciona (lo real, no la teoría)
- **Status List**: array de bits comprimido (DEFLATE) donde cada credencial ocupa 1, 2, 4 u 8 bits (según cuántos estados haga falta distinguir).
- **Status List Token**: la lista se publica firmada, en dos representaciones:
  - **JWT** (§5.1, `typ: statuslist+jwt`).
  - **CWT** (§5.2, CBOR; encaja con el mundo mdoc/COSE).
- **`bits` por token (§4.2)**, verbatim: *"bits: REQUIRED... The allowed values for bits are 1, 2, 4, and 8."* El byte array comprimido va en `lst` (base64url en JWT; byte string en CWT).
- **Valores de estado (Status Types, §7.1)**, verbatim:
  > "0x00 - \"VALID\" - The status of the Referenced Token is valid, correct or legal."
  > "0x01 - \"INVALID\" - The status of the Referenced Token is revoked, annulled, taken back, recalled or cancelled."
  > "0x02 - \"SUSPENDED\" - The status of the Referenced Token is temporarily invalid, hanging, debarred from privilege. This status is usually temporary." (§7.1)
  `0x03` y `0x0C`–`0x0F` quedan reservados como *application specific*; el resto, para registro futuro.
- **Una posición = un estado (§7)**, verbatim: *"A Status List represents exactly one status per Referenced Token. If the Status List contains more than one bit per token... then the whole value of bits MUST describe one value."* (§7)
- **Representaciones del Status List Token**: JWT (§5.1, *"The JWT type MUST be statuslist+jwt."* §5.1) y CWT (§5.2, `statuslist+cwt`; ver [[cwt-rfc8392]]).
- **Compresión (§4.1, paso 4)**, verbatim: *"The Status Issuer compresses the byte array using DEFLATE."* (zlib).
- **Referencia desde la credencial (§6.1 Status Claim)**: claim `status` con `status_list` = { `idx` (posición), `uri` (dónde está la lista) }; `status_list` es REQUIRED dentro de `status`.
- El verificador descarga el Status List Token, descomprime, lee los bits en `idx` e interpreta el estado.
- **Precedencia (§7.1)**, verbatim: *"a Referenced Token that is evaluated as being expired (e.g. through the exp claim) but in a TSL has a status of 0x00 (\"VALID\"), is considered expired."* (§7.1)

> Pendiente: confirmar tamaño de bit usado (1-bit válido/revocado vs 2-bit con suspensión), URIs de las listas y cadencia de publicación en el proyecto.

## Qué dice la norma vs qué hacemos nosotros
- (Por completar con la implementación real: emisor publica lista, verificador la consulta).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Sigue siendo Internet-Draft** (no RFC aún): aprobado por el IESG y **en cola del RFC Editor** (estado "In Progress / First Edit" sobre la rev -21). El contenido técnico es estable pero el número de RFC y detalles finales pueden cambiar.
- 1-bit sólo distingue válido/inválido: si necesitas **SUSPENDED** hay que reservar 2 bits por credencial desde el diseño de la lista (no se puede añadir luego sin rehacer índices).
- JWT vs CWT: elegir según formato de credencial y validadores disponibles; mezclar representaciones complica al verificador.
- Caché/frescura: el `exp`/`ttl` del Status List Token marca cuánto puede fiarse el verificador; mal configurado da falsos "válidos".

## Preguntas abiertas / sin confirmar
- Número de revisión exacto implementado por los componentes (el draft avanza rápido: rev 14 era dic 2025, rev 20 abr 2026, rev 21 jun 2026) — sin confirmar cuál usa el stack.
- Si el ARF exige adicionalmente otro mecanismo de estado por formato (sin confirmar).

## Referencias
- Fuente oficial: https://datatracker.ietf.org/doc/draft-ietf-oauth-status-list/ — última rev **-21 (21 jun 2026)**, intended **Proposed Standard**, RFC Ed Queue.
- Relacionado: [[openid4vci]] (emisión), [[openid4vp]] (comprobación en presentación), [[cwt-rfc8392]] (representación CWT), [[norevavail-rfc9608]] (mecanismo de estado alternativo para certificados X.509).
- Personas que saben de esto: "(por asignar)".

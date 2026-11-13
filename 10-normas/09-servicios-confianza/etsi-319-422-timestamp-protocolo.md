---
tema: ETSI EN 319 422 — Perfil del PROTOCOLO de sellado de tiempo y del token (TSA)
estado: revisado
fuente: norma
version_norma: ETSI EN 319 422 v1.1.1 (2016-03)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, etsi, 319422, timestamp, tsa, tsu, rfc3161, rfc5816, protocolo, eidas, servicios-confianza]
capa: curado
id: etsi-319-422-timestamp-protocolo
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 422 v1.1.1 (2016-03)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-421-timestamp-tsp }
  - { tipo: referencia, destino: etsi-119-511-conservacion }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-319-401 }
---

# ETSI EN 319 422 — Perfil del protocolo de sellado de tiempo y del token

## En una frase
Es el **perfil técnico** del sellado de tiempo: restringe el protocolo y el formato de token
de IETF RFC 3161 (con la actualización ESSCertIDv2 de RFC 5816) para fijar qué debe soportar
un cliente y un servidor de sellado, el perfil del certificado de la TSU y cómo marcar un
sello como **cualificado** bajo eIDAS. Es la cara "formato/protocolo"; la política/operación
de la TSA la fija [[etsi-319-421-timestamp-tsp]].

## Contexto / dónde encaja
Es un **servicio de confianza de eIDAS 2 adyacente al wallet**. Es la norma hermana de
[[etsi-319-421-timestamp-tsp]]: 421 dice *cómo opera* la TSA y 422 *qué bytes* intercambian
cliente y servidor y lleva el token. Los sellos que perfila se consumen como ladrillos en
conservación [[etsi-119-511-conservacion]] y en la validación de firmas de larga duración
[[creacion-validacion-en-319-102-1]]. La validación del propio sello queda fuera (es EN 319
102-1).

## Alcance (cláusula 1)
> "The present document defines a profile for the time-stamping protocol and the time-stamp
> token defined in IETF RFC 3161 [1] including optional ESSCertIDv2 update in IETF RFC
> 5816 [4]."

Define qué soporta un cliente de sellado y qué soporta un servidor. La **validación** del
sello está fuera de alcance (remite a EN 319 102-1). El anexo C define el media type y la
extensión del token.

## Estructura
Requisitos redactados como "shall/should support" por rol. Bloques: cláusula 4 (cliente:
request y response), 5 (servidor: request y response), 6 (perfil del certificado de la TSU),
7 (transporte), 8 (OID de algoritmos), 9 (sellos **cualificados** eIDAS), anexo A (campo
policy), anexo B (ASN.1), anexo C (media type `application/vnd.etsi.timestamp-token`, ext.
`.tst`).

## Requisitos normativos clave
- **Base RFC 3161** (4/5): cliente y servidor "shall support the time-stamping request /
  response as defined in IETF RFC 3161 [1]" con las restricciones de la norma. El servidor
  "shall support" los campos `reqPolicy`, `nonce` y `certReq` (5.1.2).
- **Respuesta del servidor** (5.2.2): "the policy field shall be present as an identifier for
  the time-stamp policy and shall conform to annex A"; "the accuracy field shall be present
  and a minimum accuracy of one second shall be supported"; "the ordering field shall not be
  present or shall be set to false"; "no extension shall be marked as critical". Debe incluir
  el identificador del certificado de la TSU como `ESSCertID`/`ESSCertIDv2` (RFC 5816) dentro
  de `SigningCertificate(V2)`.
- **Coherencia del nonce** (4.2.2): "If the nonce field is present in the request, the nonce
  field shall be present in the response with the same value."
- **Certificado de la TSU** (6): "The TSU certificate shall meet the requirements defined in
  ETSI EN 319 412-2 ... or ... EN 319 412-3"; el `extended key usage` "shall be as defined in
  IETF RFC 3161 [1], clause 2.3" (es decir, `id-kp-timeStamping`, crítico).
- **Transporte** (7): cliente y servidor "shall support the time-stamping protocol via HTTP
  ... or HTTPS"; "HTTPS ... should be used instead of HTTP."
- **Campo policy (anexo A)**: cuando el token lo emite una TSA conforme a EN 319 421, el
  `policy` del `TSTInfo` "shall include the identifier specified in clause 5.2 of ETSI EN 319
  421 [7]" (la BTSP) o el identificador propio de la TSA.
- **Sello cualificado eIDAS** (9.1): si se reclama como qualified electronic time-stamp (Reg.
  (UE) 910/2014), "should contain one instance of the qcStatements extension" y, si está, "it
  shall contain one instance of the statement esi4-qtstStatement-1 as defined in annex B"; esa
  extensión "shall not be marked as critical".

## Qué acto EUDI/eIDAS la referencia
- **CIR (UE) 2025/1929** — acto de ejecución sobre **servicios cualificados de sellado
  electrónico de tiempo** bajo eIDAS 2. EN 319 422 aporta el **perfil del protocolo y del
  token** (y la marca `esi4-qtstStatement-1` para el sello cualificado); la política/operación
  de la TSA la cubre EN 319 421 (ficha hermana). Servicio **adyacente** al wallet.

## Qué dice la norma vs qué hacemos nosotros
- Norma de **formato/protocolo** (RFC 3161/5816 restringido). En EUDI no operamos una TSA;
  cuando consumimos un sello de tiempo de un TSP externo, este perfil es el que nos dice qué
  esperar en el token (`genTime`, `accuracy`, `policy`, `ESSCertIDv2`, `qcStatements`).
- Relevancia: útil al inspeccionar/validar tokens `.tst` de terceros en flujos de evidencia.

## Gotchas / cadáveres
- Versión en la fuente: **v1.1.1 (2016-03)** — es la única edición publicada de esta EN
  (pre-eIDAS 2); el acto 2025/1929 la reutiliza como referencia. No confundir el número de
  versión con las históricas de TS 101 861 que la precedieron.
- `ordering` debe estar ausente o `false` y **ninguna extensión** puede ir marcada como
  crítica (5.2.2): un token con una extensión crítica no es conforme.
- El OID de la marca de cualificado es `esi4-qtstStatement-1`
  (`id-etsi-tsts-EuQCompliance`, anexo B); su presencia es la declaración de que el sello es
  cualificado conforme al Reglamento.

## Preguntas abiertas / sin confirmar
- Si 2025/1929 remite literalmente a EN 319 422 v1.1.1 o a una revisión posterior; a fecha de
  la fuente no hay v1.2.x publicada de esta EN.

## Referencias
- Fuente oficial: ETSI EN 319 422 v1.1.1 (2016-03), "ESI; Time-stamping protocol and
  time-stamp token profiles".
  https://www.etsi.org/deliver/etsi_en/319400_319499/319422/
- Acto EUDI/eIDAS: CIR (UE) 2025/1929 (perfil/protocolo del sellado cualificado de tiempo).
- Fichas relacionadas: [[etsi-319-421-timestamp-tsp]], [[etsi-319-401]],
  [[etsi-119-511-conservacion]], [[creacion-validacion-en-319-102-1]].
- Personas que saben de esto: "(por asignar)".

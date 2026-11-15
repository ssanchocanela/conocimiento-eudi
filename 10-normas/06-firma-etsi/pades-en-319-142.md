---
tema: PAdES — ETSI EN 319 142 (firmas PDF avanzadas)
estado: revisado
fuente: norma
version_norma: EN 319 142-1 V1.2.1 (2024-01) · EN 319 142-2 V1.2.1 (2025-07) · TS 119 142-3 (PAdES-DTS) V1.1.1
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, pades, pdf, qes, eudi]
capa: curado
id: pades-en-319-142
node_type: Estandar
in_force: true
provenance: { instrumento: "EN 319 142-1 V1.2.1 (2024-01) · EN 319 142-2 V1.2.1 (2025-07) · TS 119 142-3 (PAdES-DTS) V1.1.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: firma-remota-qes }
  - { tipo: mandatado-por, destino: reg-2024-2979 }
---

> Ficha enriquecida a partir del **texto real** de ETSI EN 319 142-1 V1.2.1 (2024-01). Las citas entre
> comillas remiten a la cláusula indicada de esa versión.

# PAdES — ETSI EN 319 142 (PAdES, firmas PDF avanzadas)

## En una frase
PAdES es el perfil ETSI de firma electrónica avanzada **embebida dentro de un PDF** (ISO 32000): la firma queda incrustada en el documento, visible/verificable con un lector de PDF, con los atributos AdES para validez a largo plazo.

## Contexto / dónde encaja
Miembro "PDF" de la familia AdES, junto a [[cades-en-319-122]] (CMS, que es la base criptográfica que PAdES embebe), [[xades-en-319-132]] (XML) y [[jades-119-182-1]] (JSON). Es el formato de firma **más visible para el usuario final** y el candidato natural cuando la EUDI Wallet firme **documentos PDF** con QES. Procedimientos en [[creacion-validacion-en-319-102-1]]; firma remota en [[firma-remota-qes]].

## Estructura de la norma (multiparte)
- **EN 319 142-1** — *Building blocks and PAdES baseline signatures*. V1.2.1 (2024-01).
- **EN 319 142-2** — *Additional PAdES signature profiles*. V1.2.1 (2025-07).
- **TS 119 142-3** — *PAdES document time-stamp signatures (PAdES-DTS)*. (TS, no EN).

Niveles baseline: **B-B, B-T, B-LT, B-LTA**.

## Qué define (alcance — cláusula 1)
- Especifica firmas PAdES construidas sobre las firmas PDF de ISO 32000-1, con una codificación de firma alternativa "equivalent to the signature format CAdES as specified in ETSI EN 319 122-1" (cl. 1).
- Define **cuatro niveles baseline** con requisitos incrementales para mantener la validez a largo plazo, "in a way that a certain level always addresses all the requirements addressed at levels that are below it" (cl. 1).
- **Fuera de alcance**: "Procedures for creation, augmentation, and validation of PAdES digital signatures are out of scope and specified in ETSI EN 319 102-1" (cl. 1) → ver [[creacion-validacion-en-319-102-1]].

## Cómo funciona (lo real, según el texto)
- La firma es un `SignedData` DER de CMS/CAdES embebido en el diccionario de firma del PDF. Requisito a) de la cl. 4.1: "A DER-encoded SignedData object as specified in ETSI EN 319 122-1 shall be included as the PDF signature in the entry with the key `Contents` of the Signature Dictionary… There shall only be a **single signer**… in any PDF Signature."
- **SubFilter obligatorio**: la tabla 1 + requisito l) de la cl. 6.3 exigen `ETSI.CAdES.detached` ("The Signature Dictionary shall contain a value of `ETSI.CAdES.detached` for the key `SubFilter`").
- **ByteRange**: requisito k) cl. 6.3 — "The `ByteRange` shall cover the entire file, including the Signature Dictionary but excluding the PDF Signature itself (the entry with key `Contents`)."
- **Tiempo declarado de firma**: se usa la entrada `M` del diccionario, NO el atributo CMS `signing-time`, que la tabla 1 marca "shall not be present" (requisito g): tiempo UTC declarado en el formato de ISO 32000-1 cl. 7.9.4).
- **Material de validación LT (B-LT)**: extensión **DSS (Document Security Store)** en el catálogo, con arrays `Certs`/`OCSPs`/`CRLs` de referencias indirectas a streams DER (cl. 5.4.2.2), y opcionalmente diccionarios **VRI** que atan ese material a una firma concreta (clave = "base-16-encoded (uppercase) SHA1 digest of the signature", cl. 5.4.2.2). Ojo: el texto dice "The VRI dictionary should not be used" (req. v, cl. 6.3).
- **Sello de documento (B-LTA)**: `DocTimeStamp` con `SubFilter` = `ETSI.RFC3161` (cl. 5.4.3); su `ByteRange` "shall cover the entire document, including the Document Time-stamp dictionary but excluding the TimeStampToken itself".

## Niveles baseline (cl. 6.1)
- **B-B**: atributos firmados y algunos no firmados al generar la firma.
- **B-T**: incorpora un token de confianza (sello de tiempo) que prueba que la firma existía en una fecha/hora.
- **B-LT**: incorpora en el documento todo el material de validación (DSS) → disponibilidad a largo plazo.
- **B-LTA**: incorpora sellos de documento que permiten validar "long time after its generation" → disponibilidad **e integridad** a largo plazo. Requisito x) cl. 6.3: antes de poner un `document-time-stamp` hay que incluir en el DSS todo el material de validación (cert del firmante, de cualquier attribute certificate, y del cert de la TSA de sellos previos).

## Qué dice la norma vs qué hacemos nosotros
- **EUDI**: PAdES EN 319 142-1 V1.2.1 es el formato de firma **obligatorio** en el Annex IV del Implementing Regulation (EU) 2024/2979 (firma/sellado de documentos). Para valor probatorio duradero se exige típicamente **B-LTA**.
- Caso de uso probable: QES de usuario sobre PDFs desde la wallet (firma remota con QTSP → [[firma-remota-qes]]). (Mapeo concreto de nuestro flujo: por completar.)

## Gotchas / cadáveres
- **Part 1 vigente: V1.2.1 (2024-01); Part 2: V1.2.1 (2025-07)**. No citar las viejas V1.1.1 (2016).
- PAdES "embebe" CAdES: el núcleo criptográfico es CMS. El `SignedData` es **detached** ("No data shall be encapsulated in the PKCS#7 SignedData field", ISO 32000-1 cl. 12.8.3.3.1 citada en la NOTE de cl. 4.1). Errores de `/ByteRange` (firmar mal el rango de bytes) son el fallo clásico.
- **Un único firmante por firma PDF** (cl. 4.1 a): varias firmas se hacen con *incremental updates*, no con varios `SignerInfo`.
- **No usar `signing-time` de CMS**: el tiempo declarado va en la clave `M` (tabla 1); meter `signing-time` rompe conformidad baseline.
- **`DocMDP`** (cl. 5.4.2.3): las restricciones DocMDP "shall not apply" a los incrementales que añaden DSS/VRI/Certs/CRLs/OCSPs; y al evaluar DocMDP "the presence of a Document Time-stamp dictionary item shall be ignored" (cl. 5.4.3). Un `P=1` solo permite Document Time-stamps.
- **Encriptación + firma**: "encryption shall be applied to its content before any signature is incorporated"; la clave `Contents` del diccionario de firma queda exenta de cifrado (cl. 5.5).
- **MD5 prohibido** como digest (cl. 6.2.1); algoritmos según ETSI TS 119 312.
- Adobe publica su propia copia de referencia de EN 319 142-1 (útil para implementadores), pero la fuente normativa es ETSI.

## Preguntas abiertas / sin confirmar
- Mapear qué nivel (B-T/B-LT/B-LTA) exige nuestro perfil concreto de firma de documentos en la wallet. "(por verificar)".

## Referencias
- Fuente oficial: ETSI EN 319 142-1 V1.2.1 (2024-01), EN 319 142-2 V1.2.1 (2025-07), TS 119 142-3 — portal ETSI (búsqueda "319 142").
- Base técnica: ISO 32000 (PDF) + CMS/CAdES.
- Relacionadas: [[cades-en-319-122]], [[firma-remota-qes]], [[creacion-validacion-en-319-102-1]]

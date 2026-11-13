---
tema: ETSI TS 119 102-2 — Signature Validation Report (informe de validación de firma)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 102-2 V1.4.1 (2023-06)  # Part 2: "Signature Validation Report"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, validacion, validation-report, xml, svr, eudi]
capa: curado
id: etsi-119-102-2-validation-report
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 102-2 V1.4.1 (2023-06)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: etsi-119-312-crypto-suites }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: etsi-119-152-1-cb-ades }
---

# ETSI TS 119 102-2 — Signature Validation Report

## En una frase
Define la **estructura y un formato XML** para reportar el resultado de validar una firma AdES: no dice *cómo* validar (eso es EN 319 102-1), sino *cómo escribir el informe* del resultado, con un estado principal normalizado (TOTAL-PASSED / TOTAL-FAILED / INDETERMINATE) y toda la evidencia (certificados, POE, restricciones evaluadas).

> Verbatim (cláusula 1 Scope): "The present document specifies a general structure and an XML format for reporting the validation of AdES digital signatures (specified in ETSI EN 319 122-1 [i.1], ETSI EN 319 132-1 [4], ETSI EN 319 142-1 [i.3] respectively). The present document is aligned with the requirements specified in ETSI EN 319 102-1 [1]."

## Contexto / dónde encaja
Es la **Part 2** del par 119 102: la Part 1 ([[creacion-validacion-en-319-102-1]], EN 319 102-1) especifica el *proceso* de creación y validación de firmas AdES; esta Part 2 estandariza el *informe* que produce ese proceso. La Signature Validation Application (SVA) sigue el modelo de validación de EN 319 102-1.

> Verbatim (4): "[the] Validation Application (SVA) is assumed to follow the signature validation model specified in ETSI EN 319 102-1 [1]."

Cubre las firmas de la familia AdES clásica (CAdES [[cades-en-319-122]], XAdES [[xades-en-319-132]], PAdES [[pades-en-319-142]]). Para los algoritmos evaluados durante la validación remite a [[etsi-119-312-crypto-suites]] (referencia normativa [7]) y para el material de confianza a [[etsi-119-612-trusted-lists]] (referencia [6]).

## Cómo funciona (lo real, no la teoría)
- **Raíz del informe**: uno o más elementos *Signature Validation Report*, cada uno con el estado global de validación de **una** firma más información adicional.
  > Verbatim (4): "The signature validation report shall consist of: One or more Signature Validation Report-elements, each element containing the overall signature validation status for one signature as well as additional information on the signature validation performed."
- **Estado principal (Main Status Indication)** — obligatorio, expresado con URIs normalizadas:
  > Verbatim (4.3.4.2): "the following URIs shall be used to represent the main status indication: TOTAL-PASSED `urn:etsi:019102:mainindication:total-passed`; TOTAL-FAILED `urn:etsi:019102:mainindication:total-failed`; INDETERMINATE `urn:etsi:019102:mainindication:indeterminate`."
  - A nivel de una restricción individual o de un objeto de validación, el vocabulario es **PASSED / FAILED / INDETERMINATE** (`urn:etsi:019102:mainindication:passed`, etc.).
  - Se complementa con *Status Sub-Indication* (sub-códigos de EN 319 102-1, p.ej. por qué quedó INDETERMINATE).
- **Objetos de validación (Signature Validation Objects)** — clause 4.4: contenedor de todo lo usado/producido en la validación (certificados, CRLs/OCSP, timestamps...). Cada objeto puede llevar su propio sub-informe de validación.
- **POE (Proof Of Existence)** — clauses 4.4.6/4.4.7: registra desde cuándo existe cada objeto (fundamental para validar firmas con material caducado/revocado a posteriori; es el mecanismo que sostiene la validación de niveles LT/LTA).
- **Momento de validación**: *Signature Validation Time Info* (4.3.6) fija el instante de referencia de la validación.
- **Firma del propio informe**: *Validation Report Signature* (4.6) — el informe puede ir firmado para dar fe de su origen.
- **Esquema XML**: Annex B (normativo) aporta el XML Schema (XSD) del informe.

## Qué dice la norma vs qué hacemos nosotros
- Es el formato natural para exponer resultados de validación de firmas AdES de forma interoperable (p.ej. que un verificador/portal devuelva un SVR en vez de un "OK/KO" opaco).
- **Hueco a vigilar**: la norma está escrita para AdES "clásica" (CAdES/XAdES/PAdES). Para firmas **COSE/mdoc** (PID) y **SD-JWT VC** no hay todavía un binding directo; la validación del MSO mdoc o de una CB-AdES ([[etsi-119-152-1-cb-ades]]) tendría que mapearse a este modelo de informe. Verificar si el ecosistema EUDI adopta SVR para presentación/verificación.

## Gotchas / cadáveres
- **No es un algoritmo de validación**: no implementa la lógica; sólo normaliza el *reporte*. La lógica (el "building blocks" y los status sub-indications) vive en EN 319 102-1.
- El estado tiene **dos vocabularios** según el nivel: TOTAL-PASSED/TOTAL-FAILED/INDETERMINATE para la firma completa, pero PASSED/FAILED/INDETERMINATE para restricciones individuales y objetos. Confundirlos rompe la interoperabilidad del informe.
- Versión: **V1.4.1 (2023-06)**; se apoya en EN 319 102-1 V1.3.1. El formato es **XML** (XSD en Annex B); no hay representación JSON/CBOR nativa en esta versión.

## Preguntas abiertas / sin confirmar
- ¿Existe (o se planea) binding de 119 102-2 para firmas COSE/mdoc y SD-JWT VC, o para CB-AdES? "(sin confirmar)".
- ¿Usa nuestra plataforma EUDI algún SVR estructurado al validar presentaciones, o devuelve resultados propietarios? (verificar en el verifier).

## Referencias
- Fuente oficial: ETSI TS 119 102-2 V1.4.1 (2023-06) — Part 2: "Signature Validation Report".
- Depende de: ETSI EN 319 102-1 (V1.3.1) — proceso de creación/validación AdES.
- Referencias normativas citadas: ETSI TS 119 312 (crypto suites) [7], ETSI TS 119 612 (Trusted Lists) [6].
- Relacionadas: [[creacion-validacion-en-319-102-1]], [[cades-en-319-122]], [[xades-en-319-132]], [[pades-en-319-142]], [[etsi-119-152-1-cb-ades]], [[etsi-119-312-crypto-suites]], [[etsi-119-612-trusted-lists]]

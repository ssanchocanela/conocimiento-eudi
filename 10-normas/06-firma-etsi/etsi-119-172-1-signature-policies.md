---
tema: "ETSI TS 119 172-1 — Políticas de firma: bloques de construcción y tabla de contenidos"
estado: revisado
fuente: norma
version_norma: ETSI TS 119 172-1 V1.1.1 (2015-07)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, politica-firma, signature-policy, bsp, building-blocks, etsi, 119172-1]
capa: curado
id: etsi-119-172-1-signature-policies
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 172-1 V1.1.1 (2015-07)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-172-4-validation-policy }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-119-101-sig-app-policy }
  - { tipo: referencia, destino: pades-en-319-142 }
---

# ETSI TS 119 172-1 — Políticas de firma: bloques de construcción y ToC

## En una frase
Define los **bloques de construcción de una política de firma** y una **tabla de contenidos
normativa** (Annex A) para redactar documentos de política de firma legibles por humanos,
organizando las reglas en torno a **Business Scoping Parameters (BSP)**.

> Alcance (cl.1): *"The present document defines the building blocks of signature policy and
> specifies a table of contents for human readable signature policy documents."*

## Contexto / dónde encaja
Parte 1 de la serie multi-parte **119 172** sobre políticas de firma:
- **Parte 1 (esta)**: bloques y ToC para documentos legibles.
- Parte 2: formato XML; Parte 3: formato ASN.1.
- **Parte 4**: política de validación para firmas/sellos cualificados europeos usando trusted lists →
  ver [[etsi-119-172-4-validation-policy]].

Se relaciona con:
- [[creacion-validacion-en-319-102-1]] (EN 319 102-1), que ejecuta las restricciones de validación
  derivadas de una política.
- [[etsi-119-101-sig-app-policy]] (TS 119 101), cuyo **SAPS** puede integrarse como parte de una
  política de firma (Annex D de esta norma).
- El análisis de requisitos previo se hace según ETSI TR 119 100.

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Signature Policies; Part 1: Building blocks and table of contents for
  human readable signature policy documents". Versión analizada **V1.1.1 (2015-07)**.
- **Qué es una política de firma (cl.4)**: *"A signature policy shall cover at least one of the three
  following aspects ... 1) a signature creation policy; 2) a signature augmentation policy; or 3) a
  signature validation policy."* Se deriva del análisis de requisitos de un proceso de negocio.
- **Documento legible**: debe seguir la ToC del Annex A (quitando el prefijo "A."); cada cláusula
  debe aparecer y, si no aplica, escribir *"not applicable"*. Puede usar etiquetas **[CREATION]**,
  **[AUGMENTATION]**, **[VALIDATION]** para separar provisiones.
- **Formato del documento (cl.4)**: *"The signature policy document shall at least be provided in the
  form of a PDF/A-2 document ... It shall be digitally signed according to PAdES baseline signatures
  ETSI TS 103 172 or ETSI EN 319 142-1."* (ver [[pades-en-319-142]]).
- **Business Scoping Parameters (BSP) — Annex A.3**: el corazón de la norma. Reglas organizadas en
  cuatro grupos de parámetros, etiquetados (a)..(q):
  - Relacionados con la **aplicación/proceso**: (a) workflow de firmas, (b) datos a firmar, (c)
    relación datos-firma, (d) comunidad objetivo, (e) responsabilidad de validación/aumento.
  - Influidos por lo **legal/regulatorio**: (f) tipo legal de firma, (g) compromiso del firmante,
    (h) aseguramiento de evidencias temporales, (i) formalidades, (j) longevidad, (k) archivado.
  - Relacionados con los **actores**: (l) identidad/roles del firmante, (m) nivel de aseguramiento de
    la autenticación, (n) dispositivos de creación de firma.
  - **Otros**: (o) otra información asociada, (p) suites criptográficas, (q) entorno tecnológico.
- **Annex A.4**: contrapartidas técnicas de los BSP e **input/output constraints** para los
  procedimientos de creación, aumento y validación (estas tablas, p.ej. A.2 filas (m), son las que
  luego referencia la Parte 4).
- **Annex B** (commitment types), **Annex C** (restricciones en contexto de legislación UE),
  **Annex D** (SAPS, enlaza con [[etsi-119-101-sig-app-policy]]).

## Qué dice la norma vs qué hacemos nosotros
- Es un **marco de redacción** de políticas de firma, no un formato máquina ni un procedimiento de
  validación. Su valor para EUDI es indirecto: fija el vocabulario (BSP, constraints) que
  [[etsi-119-172-4-validation-policy]] reutiliza para definir las reglas de aplicabilidad de las QES.
- No redactamos documentos de política de firma 119 172-1 propios; nos interesa sobre todo como
  **diccionario de las input/output constraints** (tabla A.2) usado por la Parte 4.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Norma de 2015, estable pero vieja**: anterior a eIDAS 2 / ARF; el vocabulario BSP sigue vigente y
  lo reutilizan normas nuevas (172-4).
- **"Signature policy" ≠ "signature validation policy"**: una política de firma puede cubrir solo
  creación o solo aumento; la de validación es uno de los tres aspectos posibles (cl.4). La Parte 4
  renombra "signature validation policy" como "signature applicability rules" (ver esa ficha).
- **Las tablas de constraints (A.4.2) son el enlace técnico real**: la Parte 4 referencia filas
  concretas (p.ej. (m)1.2–(m)1.10, (m)2.2) de la tabla A.2 de esta norma. Sin la Parte 1 no se
  entienden esas referencias.
- **PDF/A-2 firmado en PAdES** como requisito del propio documento de política: fácil de pasar por
  alto.

## Preguntas abiertas / sin confirmar
- Si en EUDI usamos alguna política de firma formal 119 172-1 o solo las applicability rules de la
  Parte 4.
- Qué BSP son relevantes para nuestros casos de QES (identidad del firmante, suites, longevidad).

## Referencias
- Fuente oficial: ETSI TS 119 172-1 V1.1.1 (2015-07) — "ESI; Signature Policies; Part 1: Building
  blocks and table of contents for human readable signature policy documents":
  https://www.etsi.org/deliver/etsi_ts/119100_119199/11917201/
- Normas ligadas: [[etsi-119-172-4-validation-policy]] (Parte 4),
  [[creacion-validacion-en-319-102-1]] (EN 319 102-1), [[etsi-119-101-sig-app-policy]] (SAPS),
  [[pades-en-319-142]]. Análisis previo: ETSI TR 119 100.
- Texto fuente: `scratchpad/norm-txt/ts_11917201v010101p.txt`.
- Personas que saben de esto: "(por asignar)".

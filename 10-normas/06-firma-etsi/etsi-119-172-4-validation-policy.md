---
tema: ETSI TS 119 172-4 — Reglas de aplicabilidad (política de validación) de QES/QeSeal UE con trusted lists
estado: revisado
fuente: norma
version_norma: ETSI TS 119 172-4 V1.2.1 (2026-02)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, validacion, signature-policy, applicability-rules, qes, qeseal, trusted-lists, oid, etsi, 119172-4]
capa: curado
id: etsi-119-172-4-validation-policy
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 172-4 V1.2.1 (2026-02)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-172-1-signature-policies }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: firma-remota-qes }
---

# ETSI TS 119 172-4 — Reglas de aplicabilidad (política de validación) de QES/QeSeal con trusted lists

## En una frase
Especifica las **reglas técnicas para decidir si una firma/sello digital es una firma/sello
electrónico cualificado europeo**, apoyándose en las trusted lists de los Estados miembro; concreta
las constraints a pasar al procedimiento de validación de EN 319 102-1 y asigna **OIDs** para
identificar esas reglas.

> Alcance (cl.1): *"The present document specifies a set of rules that aims at defining the technical
> requirements for determining, taking into account the EU Member States trusted lists, whether a
> digital signature is fit for meeting the requirements of EU qualified electronic signatures/seals ...
> i.e. either Directive 1999/93/EC or Regulation (EU) No 910/2014."*

## Contexto / dónde encaja
Parte 4 de la serie **119 172** (ver [[etsi-119-172-1-signature-policies]] para los building blocks y
BSP). Es la concreción técnica de una *signature validation policy* para el caso UE-cualificado.

- Remite al **procedimiento de validación de [[creacion-validacion-en-319-102-1]]** (EN 319 102-1,
  cl.5) como motor; esta norma solo fija las *constraints* de entrada.
- Consume las **trusted lists** de los Estados miembro (ver [[etsi-119-612-trusted-lists]] y
  [[modelo-confianza-eudi]]) para el status cualificado del certificado/servicio.
- Reutiliza las tablas de constraints de [[etsi-119-172-1-signature-policies]] (Annex A.4.2, tabla
  A.2 filas (m)).

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Signature Policies; Part 4: Signature applicability rules (validation
  policy) for European qualified electronic signatures/seals using trusted lists". Versión analizada
  **V1.2.1 (2026-02)**.
- **Terminología (Introduction, NOTE 2)**: lo que aquí se llama *"signature applicability rules"* es
  el *"signature validation policy"* de la Parte 1; las applicability rules pueden incluir **más**
  reglas que las constraints técnicas de validación.
- **Dos conjuntos de reglas con OID (cl.4.1)**:
  - `id-etsi-sarc-realTimeReq`: *"suitable for contexts where real time validation response is
    required and basic signatures are acceptable."*
  - `id-etsi-sarc-realTimeNotReq`: para contextos donde se acepta un retardo de hasta 24h o la clase
    mínima aceptable es una firma con tiempo (*signature with time*).
  - NOTE 2 avisa: son una **solución temporal** para validar firmas básicas en tiempo real; se espera
    que mejoras en EN 319 102-1 lleven a redefinirlas.
- **Constraints de validación (cl.4.2)**:
  - `REQ-4.2-01`: *"The driving application or the signature validation application shall follow the
    validation process, as specified in ETSI EN 319 102-1 ... clause 5.1.2"*.
  - Fija valores concretos: p.ej. `RevocationCheckingConstraints` = `"eitherCheck"`, usa el
    **NotBeforeDate** del certificado de firma como indicación temporal de existencia, y pone un
    máximo de **24h** (o 0) para la antigüedad de la info de revocación según el conjunto de reglas.
    *"d) No constraints shall be applied to end-entity certificates representing a trust anchor."*
  - La identidad del servicio (*Service digital identity*) se toma de los resultados de procesar las
    trusted lists (SI-Results).
- **Proceso de comprobación de aplicabilidad (cl.4.4)** y **report** (cl.4.5): `REQ-4.5-02` permite
  usar los OIDs del Annex A para identificar el tipo de firma y/o la conformidad.
- **Annex A (normativo): OIDs** bajo la rama `itu-t(0) identified-organization(4) etsi(0)` — familia
  `id-etsi-sars` / `id-etsi-sarc-*`.

## Qué dice la norma vs qué hacemos nosotros
- Es la norma que operacionaliza la pregunta *"¿esta firma es QES/QeSeal válida según eIDAS?"* en
  términos de constraints concretas + trusted lists. En EUDI es relevante para validar QES generadas
  por wallets o por nuestros flujos de firma remota (ver [[firma-remota-qes]]).
- Nosotros no implementamos el motor: delegamos en EN 319 102-1 (librería de validación); esta norma
  nos dice **qué constraints y qué OID** declarar.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **V1.2.1 es muy reciente (2026-02)** y explícitamente *temporal* para firmas básicas en tiempo
  real: las reglas `realTimeReq`/`realTimeNotReq` pueden cambiar cuando se actualice EN 319 102-1. No
  cablees los OIDs como definitivos.
- **El NotBeforeDate como time-of-existence** (cl.4.2, NOTE 1): se usa como aproximación a la fecha de
  emisión del certificado como (cualificado) válido, aunque técnicamente puede diferir. Fuente típica
  de discrepancias en reports de validación.
- **Las constraints se expresan por referencia a filas de la tabla A.2 de la Parte 1**: sin
  [[etsi-119-172-1-signature-policies]] delante, cláusulas como "(m)2.2 shall be set to..." son
  ilegibles.
- **Trust anchors exentos** de constraints (cl.4.2 d): fácil de incumplir si se aplican las reglas
  generales a un trust anchor end-entity.
- **24h no es un detalle**: bajo `realTimeNotReq` el RP puede no recibir el report hasta 24h después;
  afecta a la UX y a la arquitectura del servicio de validación.

## Preguntas abiertas / sin confirmar
- Qué conjunto de applicability rules aplicamos (realTimeReq vs realTimeNotReq) y en qué flujos.
- Si nuestra librería de validación soporta declarar/consumir los OIDs `id-etsi-sarc-*`.
- Encaje con la validación de credenciales EUDI (PID/EAA), que no son QES en sentido eIDAS clásico.

## Referencias
- Fuente oficial: ETSI TS 119 172-4 V1.2.1 (2026-02) — "ESI; Signature Policies; Part 4: Signature
  applicability rules (validation policy) for European qualified electronic signatures/seals using
  trusted lists": https://www.etsi.org/deliver/etsi_ts/119100_119199/11917204/
- Normas ligadas: [[etsi-119-172-1-signature-policies]] (Parte 1, constraints/BSP),
  [[creacion-validacion-en-319-102-1]] (EN 319 102-1, motor de validación),
  [[etsi-119-612-trusted-lists]], [[modelo-confianza-eudi]].
- Base legal: Reglamento (UE) No 910/2014 (eIDAS), Directiva 1999/93/CE.
- Texto fuente: `scratchpad/norm-txt/ts_11917204v010201p.txt`.
- Personas que saben de esto: "(por asignar)".

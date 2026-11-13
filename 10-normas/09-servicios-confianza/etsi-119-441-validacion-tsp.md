---
tema: ETSI TS 119 441 — Requisitos de política para TSP que prestan servicios de VALIDACIÓN de firma
estado: revisado
fuente: norma
version_norma: ETSI TS 119 441 v1.2.1 (2023-10)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, tsp, etsi, 119441, validacion, firma, svs, svsp, eidas, servicios-confianza]
capa: curado
id: etsi-119-441-validacion-tsp
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 441 v1.2.1 (2023-10)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-401 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-119-172-4-validation-policy }
  - { tipo: referencia, destino: etsi-119-511-conservacion }
---

# ETSI TS 119 441 — Requisitos de política para TSP que prestan servicios de validación de firma

## En una frase
Fija los **requisitos de política y seguridad** que debe cumplir un TSP que ofrece un
**servicio de validación de firma** (Signature Validation Service, SVS) a terceros: qué
documentación de servicio publica, cómo opera y qué garantías técnicas da el proceso de
validación y el informe que emite.

## Contexto / dónde encaja
Es un **servicio de confianza de eIDAS 2 adyacente al wallet**, no parte del wallet. Se
apoya en [[etsi-319-401]] (requisitos base de todo TSP) y hereda de ella las cláusulas 5, 6
y 7. El proceso de validación en sí lo define [[creacion-validacion-en-319-102-1]] (EN 319
102-1), y cuando se validan firmas/sellos **cualificados** remite a
[[etsi-119-172-4-validation-policy]] (TS 119 172-4). No cubre creación ni aumento ni
conservación de firma (esos son otras TS). Ver también la ficha hermana
[[etsi-119-511-conservacion]].

## Alcance (cláusula 1)
> "The present document, based on the general policy requirements specified in ETSI EN
> 319 401 [2], specifies policy and security requirements for signature validation services
> operated by a TSP."

Está orientado a validar firmas digitales conforme a EN 319 102-1 y a dar soporte a
firmas/sellos electrónicos avanzados y cualificados del Reglamento (UE) 910/2014. El anexo
B complementa el caso del **Qualified Validation Service** (QES/QESeal). La interfaz de
usuario queda fuera del servicio TSP (solo recomendaciones en anexo D), y no impone
requisitos a los servicios externos de confianza que el SVS consulta para obtener
información de validación.

## Estructura
Requisitos con prefijos por bloque: `OVR-*` (general/política, heredado de 319 401),
`VPR-*` (proceso de validación, 8.1), `SVP-*` (protocolo e interfaces, 8.2-8.3),
`SVR-*` (informe de validación, 8.4). Bloques: cláusula 4 (conceptos, actores y
documentación del servicio: SVS Practice Statement y SVS Policy), 6 (políticas y
prácticas), 7 (gestión y operación, incluida terminación 7.12), 8 (requisitos técnicos),
9 (marco para definir políticas de servicio de validación).

## Requisitos normativos clave
- **Conformidad con EN 319 102-1** (8.1): `VPR-8.1-01` "The validation process shall comply
  with ETSI EN 319 102-1 [3]." No obliga a implementar su algoritmo exacto, pero sí a
  producir la misma indicación de estado ante la misma entrada.
- **Salida determinista y de tres estados** (8.1): `VPR-8.1-04` el estado "shall be
  TOTAL-PASSED, TOTAL-FAILED or INDETERMINATE"; `VPR-8.1-12` "For the same input, the
  signature validation service shall also have the same output."
- **Política de validación siempre disponible** (8.1): `VPR-8.1-05` el SVS "shall support at
  least one (or more) signature validation policy(ies)" de modo que siempre haya una como
  entrada a la SVA; `VPR-8.1-09` define la estrategia de selección (usar la del cliente si la
  aporta; si no, la propia; completar la incompleta; resolver conflictos por precedencia).
- **Firmas cualificadas** (8.1): `VPR-8.1-11 [CONDITIONAL]` cuando valida QES/QESeal (art.
  32.1 / art. 40 del Reglamento) "validation process should follow the requirements of ETSI
  TS 119 172-4 [i.11]."
- **Canal seguro** (8.3.1): `SVP-8.3.1-01` el canal cliente-SVSP "shall be secured", con
  autenticación del SVSP y confidencialidad de los datos.
- **Informe de validación** (8.4): `SVR-8.4-03` debe indicar uno de los tres estados;
  `SVR-8.4-08` "shall bear the identity of the SVSP"; `SVR-8.4-10` reporta la identidad del
  firmante; `SVR-8.4-14` debe indicar claramente si el hash lo calculó el cliente y no el
  servicio; `SVR-8.4-16` el informe "should bear a validation report signature" que debe ser
  la firma digital del SVSP.

## Qué acto EUDI/eIDAS la referencia
- **CIR (UE) 2025/1942** — acto de ejecución sobre **servicios de validación cualificada**
  de firmas/sellos electrónicos cualificados bajo eIDAS 2 (Reg. (UE) 910/2014 modificado por
  2024/1183). TS 119 441 (con su anexo B) es la norma técnica de referencia para la política
  y seguridad de esos servicios. Es un servicio **adyacente** al ecosistema del wallet, no un
  componente del propio wallet.

## Qué dice la norma vs qué hacemos nosotros
- Es una norma de **servicio/organización TSP**, no de formato de credencial. En el proyecto
  EUDI no operamos un SVSP; el verifier valida presentaciones (mdoc/SD-JWT VC), que es un
  plano distinto al de la validación de firmas AdES de esta norma.
- Relevancia indirecta: si en el futuro se externaliza la validación de firmas avanzadas de
  documentos (p. ej. QES sobre PDF) a un SVSP cualificado, esta es la norma que le exigimos.

## Gotchas / cadáveres
- El "mismo input → mismo output" (`VPR-8.1-12`) incluye la **política de validación** como
  parte del input: dos peticiones con políticas distintas pueden dar estados distintos sin
  violar la norma.
- Muchos requisitos clave del informe son "should", no "shall" (p. ej. firmar el informe
  `SVR-8.4-16`): un informe sin firma puede ser conforme pero poco útil como evidencia.
- Versión en la fuente: **v1.2.1 (2023-10)**. Es una TS (especificación técnica), no una EN.

## Preguntas abiertas / sin confirmar
- Encaje exacto de 2025/1942 con el anexo B (Qualified Validation Service): confirmar si el
  acto fija requisitos adicionales sobre esta TS o solo la designa como referencia.

## Referencias
- Fuente oficial: ETSI TS 119 441 v1.2.1 (2023-10), "ESI; Policy requirements for TSP
  providing signature validation services".
  https://www.etsi.org/deliver/etsi_ts/119400_119499/119441/
- Acto EUDI/eIDAS: CIR (UE) 2025/1942 (validación cualificada).
- Fichas relacionadas: [[etsi-319-401]], [[creacion-validacion-en-319-102-1]],
  [[etsi-119-172-4-validation-policy]], [[etsi-119-511-conservacion]].
- Personas que saben de esto: "(por asignar)".

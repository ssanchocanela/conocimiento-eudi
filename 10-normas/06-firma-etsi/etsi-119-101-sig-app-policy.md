---
tema: ETSI TS 119 101 — Requisitos de política y seguridad para aplicaciones de firma
estado: revisado
fuente: norma
version_norma: ETSI TS 119 101 V1.1.1 (2016-03)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, sca, sva, saa, politica-firma, seguridad, saps, etsi, 119101]
capa: curado
id: etsi-119-101-sig-app-policy
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 101 V1.1.1 (2016-03)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: asic-en-319-162 }
  - { tipo: referencia, destino: etsi-119-172-1-signature-policies }
  - { tipo: referencia, destino: etsi-119-431-1-firma-remota-tsp }
  - { tipo: referencia, destino: firma-remota-qes }
---

# ETSI TS 119 101 — Requisitos de política y seguridad para aplicaciones de firma

## En una frase
Define los **requisitos generales de seguridad y de política** que deben cumplir las aplicaciones
que **crean, validan y aumentan** firmas electrónicas (SCA/SVA/SAA) y su entorno, con una lista de
criterios contra la que implementadores e integradores (y sus evaluadores) pueden comprobar la
implementación.

> Alcance (cl.1): *"The present document provides general security and policy requirements for
> applications for signature creation, validation and augmentation."*

## Contexto / dónde encaja
Es la norma de **aplicación** (el software y su entorno), complementaria a las normas de *proceso*
y de *formato*:

- El **proceso** de creación/validación/aumento lo define [[creacion-validacion-en-319-102-1]]
  (EN 319 102-1), al que TS 119 101 remite para la validación.
- Los **formatos** de firma (CAdES, PAdES, XAdES, JAdES, ASiC) se perfilan aparte: ver
  [[cades-en-319-122]], [[pades-en-319-142]], [[xades-en-319-132]], [[jades-119-182-1]],
  [[asic-en-319-162]].
- La **política de firma** como documento legible se define en [[etsi-119-172-1-signature-policies]];
  TS 119 101 introduce su contraparte a nivel de aplicación, el **SAPS** (ver abajo).
- Deja **fuera de alcance** los requisitos sobre TSP de firma (van a ETSI TS 119 431, ver
  [[etsi-119-431-1-firma-remota-tsp]]) y los Protection Profiles CEN para SCA/SVA.

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Policy and security requirements for applications for signature creation
  and signature validation". Versión analizada **V1.1.1 (2016-03)**.
- **Modelo (cl.4)**: distingue los módulos **SCA** (creación), **SVA** (validación) y **SAA**
  (aumento), la **driving application (DA)** que los invoca, el **SCDev** (dispositivo de creación de
  firma) y la interfaz SCA-SCDev (SSI). *"Any entity using SCA/SVA/SAA components in its business
  process acts as driving application"* (cl.1).
- **Estructura de requisitos**: control objective + controles con prefijo por área. Ejemplos:
  - `UI`: interfaz de usuario.
  - `GSM`: medidas de seguridad generales — *"GSM 1.4: Cryptographic libraries tested against the
    corresponding standard shall be used"*.
  - `SCP` (Signature Creation Process) / `SVP` (Signature Validation Process): procesos.
- **Elección de algoritmos (cl.8.1.7)**: *"SCP 59: If no signature creation policy is used or the
  policy does not contain any requirements on the cryptographic algorithms, algorithms and key length
  corresponding to ETSI TS 119 312 ... should be used."*
- **Política de validación (cl.8.2.4)**: *"SVP 8: If the signature contains a policy OID which is
  different from the policy used by the validation, then the SVA shall provide this information to the
  DA."* La selección de la política de validación es decisión de la DA, no del firmante.
- **Áreas cubiertas** (cl.1): requisitos de política legal (incl. protección de datos y
  accesibilidad), SGSI/seguridad de la información, procesos de creación/validación/aumento, política
  de desarrollo y codificación, y requisitos generales.
- **SAPS — Signature Application Practice Statement (cl.10)**: *"A signature application practice
  statement (SAPS) may be established."* Puede usarse solo o como parte de una política de firma
  (TS 119 172). Si se establece, su tabla de contenidos **debe** seguir el Annex A. La NOTE lo compara
  con una política de firma como un CPS se compara con una CP.

## Qué dice la norma vs qué hacemos nosotros
- Es una norma **de requisitos sobre software/entorno**, no de wallet ni de EAA; en EUDI aplica sobre
  todo a los componentes que generan/validan **QES/QeSeal** (p.ej. firma remota) más que a la emisión
  de credenciales.
- Donde más nos toca: validación de firmas en nuestros flujos de QES (ver [[firma-remota-qes]]) y la
  elección de algoritmos vía TS 119 312.
- No consumimos el SAPS como artefacto formal hoy; se documenta aquí como marco de referencia.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Versión antigua (2016)**: predata el Reglamento (UE) 2024/1183 y el ARF; no habla de wallet, PID
  ni EAA. Es la capa "clásica" de aplicaciones de firma, útil como base pero no específica de EUDI.
- **SCA/SVA/SAA no son el TSP**: la norma separa deliberadamente la *aplicación* del *proveedor de
  servicio de confianza*. Confundirlos lleva a buscar requisitos en el sitio equivocado.
- **La UI puede vivir en la DA, no en la SCA/SVA/SAA** (cl.1): los requisitos de interfaz aplican
  esté donde esté la UI.
- **"shall/should/may" en estilo ETSI**: "must" no se usa salvo cita directa; no confundir fuerza
  normativa.

## Preguntas abiertas / sin confirmar
- Si algún componente nuestro (firma remota) declara conformidad formal con TS 119 101 o solo con
  EN 319 102-1 / EN 319 142.
- Si mantenemos un SAPS o equivalente para los flujos de QES.

## Referencias
- Fuente oficial: ETSI TS 119 101 V1.1.1 (2016-03) — "ESI; Policy and security requirements for
  applications for signature creation and signature validation":
  https://www.etsi.org/deliver/etsi_ts/119100_119199/119101/
- Normas ligadas: [[creacion-validacion-en-319-102-1]] (EN 319 102-1, proceso),
  [[etsi-119-172-1-signature-policies]] (política de firma), ETSI TS 119 312 (algoritmos),
  ETSI TS 119 431 / CEN EN 419 241 (TSP y SCDev remoto).
- Texto fuente: `scratchpad/norm-txt/ts_119101v010101p.txt`.
- Personas que saben de esto: "(por asignar)".

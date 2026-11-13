---
tema: Creación y validación de firmas AdES — ETSI EN 319 102-1 (+ políticas TS 119 172)
estado: revisado
fuente: norma
version_norma: EN 319 102-1 V1.4.1 (2024-06) "(V1.3.1 2021-11 superada; V1.4.0 2024-03 fue solo el texto de aprobación EN)" · TS 119 172 serie (Parts 1-4)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, validacion, politica-firma, qes, eudi]
capa: curado
id: creacion-validacion-en-319-102-1
node_type: Estandar
in_force: true
provenance: { instrumento: "EN 319 102-1 V1.4.1 (2024-06) '(V1.3.1 2021-11 superada; V1.4.0 2024-03 fue solo el texto de aprobación EN)' · TS 119 172 serie (Parts 1-4)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: firma-remota-qes }
---

> Ficha verificada contra el **texto real** de ETSI EN 319 102-1 **V1.4.1 (2024-06)** (versión vigente). El
> modelo de validación es idéntico al de V1.3.1 (2021-11): las citas entre comillas se han confirmado
> verbatim contra V1.4.1 y siguen remitiendo a las mismas cláusulas (5.1.2 / 5.1.3 / 5.2.x). Ver
> "Cambios vs versión anterior".

## Cambios vs versión anterior (V1.3.1 → V1.4.1)
- **Sin cambios normativos relevantes en el modelo de validación ni en los estados de salida**: las
  definiciones verbatim de `TOTAL-PASSED` / `TOTAL-FAILED` / `INDETERMINATE` (cl. 5.1.3), el orden de
  validación (arranque por el proceso *Long Term Availability and Integrity*) y la salida del SVA
  ("shall output a status indication and validation report", cl. 5.1.2) son idénticas.
- Lo que cambió entre V1.3.1 y V1.4.1 es la **incorporación de change requests correctivos** (versiones
  intermedias V1.3.2/V1.3.3): fix de extracción de POE indirecto, fix del *crypto constraints check* en el
  SAV, fix de `best-signature-time` en los procesos T/LTV y LTAIVM, manejo de certificados firmantes
  *directly trusted*, introducción de **sunset date para el trust anchor** (CR#16) y eliminación de una
  frase engañosa en 5.1.2 (CR#17). La sub-indicación `CUSTOM` para `INDETERMINATE` ya venía de V1.2.2.
- **Nota de versionado**: V1.4.0 (2024-03) fue únicamente el texto del *EN Approval Procedure*; la versión
  **publicada** es **V1.4.1 (2024-06)**. Citar V1.4.1.

# Creación y validación de firmas AdES — ETSI EN 319 102-1

## En una frase
EN 319 102-1 es la norma "horizontal" que define **cómo se crea y, sobre todo, cómo se valida técnicamente** una firma AdES (CAdES/XAdES/PAdES/JAdES), con un modelo de bloques de construcción y estados de validación común a todos los formatos.

## Contexto / dónde encaja
Es el procedimiento transversal que aplican todos los formatos de la familia: [[cades-en-319-122]], [[xades-en-319-132]], [[pades-en-319-142]], [[jades-119-182-1]]. No define sintaxis de firma (eso lo hacen los EN de formato); define el **algoritmo de validación** y la terminología de resultados. Las **políticas de firma** (qué reglas aplicar) se especifican en la serie TS 119 172.

## Qué define (alcance)
- Procedimientos para **crear** firmas AdES.
- Procedimientos para **validar** y determinar si una firma es técnicamente válida.
- **Fuera de alcance explícito**: generación/distribución de claves (Signature Creation Data) y la selección de algoritmos criptográficos.

## Modelo conceptual: SVA + DA (cl. 5.1 / Fig. 11)
- El software de validación se divide en **Signature Validation Application (SVA)** y **Driving Application (DA)**. El SVA recibe la firma AdES y entradas del DA, valida contra una *signature validation policy* (conjunto de *validation constraints*) y "shall output a status indication and validation report" (cl. 5.1.2).
- Definición de SVA (cl. 3): "application that validates a signature against a signature validation policy, and that outputs a status indication (i.e. the signature validation status) and a signature validation report".
- Orden de validación (cl. 5.1.3): salvo que el DA pida un proceso concreto, "validation always starts with the validation process for Signature providing Long Term Availability and Integrity of Validation Material", que a su vez llama a los procesos de clases inferiores; se sigue el *signature lifecycle* evaluando primero la Basic Signature y escalando hasta llegar a una conclusión definitiva o agotar procesos.

## Estados de salida: TOTAL-PASSED / TOTAL-FAILED / INDETERMINATE (cl. 5.1.3)
Cada **building block** devuelve `PASSED | FAILED | INDETERMINATE`; el estado global de la validación de una clase de firma es uno de tres (verbatim, cl. 5.1.3):
- **TOTAL-PASSED**: "when the cryptographic checks of the signature (including checks of hashes of individual data objects that have been signed indirectly) succeeded as well as all checks prescribed by the signature validation policy have been passed."
- **TOTAL-FAILED**: "the cryptographic checks of the signature failed… or it is proven that the signing certificate was invalid at the time of generation of the signature, or because the signature is not conformant to one of the base standards to the extent that the cryptographic verification building block is unable to process it."
- **INDETERMINATE**: "the results of the performed checks do not allow to ascertain the signature to be TOTAL-PASSED or TOTAL-FAILED."
- El estado principal se acompaña de **sub-indicaciones** (tablas 6/7): p.ej. `FORMAT_FAILURE`, `SIGNATURE_POLICY_NOT_AVAILABLE`, `TIMESTAMP_ORDER_FAILURE`, `NO_SIGNING_CERTIFICATE_FOUND`, `NO_CERTIFICATE_CHAIN_FOUND`, `REVOKED_NO_POE`, etc.
- Guía para el DA (cl. 5.1.3): con `TOTAL-PASSED` "DA should consider the signature as a technically valid signature according to the validation constraints"; con `TOTAL-FAILED` "the DA should not consider the signature as technically valid"; con `INDETERMINATE`, si la sub-indicación lo permite, "the DA may retry validation based on additional information or at a later point in time".

## Building blocks básicos (cl. 5.2)
1. **Format Checking** (5.2.2) — que la firma sea conforme al formato base "to the extent that its inner contents would at least allow to be processed by the cryptographic verification building block".
2. **Identification of the signing certificate** (5.2.3) — identifica el cert firmante; si no puede, devuelve `INDETERMINATE` + `NO_SIGNING_CERTIFICATE_FOUND`.
3. **Validation context initialization** (5.2.4).
4. **Revocation freshness checker** (5.2.5).
5. **X.509 certificate validation** (5.2.6) — construcción y validación de la cadena.
6. **Cryptographic verification** (5.2.7).
7. **Signature Acceptance Validation (SAV)** (5.2.8) — comprobación frente a las *signature constraints*.
8. **Signature validation presentation** (5.2.9).

## Clases de firma (cl. 4.3 / Annex B) — se corresponden con B-B/B-T/B-LT/B-LTA
- **Basic Signature**: "a signature that can be validated as long as the corresponding certificates are neither revoked nor expired."
- **Signature with Time**: "a signature that proves that the signature already existed at a given point in time."
- **Signature with Long-Term Validation Material**: "provides the long term availability of the validation material by incorporating all the material or references to material required for validating the signature."
- **Signature providing Long Term Availability and Integrity of Validation Material**: disponibilidad **e integridad** a largo plazo, "can help to validate the signature beyond many events that limit its validity (for instance, the weakness of used cryptographic algorithms, or expiration of validation data)."
- Pasar de una clase a otra es **Signature Augmentation**, regido por una *signature augmentation policy* (cl. 4.3).

## Políticas de firma — serie ETSI TS 119 172
- **TS 119 172-1** — building blocks y TOC de políticas legibles por humanos.
- **TS 119 172-2** — formato XML de la política.
- **TS 119 172-3** — formato ASN.1 de la política.
- **TS 119 172-4** — *validation policy* para firmas/sellos cualificados europeos usando **trusted lists** (clave para eIDAS; conecta con [[../05-confianza-pki/]]).

## Qué dice la norma vs qué hacemos nosotros
- (Por completar). Si el proyecto valida firmas AdES (de documentos o sellos), debería mapear su lógica a los estados de EN 319 102-1 y, para cualificadas, a la política TS 119 172-4 (validación contra trusted lists).

## Gotchas / cadáveres
- **Versión**: la vigente/publicada es **V1.4.1 (2024-06)**; la V1.3.1 (2021-11) fue superada y la V1.4.0 (2024-03) fue solo el texto de aprobación EN. Citar V1.4.1.
- El resultado "INDETERMINATE" NO es "inválido": significa que falta información (p.ej. no se pudo obtener revocación); un verificador serio distingue los tres estados. Con `INDETERMINATE` "the result may change when the DA runs the validation process again at a later point in time" (cl. 5.1.3).
- **La validación empieza por la clase MÁS alta**, no por Basic: salvo petición explícita del DA, el SVA arranca por el proceso de *Long Term Availability and Integrity* y baja llamando a los procesos de clases inferiores; el resultado de "the signature validation process applied last is then the final validation result" (cl. 5.1.3). No confundir con "evaluar primero Basic y parar": se evalúa Basic primero *dentro* de esa cascada, pero el veredicto final es el del último proceso aplicable.
- Cada building block devuelve `PASSED/FAILED/INDETERMINATE`; el estado global (`TOTAL-*`) agrega esos resultados más las *validation constraints* de la política.
- La validación cualificada europea depende de las **trusted lists** (TS 119 172-4 + EN 319 412/411): la parte PKI vive en 05-confianza-pki.

## Preguntas abiertas / sin confirmar
- Versiones exactas vigentes de cada parte de TS 119 172 (Part 4 aparece como V1.2.1 2026-02 en fuentes secundarias). "(sin confirmar)".
- ¿Qué librería de validación usamos y a qué versión de EN 319 102-1 se alinea? Verificar.

## Referencias
- Fuente oficial (citada verbatim): ETSI EN 319 102-1 V1.4.1 (2024-06) — portal ETSI (búsqueda "319 102-1").
- Políticas: ETSI TS 119 172-1/-2/-3/-4.
- Relacionadas: [[cades-en-319-122]], [[xades-en-319-132]], [[pades-en-319-142]], [[jades-119-182-1]], [[firma-remota-qes]]

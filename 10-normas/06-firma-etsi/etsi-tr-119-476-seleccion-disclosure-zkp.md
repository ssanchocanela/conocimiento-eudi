---
tema: ETSI TR 119 476 — Divulgación selectiva y Zero-Knowledge Proofs (informe técnico)
estado: revisado
fuente: norma
version_norma: ETSI TR 119 476 V1.2.1
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [etsi, tr-119-476, seleccion-disclosure, zkp, bbs, sd-jwt, mdoc, mso, unlinkability, privacidad, eidas2, informativo]
capa: curado
id: etsi-tr-119-476-seleccion-disclosure-zkp
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TR 119 476 V1.2.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: ts-04-zkp }
  - { tipo: referencia, destino: ts-14-zkp-firmas-multimensaje }
  - { tipo: referencia, destino: ts-13-zkp-circuitos-aritmeticos }
  - { tipo: referencia, destino: sd-jwt-vc }
---

# ETSI TR 119 476 — Selective disclosure and Zero-Knowledge Proofs

## En una frase
Es un **informe técnico (TR)**, por tanto **informativo y NO normativo**, que inventaría y analiza el panorama de esquemas criptográficos de divulgación selectiva, inlinkability y predicados (SD-JWT, ISO mDL MSO, BBS/BBS+, ZKP programables, salted-hashes…) y evalúa su encaje con los (Q)EAA/PID de eIDAS2; **no impone requisitos**, sino que sirve de *input* a los futuros TS de ETSI y a la evolución del ARF.

## Contexto / dónde encaja
- Un **TR (Technical Report)** en ETSI es un documento de estudio: recopila estado del arte y da recomendaciones. **No contiene cláusulas normativas ("shall") exigibles**; su valor es de referencia y alimentación de la estandarización posterior. Contrástese con los TS de firma de esta misma carpeta ([[jades-119-182-1]], [[pades-en-319-142]], [[cades-en-319-122]], [[creacion-validacion-en-319-102-1]]), que sí son normativos.
- Es el puente conceptual entre la criptografía de divulgación selectiva y los **TS exploratorios del ARF** sobre ZKP. Este informe (V1.2.1, 2024-07) es anterior y **nutre** esas líneas de trabajo:
  - [[ts-04-zkp]] (TS4, visión general ZKP en la wallet) ↔ marco general del informe.
  - [[ts-14-zkp-firmas-multimensaje]] (TS14, firmas multi-mensaje / BBS) ↔ cláusula 4.3 del TR (BBS+, CL, PS-MS, Mercurial).
  - [[ts-13-zkp-circuitos-aritmeticos]] (TS13, circuitos aritméticos) ↔ cláusula 4.5 del TR (zk-SNARK/STARK, Bulletproofs).
- Formatos de la wallet analizados en detalle: [[sd-jwt-vc]] (SD-JWT como salted-hash) e ISO mDL MSO (mdoc), por ser los que el ARF fija para PID.

## Cómo funciona (qué analiza el informe, lo real del texto)

### Alcance (cláusula 1)
El documento *"analyses cryptographic schemes for selective disclosure and their potential application for privacy of electronic attestation attributes in line with the expected requirement of"* eIDAS2. Dos avisos clave del propio Scope:
- **NOTE 2:** *"Range proofs, and more general predicate proofs as well as general-purpose ZKPs are out of scope in the ARF"* — el TR los describe, pero reconoce que el ARF (en su versión de entonces) no los exige.
- Estructura en tres capas: esquemas de firma (cl. 4) → formatos (Q)EAA (cl. 5) → protocolos/sistemas (cl. 6); y un análisis específico del encaje en eIDAS2 (cl. 7).

### Cuatro categorías de divulgación selectiva (cláusula 4.1, verbatim)
*"There exist four main categories to enable selective disclosure:"*
1. **(Q)EAA atómicas** (cl. 4.2): una credencial por atributo; se combinan en la presentación. Logran *verifier unlinkability*, pero *"Fully unlinkable (Q)EAAs are, however, not possible"* y no garantizan el *pairing* correcto de atributos sin mecanismos extra.
2. **Firmas multi-mensaje** (cl. 4.3), que *"typically relies on commitments"*: **BBS/BBS+**, **CL-signatures**, **Mercurial**, **PS-MS**. Diseñadas para divulgación selectiva **y full unlinkability** (BBS+ con *blinded signatures* es totalmente *unlinkable*), pero basadas en *pairings* sobre curva elíptica **aún no plenamente estandarizados** (ISO/IEC PWI 24843 pretende estandarizar BBS+).
3. **Salted attribute hashes** (cl. 4.4): se firma una colección de *digests* salteados, p.ej. `SHA256(salt||attribute)`. *"Salted attribute hashes are a widely deployed concept"*. **Es la base tanto de ISO mDL MSO como de IETF SD-JWT.** El emisor entrega atributos en claro más la lista ordenada de hashes salteados firmada; la privacidad máxima se da si los *salts* se entregan al verificador solo *on a need to know basis*.
4. **Pruebas sobre circuitos aritméticos (ZKP programables)** (cl. 4.5): Bulletproofs, **zk-SNARK**, **zk-STARK**. Pueden aportar mecanismos adicionales más allá de las tres anteriores (predicados, revocación con privacidad).

### Formatos y protocolos (cl. 5 y 6)
Inventario amplio y descriptivo: X.509 attribute certs, W3C VC Data Model + BBS Cryptosuite, Hyperledger AnonCreds, IETF SD-JWT, ISO/IEC 18013-5 MSO, JWP, Idemix/U-Prove, KVAC, DAA con TPM, ISO mDL device/server retrieval, 18013-7, 23220-4… Incluye también una técnica propuesta por el propio informe: **predicados mediante cadenas de hash (HashWires)** sobre salted-hashes.

### Encaje en eIDAS2 (cláusula 7)
Se centra en **ISO mDL y SD-JWT** *"because these formats are explicitly specified as selective disclosure formats for PIDs in the ARF"* (ambos admiten algoritmos aprobados por SOG-IS y QSC a futuro). Analiza además viabilidad de **BBS+** (cl. 7.4) y de **ZKP programables** (cl. 7.5) como candidatos a **futuras** versiones del ARF / TS 119 472-1 / TS 119 462.

## Qué dice la norma vs qué hacemos nosotros
- **Es un informe, no una norma:** no genera obligaciones de conformidad. En nuestro corpus se cita como fundamento conceptual y trazabilidad hacia los TS del ARF, no como requisito de implementación.
- Conclusión del informe relevante para nuestros despliegues (cláusula 10, resumida): tanto **MSO (ISO mDL)** como **SD-JWT** *"meet the eIDAS2 regulatory and technical requirements on selective disclosure when defined as revealing at least one attribute from a single PID or (Q)EAA"*. Pero advierte dos límites estructurales:
  - *"Neither format supports selective disclosure of at least two attributes from multiple distinct PID/(Q)EAAs. Neither format supports predicates."*
  - *"the major drawback with ISO mDL MSO and SD-JWT is the lack of unlinkability"*: no hay *issuer unlinkability* ni *full unlinkability*; la *verifier unlinkability* solo se consigue con **emisión por lotes (batch) con salts únicos**, lo que recarga al emisor (PIDP/QTSP).
- Esto justifica por qué, en nuestros flujos actuales de emisión (SD-JWT/mdoc), la *unlinkability* real exige emisión por lotes y rotación de credenciales; las propiedades de *full unlinkability* quedan para esquemas (BBS+, zk-SNARK) todavía en estandarización/investigación.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **No confundir "TR" con "TS".** Este documento no impone nada; citarlo como si fuera normativo es un error. Para requisitos exigibles hay que ir a los TS correspondientes (119 471 políticas de emisión, 119 472-1 perfiles (Q)EAA, 119 462 interfaces wallet).
- Los predicados y ZKP de propósito general estaban **fuera de alcance del ARF** cuando se escribió el TR (Scope NOTE 2); los TS exploratorios [[ts-04-zkp]]/[[ts-13-zkp-circuitos-aritmeticos]]/[[ts-14-zkp-firmas-multimensaje]] representan el movimiento posterior para incorporarlos.
- SD-JWT y mdoc MSO comparten la **misma primitiva** (salted-hash), de ahí que compartan límites: sin *unlinkability* nativa y sin predicados.
- El informe **desaconseja** usar SD-JWT sobre JSON-LD + linked data proofs (carencia de soporte de *data integrity proofs* y riesgos de *polyglot parsing*).

## Preguntas abiertas / sin confirmar
- ¿Se referenciará BBS+ (vía ISO/IEC PWI 24843) o zk-SNARK en una versión futura del ARF o en TS 119 472-1 / 119 462? El TR lo plantea como posibilidad, no como hecho.
- Trazabilidad exacta entre las cláusulas del TR y el contenido final de TS4/TS13/TS14 del ARF dev 3.0.0 (verificar que los mapeos de esta ficha siguen vigentes tras esos TS).
- No se ha reproducido el informe completo (128 p.); apartados como Annex A (tablas comparativas) y cláusula 8 (revocación con privacidad: OCSP must-staple, acumuladores) quedan solo resumidos.

## Referencias
- Fuente oficial: ETSI TR 119 476 V1.2.1 (2024-07) — *Electronic Signatures and Trust Infrastructures (ESI); Analysis of selective disclosure and zero-knowledge proofs applied to Electronic Attestation of Attributes*. Disponible en etsi.org/deliver.
- Texto fuente procesado: `scratchpad/etsi-pdfs/tr119476-v1.2.1.txt` (cláusulas citadas verbatim: 1 Scope, 4.1, 4.4.1, 7.1, 10).
- Fichas relacionadas: [[sd-jwt-vc]], [[ts-04-zkp]], [[ts-13-zkp-circuitos-aritmeticos]], [[ts-14-zkp-firmas-multimensaje]].
- TS normativos que el TR alimenta: ETSI TS 119 471 (políticas emisión), TS 119 472-1 (perfiles (Q)EAA), TS 119 462 (interfaces wallet).

---
tema: "ETSI TS 119 472-1 — Perfiles de Atestación Electrónica de Atributos, Parte 1: requisitos generales"
estado: revisado
fuente: norma
version_norma: ETSI TS 119 472-1 V1.2.1 (2026-02)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [eaa, qeaa, pub-eaa, atestacion-atributos, semantica, sd-jwt-vc, mdoc, w3c-vc, x509-ac, etsi, 119472-1, eudi]
capa: curado
id: etsi-119-472-1-atestacion-general
node_type: Perfil
in_force: true
provenance: { instrumento: "ETSI TS 119 472-1 V1.2.1 (2026-02)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-472-2-presentacion }
  - { tipo: referencia, destino: etsi-119-472-3-emision }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: etsi-119-471-eaasp }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: mandatado-por, destino: reg-2024-2977 }
---

# ETSI TS 119 472-1 — Atestación Electrónica de Atributos, Parte 1: requisitos generales

## En una frase
Es el **marco general de la serie 119 472**: define el **modelo de datos (semántica)** de las
Electronic Attestations of Attributes (EAA) del Reglamento (UE) 2024/1183, con requisitos específicos
para **QEAA** y **PuB-EAA**, y lo concreta en **cuatro realizaciones** (SD-JWT VC, ISO/IEC-mdoc,
JSON-LD W3C-VC y X.509-AC).

> Alcance (cl.1): *"Specifies a data model (semantics) for Electronic Attestations of Attributes, a
> new object defined by the Regulation (EU) 2024/1183 ... Defines 4 realizations for the former data
> model"* (SD-JWT VC, ISO/IEC-mdoc, JSON-LD W3C-VC, X.509-AC); *"Aims to support the Commission
> Implementing Regulation (EU) 2024/2977."*

## Contexto / dónde encaja
Parte 1 (**general**) de la familia 119 472, que es el paraguas semántico de:
- **Parte 2 — presentación** de EAA/PID al Relying Party → [[etsi-119-472-2-presentacion]].
- **Parte 3 — emisión** (OpenID4VCI) → [[etsi-119-472-3-emision]].

Se apoya / enlaza con:
- Las **realizaciones**: [[sd-jwt-vc]] (SD-JWT VC), ISO/IEC 18013-5 e ISO/IEC 23220-2 para mdoc (ver
  [[iso-18013-5-mdoc-mdl]]), W3C VC Data Model v2.0, y RFC 5755 (X.509 Attribute Certificates).
- Los proveedores de EAA: [[etsi-119-471-eaasp]] (EAASP, requisitos de política/TSP del emisor de EAA).
- El **modelo de confianza** EUDI y los perfiles de certificado: [[modelo-confianza-eudi]],
  [[perfiles-certificado-etsi]].
- El marco legal: Reglamento (UE) 2024/1183 (eIDAS 2) y CIR (UE) 2024/2977.

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Profiles for Electronic Attestation of Attributes; Part 1: General
  requirements". Versión analizada **V1.2.1 (2026-02)**. Prefijos de requisitos:
  `EAA-<clausula>-NN` (general), `QEAA-...` (cualificadas), `PuB-EAA-...` (sector público / authentic
  source).
- **Semántica común (cl.4)** antes de cada realización. Áreas (cl.4.1): (1) **EAA metadata** (cl.4.2),
  (2) **attested attributes** (cl.4.3), (3) **attested attributes metadata** (cl.4.4), (4) **key
  binding** (cl.4.5), (5) **firma digital de la EAA y certificado de firma** (cl.4.6).
- **EAA metadata (cl.4.2)** — catálogo de campos semánticos: EAA specification (type/context/schema),
  **EAA category**, identifier, issuer identifier, "issued on behalf", subject/attribute-subject
  identifiers y **pseudónimos**, issuance (time indication), **validity periods** (administrativo vs
  técnico), datos que **restringen el uso** (audience, *one-time use*), attributes evidence, **status
  service**, renewal service y EAA short-lived.
- **Categoría de EAA (cl.4.2.2)** — señal explícita del tipo:
  - `EAA-4.2.2-01`: *"The EAA category shall be an explicit signal identifying the category of the EAA
    in the context where the EAA has been issued."*
  - `QEAA-4.2.2.2-02`: la URN de categoría es `urn:etsi:esi:eaa:eu:qualified` (cumple Annex V del
    Reglamento 2024/1183).
  - `PuB-EAA-4.2.2.3-02`: la señal es `urn:etsi:esi:eaa:eu:pub` (cumple Annex VII).
- **Cuatro realizaciones** (cada una repite la estructura metadata/attributes con sus requisitos
  propios y los específicos QEAA/PuB-EAA):
  - **cl.5 SD-JWT VC** (IETF SD-JWT VC), con soporte explícito a *selective disclosure* y disclosure
    schema.
  - **cl.6 ISO/IEC-mdoc** (18013-5 + 23220-2; namespace mDL vs namespace general).
  - **cl.7 JSON-LD W3C-VC** (W3C VC Data Model v2.0, 15-may-2025).
  - **cl.8 X.509-AC** (RFC 5755).

## Qué dice la norma vs qué hacemos nosotros
- Es la norma **fundacional de EAA** en el stack ETSI-EUDI: fija *qué significa* cada campo de una
  atestación con independencia del formato. Las partes 2 (presentación) y 3 (emisión) la referencian
  como semántica base.
- En nuestro proyecto las realizaciones en uso son **SD-JWT VC** y **ISO/IEC-mdoc** (PID y EAA);
  JSON-LD y X.509-AC están definidas pero no las usamos.
- Conceptos clave que debemos respetar al emitir: señal de **categoría** (QEAA/PuB-EAA), separación
  **validez administrativa vs técnica**, **status service**, *one-time use* y **audience** para
  restringir el uso.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Tres niveles de requisito por campo**: `EAA-*` (todas), `QEAA-*` (cualificadas) y `PuB-EAA-*`
  (sector público/authentic source). Un mismo campo tiene reglas distintas según la categoría; no
  mezclar.
- **Las URN de categoría son literales normativos**: `urn:etsi:esi:eaa:eu:qualified` y
  `urn:etsi:esi:eaa:eu:pub`. Escribir mal la URN rompe el reconocimiento automático exigido por los
  Annex V/VII del Reglamento.
- **Validez administrativa ≠ técnica** (cl.4.2.8): la ventana de validez del dato atestado y la del
  contenedor criptográfico se definen por separado; confundirlas causa errores de expiración.
- **mdoc tiene dos namespaces** (cl.1 NOTE): 18013-5 para mDL, 23220-2 para EAA que **no** son mDL.
  Elegir el namespace equivocado invalida la EAA.
- **X.509-AC ya está en esta Parte 1** (cl.8), pero en la Parte 2 la presentación X509-AC EAAP aún no
  existe ("will be added in the next version"): semántica definida ≠ presentación disponible.
- **Dependencias con versión muy reciente**: W3C VC DM v2.0 (15-may-2025), SD-JWT VC, 18013-5/23220-2;
  cuidado con implementaciones sobre borradores anteriores.

## Preguntas abiertas / sin confirmar
- Qué realizaciones soporta de verdad nuestra emisión hoy (SD-JWT VC + mdoc) y si declaramos categoría
  QEAA/PuB-EAA correctamente.
- Si usamos *one-time use* / audience para limitar el uso de EAA en nuestros flujos.
- Encaje de validez administrativa vs técnica con nuestro status service.

## Referencias
- Fuente oficial: ETSI TS 119 472-1 V1.2.1 (2026-02) — "ESI; Profiles for Electronic Attestation of
  Attributes; Part 1: General requirements":
  https://www.etsi.org/deliver/etsi_ts/119400_119499/11947201/
- Normas ligadas: [[etsi-119-472-2-presentacion]] (presentación), [[etsi-119-472-3-emision]]
  (emisión), [[etsi-119-471-eaasp]] (proveedor de EAA), [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]],
  [[modelo-confianza-eudi]], [[perfiles-certificado-etsi]].
- Realizaciones: IETF SD-JWT VC, ISO/IEC 18013-5, ISO/IEC 23220-2, W3C VC Data Model v2.0, RFC 5755.
- Base legal: Reglamento (UE) 2024/1183 (eIDAS 2), CIR (UE) 2024/2977.
- Texto fuente: `scratchpad/norm-txt/ts_11947201v010201p.txt`.
- Personas que saben de esto: "(por asignar)".

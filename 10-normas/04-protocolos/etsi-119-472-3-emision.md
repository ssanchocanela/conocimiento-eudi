---
tema: ETSI TS 119 472-3 — Perfil de emisión de PID/EAA a la EUDI Wallet (OpenID4VCI/HAIP)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 472-3 V1.1.1 (2026-03), adaptada por CIR (UE) 2026/1731
actualizado: 2026-11-12
responsable: (por asignar)
tags: [etsi, 119-472-3, emision, openid4vci, haip, grants, pid, eaa, verificado-fuente]
capa: curado
id: etsi-119-472-3-emision
node_type: Perfil
in_force: true
provenance: { instrumento: "ETSI TS 119 472-3", version: "V1.1.1 (2026-03)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: perfila, destino: openid4vci }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
  - { tipo: mandatado-por, destino: reg-2024-2982 }
  - { tipo: usa, destino: sd-jwt-vc }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: haip }
requisitos:
  - { id: gen-req-4.1-03, en_vigor: true,  enunciado: "la wallet soporta ambos grants (authz y pre-auth)" }
  - { id: gen-req-4.1-04, en_vigor: true,  enunciado: "el provider soporta al menos un grant" }
  - { id: gen-req-4.1-05, en_vigor: false, anulado_por: reg-2026-1731, enunciado: "descartaba pre-auth para emision presencial / LoA alto" }
---

# ETSI TS 119 472-3 — perfil de emisión de PID/EAA a la EUDI Wallet

> **Verificado contra el PDF oficial** (ETSI, descarga gratuita). Requisitos citados verbatim.

## En una frase
Perfil EUDI del protocolo de **emisión**: concreta y **extiende OpenID4VC-HAIP** (que a su vez
perfila OpenID4VCI) con los requisitos propios de la EUDI Wallet para que PID/EAA Providers emitan
atestaciones a la wallet. Es la norma ETSI que el CIR **2026/1731** incorpora al acto de protocolos
(2024/2982, "Protocols and interfaces referred to in Article 4").

## Por qué es vinculante
- **CIR 2026/1731, Annex XI** (reemplaza el Annex I de 2024/2982): *"The technical specification
  ETSI TS 119 472-3 V1.1.1 (2026-03) shall apply with the following adaptations:"* → el contenido de
  TS 119 472-3 pasa a ser de obligado cumplimiento (con las adaptaciones listadas abajo).
- TS 119 472-3 se apoya en y **extiende** HAIP: *"The protocol specified builds on OpenID4VC-HAIP,
  which defines a profile of OpenID4VCI. In addition to that, the protocol extends OpenID4VC-HAIP for
  meeting requirements imposed by the EUDI Wallet"*.

## Requisitos clave de emisión (clause 4.1 "General requirements") — VERBATIM
- **GEN-REQ-4.1-01**: *"The EUDI Wallet shall implement the profile of the protocol defined in
  OpenID4VCI specified by the requirements defined for the Wallet in OpenID4VC-HAIP, clause 4 and its
  subclauses, unless specified otherwise in the present document."*
- **GEN-REQ-4.1-02**: *"When PID Providers and the EAA Providers are issuing PIDs and EAAs into the
  EUDI Wallet, they shall implement the protocol defined in OpenID4VCI, specified by the requirements
  defined for the Issuer in OpenID4VC-HAIP, clause 4 and its subclauses, unless specified otherwise in
  the present document."*
- **GEN-REQ-4.1-03**: *"The EUDI Wallet shall support the following flows: the Authorisation Code Flow
  as specified in clause 3.4 of OpenID4VCI, **and** the Pre-Authorised Code Flow as specified in clause
  3.5 of OpenID4VCI."* → la **Wallet** soporta **ambos**.
- **GEN-REQ-4.1-04**: *"PID/EAA Providers … shall implement **at least one** of the following flows:
  the Authorisation Code Flow as specified in clause 3.4 of OpenID4VCI, **or** the Pre-Authorised Code
  Flow as specified in clause 3.5 of OpenID4VCI."* → el **Provider** soporta **al menos uno**.
- **GEN-REQ-4.1-05** *(ANULADO por 2026/1731 — ver adaptaciones)*: *"PID Providers implementing the
  Pre-Authorised Code Flow shall perform user authorisation with the physical presence."* + NOTA:
  *"…Pre-Authorised Code Flow does not provide sufficient security against hijacking attacks for remote
  scenarios and therefore online issuance requiring user authentication with Level of Assurance HIGH is
  discarded for the Pre-Authorised Code Flow."*
- **GEN-REQ-4.1-06**: esquema de invocación `eu-eaa-offer://`.
- **ISS-CRED-OFFER-4.3-01** (clause 4.3): *"PID/EAA Providers shall support at least one of the
  following Grant Types: 'authorisation_code' or 'urn:ietf:params:oauth:grant-type:pre-authorised_code',
  as defined in clause 4.1.1 of OpenID4VCI."*
- **AUTH-REQ-4.4.1-01**: los requisitos de PAR (clause 4.4) **solo aplican** a providers que
  implementan el Authorisation Code Flow.
- **ISS-MDATA-4.2.1-01**: el Issuer Metadata debe ser **signed metadata** (OpenID4VCI clause 12.2.3).

## Adaptaciones que introduce el CIR 2026/1731 (Annex XI → Annex I de 2024/2982)
- **4.1 General requirements**: **GEN-REQ-4.1-05 = Void** y su **NOTE = Void**. → en la versión
  legalmente aplicable, **desaparece** la exigencia de presencia física y la de "LoA HIGH descartada
  para pre-auth". Queda vigente GEN-REQ-4.1-04 (al menos un grant).
- **4.2.3** (registration cert del PID/EAA Provider a la wallet): ISS-MDATA-REG_CERT-4.2.3-04 (el
  registration certificate va en el array `issuer_info`); ISS-MDATA-REG_CERT-4.2.3-07 = void.

## Consecuencia práctica (resuelve una duda frecuente)
**Un PID Provider NO está obligado a soportar ambos grants.** Debe soportar **al menos uno**; emitir
el PID **solo por `pre-authorized_code` es conforme**. La restricción de que pre-auth no sirve para
LoA HIGH (que vendría de la NOTE de 4.1-05) **está anulada por 2026/1731** en el perfil EUDI. La que
sí debe soportar ambos flujos es la **Wallet** (GEN-REQ-4.1-03).

> Aviso de método: **HAIP clause 4** por sí solo dice *"both Wallet and Issuer MUST support the
> authorization code flow"*; **TS 119 472-3 lo sobrescribe** para EUDI (GEN-REQ-4.1-02 "unless
> specified otherwise" + 4.1-04). Siempre validar contra la norma EUDI, no solo HAIP. Ver [[haip]].

## Preguntas abiertas
- TS 119 472-1 y -2 (perfiles general y de presentación de atestación) no están aún ingeridos en
  detalle — pendientes en la ingesta ETSI.
- Confirmar versiones de OID4VCI/HAIP que TS 119 472-3 referencia (HAIP 24-dic-2025; OID4VCI 1.0).

## Referencias
- **ETSI TS 119 472-3 V1.1.1 (2026-03)** — PDF oficial ETSI (descarga gratuita), clause 4 (EAA
  issuance flows), 4.1 General requirements, 4.3 Credential Offer, 4.4 PAR.
- CIR (UE) **2026/1731**, Annex XI (adaptaciones) — ver `../01-marco-legal/_tracker-eur-lex.md`.
- Relacionado: [[haip]], [[openid4vci]], [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]].

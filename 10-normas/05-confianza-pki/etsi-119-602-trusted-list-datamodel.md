---
tema: ETSI TS 119 602 — Modelo de datos de listas de entidades de confianza (LoTE)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 602 V1.1.1 (2025-11)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trusted-lists, lote, data-model, xml, json, cbor, pid, wallet, psbeaa, etsi, eudi]
capa: curado
id: etsi-119-602-trusted-list-datamodel
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 602 V1.1.1 (2025-11)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: etsi-119-615-trusted-lists-procedures }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-412-6-perfil-cert-eudi }
---

# ETSI TS 119 602 V1.1.1 — Modelo de datos de Trusted Lists (LoTE)

## En una frase
Define un **modelo de datos abstracto** para "listas de entidades de confianza" (LoTE) y sus
**bindings** (XML, JSON, CBOR), generalizando la Trusted List clásica de [[etsi-119-612-trusted-lists]]
y aportando **perfiles específicos EUDI** (listas de proveedores de PID, de wallets, de
certificados de acceso de RP y de organismos públicos emisores de EAA).

## Contexto / dónde encaja
Es el **modelo de datos** que sustenta la confianza en EUDI: generaliza TS 119 612 para cubrir
los nuevos roles del eIDAS2. Verbatim (NOTE cláusula 1): *"The data model for a list of trusted
entities aims to be an abstract generalization of the existing specifications of trusted lists
provided in ETSI TS 119 612."* Se complementa con [[etsi-119-615-trusted-lists-procedures]]
(cómo usar/interpretar las listas) y con [[modelo-confianza-eudi]]. Los certificados listados
siguen los perfiles de [[etsi-119-412-6-perfil-cert-eudi]].

## Qué define (conceptos y estructura)
- **Conceptos base (cláusula 4)**: **LoTE** (lista que materializa el resultado de un proceso de
  aprobación), **approval scheme** (el proceso de supervisión/aprobación), **trusted entities**
  (legales, naturales u objetos), **trusted entity services** (el ámbito concreto reconocido,
  con un *type identifier*), **LoTESO** (scheme operator responsable de establecer/mantener/
  publicar la LoTE), **syntax bindings** y **LoTE profiles**.
- **Estructura (cláusula 5)**: cabecera de lista/esquema + lista de entidades, cada entidad con
  sus servicios y el **histórico** de cada servicio.
- **Componentes (cláusula 6)**: formatos, uso de URIs, date-time, soporte multilingüe, código de
  país, versión/sequence number/tipo de LoTE, scheme operator (nombre/dirección), scheme
  name/URI, *status determination approach*, y el **Trusted Entities List** (entidad → servicios
  → histórico de servicio).
- **Bindings (Anexo A)**: XML y JSON. Un binding es *"an instantiation of the LoTE data model
  into a given syntax such as XML, JSON, CBOR, etc."*
- **Perfiles EUDI (Anexos normativos D–I)**: D proveedores de **PID**; E **wallet providers**;
  F proveedores de **certificados de acceso de RP (WRPAC)**; G registros de RP; H **organismos
  públicos emisores de EAA (PSBEAA)**; I registradores/registros.

## Requisitos clave (cita verbatim corta)
- Qué es una LoTE — 4.1: *"They represent the outcome of a process of approval, whereby the
  listed entities are assessed as being trustworthy for the services they provide and granted a
  particular status corresponding to this level of trustworthiness."*
- Ámbito del reconocimiento — 4.4: el scope se materializa en *"trusted entity service"* entries
  *"associated to a specific type identifier when applicable, this type identifier then giving
  the precise scope of the recognition."*
- Responsable de publicación — 4.5: *"the LoTESO is the body responsible for establishing,
  maintaining and publishing the LoTE."*
- Perfiles como restricción — 4.7: un LoTE profile *"can condition, forbid, or require their
  presence. LoTE profile cannot however make the presence of a mandatory component optional..."*
- Alcance EUDI — cláusula 1: *"...specifically applies to European Union lists of providers of
  person identity data, wallet providers, providers of wallet relying party access certificates,
  and public sector bodies issuing electronic attestations of attributes..."*

## Qué dice la norma vs qué hacemos nosotros
- EUDI necesita **nuevas listas** más allá de la TL de QTSP clásica (proveedores PID, wallets,
  WRPAC, PSBEAA). Esta TS es el modelo que las define; los perfiles concretos están en los
  Anexos D–I.
- Nuestro verificador consume trust lists: revisar la **forma (shape)** esperada frente a este
  modelo y a 119 612 (ver blocker de `trust_lists` shape en verifier-mdoc en memoria).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Un **LoTE profile sólo puede endurecer**: puede volver obligatorio un elemento opcional o
  prohibirlo, pero **nunca** relajar un componente obligatorio a opcional.
- El modelo es **multi-binding**: XML y JSON se definen aquí, pero puede haber **varios bindings
  en la misma sintaxis** (p.ej. scheme info implícito vs explícito) — no asumir un único JSON
  canónico.
- Las entidades de confianza pueden ser **objetos**, no sólo personas — relevante para listas de
  certificados/claves.
- Es TS V1.1.1 de 2025-11: primera versión, aún alineándose con los actos de ejecución EUDI.

## Preguntas abiertas / sin confirmar
- ¿Qué binding (XML/JSON) y qué perfil (Anexo D/E/F/H) consume nuestro verifier-mdoc, y cuadra
  con el `trust_lists` shape que esperaba?
- ¿Los actos de ejecución EUDI referencian 119 602 o siguen sobre 119 612 para la TL de QTSP?

## Referencias
- Fuente oficial: ETSI TS 119 602 V1.1.1 (2025-11) — *Lists of trusted entities; Data model*.
- Normas relacionadas: [[etsi-119-612-trusted-lists]], [[etsi-119-615-trusted-lists-procedures]],
  [[etsi-119-412-6-perfil-cert-eudi]], [[modelo-confianza-eudi]].
- Personas que saben de esto: (por asignar)

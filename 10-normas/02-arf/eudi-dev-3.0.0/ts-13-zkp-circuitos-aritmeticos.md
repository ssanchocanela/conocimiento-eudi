---
tema: ARF TS13 — Zero-Knowledge Proofs basados en circuitos aritméticos (zkSNARKs)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 13"
version_norma: ARF 3.0.0 (TS13)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts13, zkp, zksnark, circuitos, privacidad, mdoc, sd-jwt]
capa: curado             # interno | curado
id: ts-13-zkp-circuitos-aritmeticos
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS13)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: dcql }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: cbor-cose-base }
---

# ARF TS13 — ZKP basados en circuitos aritméticos

## Título oficial
*Specification for the implementation of Zero-Knowledge Proofs based on arithmetic circuits in the EUDI Wallet* (TS13; nombre de archivo/repo: `zksnarks`).

## Objetivo / alcance
Especificación modular de requisitos para implementar **Zero-Knowledge Proofs (ZKP) basados en circuitos aritméticos, sin trusted setup**, en la EUDI Wallet. El objetivo es la **presentación selectiva/con predicados preservando la privacidad** (unlinkability) sobre atestaciones existentes mdoc y SD-JWT VC, **sin cambiar el formato de la credencial** (se prueba en ZK la validez de la firma del emisor).

## Cómo funciona (lo real)
- Un sistema ZK basado en circuito demuestra propiedades (p. ej. edad ≥ 18) sin revelar el atributo, probando en el circuito la verificación de la firma de la atestación.
- Circuitos especializados: **por esquema de firma**, **por predicado**, y por formato: un **circuito para atestaciones ISO 18013-5** (mdoc) y un **circuito para atestaciones JWT** (SD-JWT).
- Protocolos de presentación: ISO/IEC 18013-5 (2ª edición), mdoc usando **DCQL** y SD-JWT usando **DCQL** (ver [[dcql]]).
- Módulo de **revocación** compatible con ZK (generación de listas, parámetros de sistema).

## Requisitos técnicos clave (alto nivel)
- Propiedades de seguridad: completeness, soundness, zero-knowledge; **sin trusted setup**.
- Modularidad: separación entre esquema de firma, predicado y formato de atestación.
- Integración con el ciclo de vida de la wallet (emisión/presentación) sin modificar mdoc/SD-JWT VC.
- Consideraciones de rendimiento (prover en dispositivo del usuario).

## Estándares y versiones referenciadas
- [ISO/IEC 18013-5] (2ª edición) — formato mdoc y protocolo de presentación (ver [[iso-18013-5-mdoc-mdl]]).
- SD-JWT / SD-JWT VC — ver [[sd-jwt-vc]].
- DCQL (Digital Credentials Query Language) — ver [[dcql]].
- CBOR / COSE — ver [[cbor-cose-base]].
- [ETSI TS 119 476] — selective disclosure / ZKP (referencia de contexto).
- zkSNARK (circuitos aritméticos) como primitiva.

## Gotchas / cadáveres
- Es una de las tres TS de ZKP (TS4 base, TS13 circuitos/zkSNARK, TS14 multi-message signatures): TS13 y TS14 son enfoques criptográficos distintos y en gran parte exploratorios.
- En el índice de eudi.dev el slug aparecía como `ts13-zksnark`, pero el archivo del repo es `ts13-zksnarks.md`.

## Preguntas abiertas
- Elección final de curvas/circuitos y coste de prover en móviles de gama baja.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts13-zksnark/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts13-zksnarks.md`
- Fichas relacionadas: [[iso-18013-5-mdoc-mdl]], [[sd-jwt-vc]], [[dcql]], [[cbor-cose-base]]

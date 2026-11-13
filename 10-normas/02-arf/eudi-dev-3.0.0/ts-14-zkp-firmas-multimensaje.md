---
tema: ARF TS14 — Zero-Knowledge Proofs basados en multi-message signatures (BBS)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 14"
version_norma: ARF 3.0.0 (TS14)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts14, zkp, mms, bbs, privacidad, exploratorio, etsi]
capa: curado             # interno | curado
id: ts-14-zkp-firmas-multimensaje
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS14)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: ts-13-zkp-circuitos-aritmeticos }
---

# ARF TS14 — ZKP basados en firmas multi-mensaje (MMS / BBS)

## Título oficial
*Specification for the implementation of Zero-Knowledge Proofs based on multi-message signatures in the EUDI Wallet* (TS14; repo: `zkps-from-mms`).

## Objetivo / alcance
Especificación modular de requisitos para implementar **ZKP basados en multi-message signatures (MMS)** —principalmente la familia **BBS / BBS+ / BBS#**— en la EUDI Wallet, para presentación con **unlinkability** y selective disclosure.

**Aviso oficial importante:** es **trabajo exploratorio, NO una especificación final**. Se entregará a **ETSI** para su consolidación y estandarización formal, previsiblemente bajo **ETSI TS 119 476-2**.

## Cómo funciona (lo real)
- Las MMS firman un vector de mensajes (atributos) y permiten derivar pruebas que revelan un subconjunto y prueban predicados sin correlación entre presentaciones.
- Enfoque modular: esquema MMS + módulos adicionales (**device binding**, **range proofs**, **equality**, **set membership**).
- Esquemas MMS considerados: **basados en pairings** (BBS/BBS+) y **pairing-free** (BBS#), con comparación y recomendaciones.
- Nota de incompatibilidad: mdocs y SD-JWT VC actuales **no** son directamente compatibles con ZKP-MMS (requieren variante de credencial con firma BBS, p. ej. sobre W3C VCDM 2.0 + Data Integrity BBS cryptosuites).

## Requisitos técnicos clave (alto nivel)
- Encaje con medios de identificación a **LoA High** (CIR (UE) 2015/1502).
- Módulos: device binding, range proofs, equality, set membership.
- Issuance de credenciales con firma BBS vía OpenID4VCI.
- Consideraciones de curvas elípticas y hashing-to-curve.

## Estándares y versiones referenciadas
- **BBS / BBS+ / BBS#** (multi-message signatures) — primitiva central.
- [ETSI TS 119 476] (y futura **TS 119 476-2**) — selective disclosure y ZKP; destino de estandarización.
- SD-JWT VC — ver [[sd-jwt-vc]]; ISO/IEC 18013-5 (mdoc) — ver [[iso-18013-5-mdoc-mdl]].
- [W3C VCDM 2.0] + W3C Data Integrity BBS Cryptosuites.
- OpenID4VCI — ver [[openid4vci]].
- CBOR / COSE / JOSE — ver [[cbor-cose-base]].
- [RFC 9380] (hashing to elliptic curves), [ISO/IEC 20008-1:2013] (firmas anónimas).
- [CIR (UE) 2015/1502] (niveles de garantía).

## Gotchas / cadáveres
- No apto para producción: es exploratorio y migrará a ETSI; los números/normativa finales se definirán en TS 119 476-2.
- Requiere un **nuevo tipo de credencial** con firma BBS (no reutiliza mdoc/SD-JWT VC existentes), a diferencia de TS13 que prueba la firma en circuito sin cambiar el formato.

## Preguntas abiertas
- Elección final BBS+ vs BBS# (pairing-based vs pairing-free) y su device binding.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts14-zkps-from-mms/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts14-zkps-from-mms.md`
- Fichas relacionadas: [[ts-13-zkp-circuitos-aritmeticos]], [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]], [[openid4vci]]

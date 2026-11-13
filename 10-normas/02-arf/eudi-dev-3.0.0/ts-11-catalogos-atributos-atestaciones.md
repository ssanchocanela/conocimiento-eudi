---
tema: ARF TS11 — Interfaces y formatos para el catálogo de atributos y el catálogo de atestaciones
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 11"
version_norma: ARF 3.0.0 (TS11)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts11, catalogo, atributos, atestaciones, rulebook, api, etsi]
capa: curado             # interno | curado
id: ts-11-catalogos-atributos-atestaciones
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS11)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: arf-referencias-normativas }
---

# ARF TS11 — Catálogo de atributos y catálogo de atestaciones

## Título oficial
*Specification of interfaces and formats for the catalogue of attributes and the catalogue of attestations* (TS11).

## Objetivo / alcance
Especifica las **interfaces y formatos de los catálogos de la Comisión Europea** (catálogo de atributos y catálogo de atestaciones) exigidos por el Reglamento [(UE) 910/2014]. Incluye: modelo de datos del catálogo de atributos, guía sobre **Attestation Rulebooks**, modelos de datos de tipos de atestación y la **API** para gestionar esquemas de atestación legibles por máquina.

La gestión de esquemas de los atributos núcleo (Apéndice VI del Reglamento) se canaliza por los servicios **OOTS** (Once-Only Technical System) y su eDelivery.

## Cómo funciona (lo real)
- Modelo de datos del catálogo basado en vocabulario de catálogos de datos ([W3C DCAT]).
- API de gestión de esquemas protegida con OAuth 2.0 y registro dinámico ([RFC 7591]); integridad de esquemas con [W3C SRI] (Subresource Integrity).
- Verificación/recuperación hacia fuentes auténticas en los Estados miembro vía **ETSI TS 119 478**; listas de confianza vía **ETSI TS 119 612 / 119 602**.
- OOTS Common Services eDelivery usa [ISO 15000-3] (ebXML/AS4) como base.

## Requisitos técnicos clave
- Esquemas de atestación machine-readable con integridad verificable (SRI).
- Rulebooks de atestación como estructura normalizada para definir tipos y atributos.
- Interfaces de verificación/retrieval hacia authentic sources según ETSI TS 119 478.
- Formatos de credencial soportados: mdoc (ISO 23220) y SD-JWT VC.

## Estándares y versiones referenciadas
- [ETSI TS 119 478 V0.0.7] — verificación/retrieval hacia authentic sources.
- [ETSI TS 119 612 V2.3.1] — Trusted Lists; [ETSI TS 119 602 V0.0.1] — trusted lists (formato nuevo).
- [ISO/IEC 15000-3:2023] (ebXML registry) — base de OOTS eDelivery.
- [ISO/IEC 23220] (mobile eID building blocks); [ISO/IEC 18045:2022] (criterios de evaluación).
- [W3C DCAT], [W3C SRI / Subresource Integrity], [W3C VCDM].
- OpenID4VCI (ver [[openid4vci]]), OpenID for Verifiable Presentation (ver [[openid4vp]]).
- [OAuth 2.0], [RFC 7591] (dynamic client registration), [RFC 5280], [RFC 3986] (URI).
- Reglamentos: [(UE) 910/2014], [(UE) 2025/1569].
- SD-JWT VC (ver [[sd-jwt-vc]]).

## Gotchas / cadáveres
- Varias referencias ETSI están en versión borrador (119 478 V0.0.7, 119 602 V0.0.1): el formato de interfaces puede cambiar.

## Preguntas abiertas
- Encaje definitivo entre OOTS/eDelivery y las APIs de catálogo del ecosistema wallet.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts11-interfaces-and-formats-for-catalogue-of-attributes-and-catalogue-of-schemes.md`
- Fichas relacionadas: [[sd-jwt-vc]], [[openid4vci]], [[openid4vp]], [[arf-referencias-normativas]]

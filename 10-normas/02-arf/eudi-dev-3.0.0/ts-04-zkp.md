---
tema: TS4 - Implementación de Zero-Knowledge Proofs (ZKP) en la EUDI Wallet
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS4)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts4, zkp, bbs, selective-disclosure, privacidad, criptografia]
capa: curado
id: ts-04-zkp
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS4)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
---

# TS4 - Specification of Zero-Knowledge Proof (ZKP) Implementation in EUDI Wallet

## En una frase
Visión técnica (más que especificación cerrada) de los sistemas ZKP candidatos para una futura especificación de la EUDI Wallet, evaluando su encaje con el ARF e identificando carencias.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0, de carácter exploratorio. Complementa la divulgación selectiva ya soportada por [[sd-jwt-vc]] e [[iso-18013-5-mdoc-mdl]]. Los requisitos de alto nivel sobre ZKP están en ARF Anexo 2, Topic 53.

## Cómo funciona (lo real, no la teoría)
Versión 1.0.1 (2026-01-30, actualización editorial de licencia). El propio documento aclara que "Specification" sobredimensiona su contenido: es un análisis de candidatos, no una norma de integración. Cubre dos clases (siguiendo ETSI TR 119 476 y el paper EDIC Topic G):
- **Esquemas de firma multi-mensaje:** BBS+, variantes BBS sin pairing, BBS con prueba de posesión ECDSA (BBS#).
- **Pruebas sobre circuitos aritméticos:** credenciales anónimas desde ECDSA (SAAC), Crescent.

Conclusión central: **ningún enfoque actual es lo bastante maduro para integración directa.**

## Qué dice la norma vs qué hacemos nosotros
No aplicable aún a implementación; informativo. No hay ZKP en nuestro despliegue actual.

## Gotchas / cadáveres
- **Soporte criptográfico:** BBS+ requiere pairings y curvas pairing-friendly que HSM, secure elements y SIM no soportan hoy; operaciones Provider-side de BBS# y SAAC también carecen de soporte HSM.
- **Mapeo de atestaciones:** BBS+ necesita algoritmos (inexistentes) para convertir atestaciones ISO/IEC 18013-5 y SD-JWT VC en listas de mensajes.
- **Device binding:** la clave debe ligarse a una clave en el WSCD; BBS+ solo no lo provee (sí BBS#, el enfoque ECDSA y Crescent).
- **Setup y circuitos:** Crescent requiere trusted setup por circuito (~580 MB de parámetros y descarte seguro de secretos); el enfoque ECDSA necesita un circuito por sentencia de prueba.
- **Rendimiento:** tamaños y tiempos muy dispares; el enfoque ECDSA tiene el mayor overhead (~400 KB de prueba en un informe); BBS+ECDSA-PoP aún no probado en viabilidad/rendimiento/seguridad.
- **Unlinkability:** las presentaciones dependen de re-randomización de la prueba (BBS#, Crescent, ECDSA).

## Preguntas abiertas / sin confirmar
- Qué esquema (si alguno) se estandarizará para una futura spec normativa.
- Disponibilidad de soporte HSM/SE para pairings y operaciones provider-side.

## Estándares referenciados
- ETSI TR 119 476 V1.2.1 (análisis de selective disclosure y ZKP sobre EAA).
- [[iso-18013-5-mdoc-mdl]] ISO/IEC 18013-5 (formato de atestación); [[sd-jwt-vc]] SD-JWT VC (formato de atestación).
- ISO/IEC PWI 24843 (credenciales atributo-basadas preservadoras de privacidad, preliminar).
- IRTF draft-irtf-cfrg-bbs-signatures (2025) (firma BBS, draft, no RFC).
- EDIC Topic G discussion paper v1.4; ARF Anexo 2 Topic 53.
- No referencia artículos eIDAS, OpenID, W3C ni otros RFC. Resto: papers académicos (BBS2004, Tes2023, Des2025, Fri2024, Paq2024).

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts4-zkp/
- Repositorio fuente: `docs/technical-specifications/ts4-zkp.md`
- Material interno relacionado: [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]]

---
tema: ARF Annex 5 — Design / Implementation Guides (5.01 y 5.02)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Annex 5"
version_norma: ARF 3.0.0 (Annex 5)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, annex5, design-guide, ux, accesibilidad, data-sharing, flujos]
capa: curado             # interno | curado
id: arf-annex5-design-guides
node_type: Concepto
in_force: true
provenance: { instrumento: "ARF 3.0.0 (Annex 5)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF Annex 5 — Design Guides

## Qué es
El **Annex 5** del ARF recoge las guías de diseño (Design Guides) de la EUDI Wallet. Son **recomendaciones, NO requisitos obligatorios**: buscan una experiencia de usuario común y accesible entre las implementaciones nacionales, sin imponer elementos de diseño concretos. Se compone de dos documentos:

## Annex 5.01 — Design Guide
**Título oficial:** *EUDI Wallet - Design Guide*.
**Objetivo/alcance:** principios, guidelines y buenas prácticas para un diseño consistente, coherente y accesible. Explícitamente **no** define elementos de diseño mandatorios; identifica principios y áreas clave a expandir en futuras iteraciones.

Estructura:
- **Criterios de diseño (sec. 2)** — basados en las 10 heurísticas de usabilidad (visibilidad del estado, correspondencia con el mundo real, control y libertad del usuario, consistencia y estándares, prevención de errores, reconocer antes que recordar, flexibilidad y eficiencia, diseño minimalista, ayuda a recuperarse de errores, ayuda y documentación), más **accesibilidad** y **writing** (lenguaje claro).
- **Consideraciones de diseño EUDI (sec. 3)** — autenticación del usuario, navegación de credenciales/documentos, presentación por QR, pantallas de confirmación/resumen/resultado, mensajes de error, privacy/security by design, **Trust Mark** y guías de notificaciones.

## Annex 5.02 — Design Guide: Data Sharing Scenarios
**Título oficial:** *EUDI Wallet Design Guide - Data Sharing Scenarios*.
**Objetivo/alcance:** expande las guías de diseño a los **escenarios de compartición de datos**, alineados con la sección 6.4 del ARF. Cubre los cuatro flujos principales que la wallet debe soportar:
- Remote same-device
- Remote cross-device
- Proximity supervised
- Proximity unsupervised

Estructura:
- Situaciones de identificación/autorización (los cuatro flujos; parte de los Service Blueprints del ARF).
- Puntos y **métodos de identificación** (con una tabla comparativa de métodos de autenticación).
- Recepción y configuración de la solicitud de datos por el usuario.
- **Autorización**: remota (online) y basada en proximidad.
- Casos de error.

## Estándares / referencias de diseño
- Heurísticas de usabilidad (Nielsen) como marco de los criterios.
- Accesibilidad: principios de diseño inclusivo (alineables con WCAG / EN 301 549 en implementaciones nacionales — el documento no fija versión normativa).
- Flujos de proximidad: NFC, Bluetooth/BLE, QR (coherentes con ISO/IEC 18013-5, ver [[iso-18013-5-mdoc-mdl]]).
- ARF sec. 6.4 (modelo de intercambio de datos) y Service Blueprints (desde ARF v1.1.0).

## Gotchas / cadáveres
- Son guías **no vinculantes**: la implementación nacional puede desviarse. Útiles para UX y consistencia, no como fuente de requisitos de conformidad.
- Las capturas (`media/5.01`, `media/5.02`) ilustran pantallas de ejemplo, no un design system obligatorio.

## Referencias
- Fuente oficial (eudi.dev 3.0.0):
  - 5.01: https://eudi.dev/3.0.0/annexes/annex-5/annex-5.01-design-guide/
  - 5.02: https://eudi.dev/3.0.0/annexes/annex-5/annex-5.02-design-guide-data-sharing-scenarios/
- Fuente del texto: repo `eudi-doc-architecture-and-reference-framework`, `docs/annexes/annex-5/`
- Fichas relacionadas: [[arf-vision-general]], [[iso-18013-5-mdoc-mdl]]

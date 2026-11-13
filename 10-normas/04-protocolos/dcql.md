---
tema: DCQL — Digital Credentials Query Language
estado: borrador          # borrador | revisado | curado
fuente: "norma: OpenID4VP 1.0 Final §6 (OIDF DCP WG)"
version_norma: Definido en OpenID4VP 1.0 Final (9 jul 2025), §6
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [dcql, openid4vp, presentation-exchange, query, presentacion]
capa: curado             # interno | curado
id: dcql
node_type: Estandar
in_force: true
provenance: { instrumento: "OpenID4VP 1.0 Final, seccion 6 (DCQL)", version: "1.0 Final (2025-07-09)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vp }
---

# DCQL — Digital Credentials Query Language

## En una frase
Lenguaje de consulta en JSON con el que el verificador describe **qué credenciales y qué claims** quiere que la wallet presente; es la "query" de [[openid4vp]].

## Contexto / dónde encaja
- No es una norma independiente: se define **dentro de OpenID4VP 1.0 Final (§6)**.
- Sustituye a **DIF Presentation Exchange (PE)** y su `presentation_definition`. En OpenID4VP 1.0 Final, DCQL es el **único** lenguaje de consulta (PE fue eliminado antes del Final, ~jun 2025).
- Lo usa el verificador en la Authorization Request; la wallet responde con el `vp_token` correspondiente.

## Cómo funciona (lo real, no la teoría)
- El verificador envía un objeto `dcql_query` (JSON) con:
  - `credentials`: lista de credenciales solicitadas, cada una con un `id`, su `format` (p.ej. `mso_mdoc`, `dc+sd-jwt`), restricciones de metadatos y los `claims` requeridos.
  - `credential_sets` (opcional): combinaciones/alternativas de credenciales ("pide A, o bien B+C"), con `required`/opcionales.
- La wallet evalúa la query contra las credenciales que posee y devuelve las presentaciones que cumplen.

> Pendiente: pegar un ejemplo real de `dcql_query` usado en el proyecto (formatos mdoc / SD-JWT VC y claims PID/mDL).

## Qué dice la norma vs qué hacemos nosotros
- (Por completar con las queries reales del proyecto).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Migración desde PE**: cualquier verificador/código que aún construya `presentation_definition` deja de ser válido contra OpenID4VP 1.0 Final. Hay que reescribir a DCQL.
- Periodo de transición confuso: DCQL se introdujo en Draft 22 (oct 2024) conviviendo con PE; distintos textos y SDKs pueden referirse a un estado intermedio. Verificar siempre contra 1.0 Final.
- El `format` y la forma de los `claims` en la query dependen del formato de credencial (mdoc vs SD-JWT VC): no son intercambiables.

## Preguntas abiertas / sin confirmar
- Algunos SDKs (p.ej. librerías PEX) siguen ofreciendo Presentation Exchange por compatibilidad; confirmar que el stack del proyecto emite/consume **DCQL** y no PE (sin confirmar).

## Referencias
- Fuente oficial: OpenID4VP 1.0 Final §6 — https://openid.net/specs/openid-4-verifiable-presentations-1_0.html
- Contexto de la eliminación de PE: anuncio DCP WG (mar–abr 2025), lista openid-specs-digital-credentials-protocols.
- Relacionado: [[openid4vp]].
- Personas que saben de esto: "(por asignar)".

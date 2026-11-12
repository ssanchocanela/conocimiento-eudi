---
tema: Guion de sesión de extracción de conocimiento
estado: borrador
actualizado: 2026-11-12
tags: [extraccion, entrevista, metodo]
---

# Guion de sesión con el compañero

Objetivo: convertir conocimiento tácito en fichas reutilizables con **mínima fricción para él**.
Él habla, tú capturas. No le pidas que escriba — grábalo o toma notas y tú rellenas las plantillas.

## Formato recomendado

- **Sesiones cortas y temáticas**: 45–60 min, un bloque del [temario](temario-prioritario.md) por sesión.
  Mejor 6 sesiones de 1h que 1 maratón de 6h (se pierde todo lo del final).
- **Graba audio** (con su permiso) + comparte pantalla si enseña configs/repos. La transcripción
  va a `30-interno/`; tú la curas luego.
- **Trae un caso concreto**: no "háblame del trust model", sino "enséñame qué pasó con el
  `trust_lists shape` roto en verifier-mdoc y cómo lo diagnosticaste". Lo concreto desbloquea lo tácito.

## Estructura de cada sesión (45–60 min)

1. **(5 min) Mapa**: "Dibújame en una servilleta cómo encaja esto con el resto." Foto → ficha.
2. **(20 min) Recorrido guiado**: que enseñe el flujo real en pantalla (repo, config, log de un
   caso real). Tú vas preguntando "¿y esto por qué?" cada vez que haga algo no obvio.
3. **(15 min) Los cadáveres**: las 4 preguntas transversales del temario. Aquí sale el oro.
4. **(10 min) Punteros**: ¿dónde está la doc? ¿a quién llamo? ¿qué está a medias?

## Técnicas para sacar lo tácito

- **"Enséñame, no me cuentes."** Que lo haga en pantalla; observa dónde duda o improvisa.
- **El novato imaginario**: "Si llega alguien nuevo el lunes, ¿qué le dirías el primer día
  para que no la líe?"
- **Silencio incómodo**: tras una respuesta, espera 3 segundos. Suele añadir el matiz importante.
- **El post-mortem**: "Cuéntame la última vez que esto te explotó. ¿Cómo supiste qué era?"
- **Pre-mortem**: "Imagina que dentro de 3 meses esto falla en producción. ¿Qué habrá sido?"
- **Caza de supuestos**: cada vez que diga "evidentemente", "obviamente", "como todos saben"
  → para y captura, porque eso es justo lo que no está escrito.

## Después de cada sesión (tú, 15–20 min)

1. Vuelca la transcripción/notas en `30-interno/sesion-YYYYMMDD-<tema>.md`.
2. Extrae cada punto reutilizable a una **ficha** (`plantilla-ficha-tema.md`) o un **ADR**
   (`plantilla-decision-adr.md`).
3. Marca en el [temario](temario-prioritario.md) lo cubierto.
4. Apunta las **preguntas de seguimiento** que surgieron para la próxima sesión.

## Checklist de cierre (última sesión)

- [ ] Todos los bloques A y B del temario cubiertos (los de máximo riesgo).
- [ ] Lista de contactos y accesos capturada (dónde están las credenciales, no las credenciales).
- [ ] Inventario de "qué está a medias" con su estado real.
- [ ] Punteros a toda la documentación existente (repos, wikis, drives).
- [ ] Una sesión de validación: le enseñas 2-3 fichas curadas y confirma que son correctas.

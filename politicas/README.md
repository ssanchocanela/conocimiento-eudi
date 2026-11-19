# Políticas ejecutables — puertas antes de la inferencia

La capa que hace la decisión del agente **gobernable y defendible**: antes de emitir una respuesta, el
contexto recuperado pasa por **puertas** que comprueban evidencia, validez, autoridad, confianza y
coste. Formaliza —de forma **auditable y versionada**— las reglas que el agente `eudi-normas` ya
aplicaba en prosa. Es la Fase 2 del brain (ver [`../20-decisiones/adr-007-puertas-y-politicas.md`](../20-decisiones/adr-007-puertas-y-politicas.md)).

## Ficheros

- **[`politicas.json`](politicas.json)** — la política **enforced** (umbrales, derivación de autoridad,
  puertas). Es config, por eso JSON (stdlib, sin pyyaml): lo lee `_tooling/politicas.py`. **Fuente única**
  de lo que se hace cumplir; editar aquí cambia el comportamiento de la puerta.
- Este README — el **porqué** y cómo se aplica (humano + agente).

## Las puertas

| Puerta | Qué comprueba | Al fallar |
|---|---|---|
| **evidencia** | ¿hay ≥1 ficha recuperada? | **rechaza**: declara que no está en el corpus, remite a fuente oficial |
| **validez** | ¿hay requisitos `en_vigor=false` en el contexto? (nivel cláusula, `requisitos.tsv`) | **marca**: no presentar como vigente; citar `anulado_por` |
| **autoridad** | nivel de cada fuente (vinculante / técnico-mandado / técnico / operativo / borrador / exploratorio) | **marca**: si solo borrador → exploratorio; un claim vinculante exige arista `mandatado-por` |
| **confianza** | mezcla de autoridad + validez → ALTA / MEDIA / BAJA | etiqueta la respuesta |
| **coste** | topes de amplitud de recuperación (`max_k`, `max_hops`) | recorta y avisa |

> **Derivación de autoridad** (no hay campo en el front-matter): se deriva de `provenance` + `node_type`
> + aristas `mandatado-por`, con los marcadores declarados en `politicas.json`. `in_force` de nodo **no**
> se usa (hoy es `true` en todos); la validez vive a nivel de cláusula en `requisitos.tsv`.

## Cómo se aplica

- **Automatizado** (quien ejecuta Python): `python3 _tooling/politicas.py "<consulta>" --json` corre
  `graphrag` y evalúa las puertas → **veredicto** (por puerta + global + etiqueta de confianza + etiquetas
  obligatorias).
- **A mano** (subagente `eudi-normas`, solo Read/Grep/Glob): aplica el skill
  [`aplicar-politicas`](../_tooling/skills/aplicar-politicas.md) siguiendo esta tabla sobre el contexto
  que recuperó.

## Alcance (honesto)

- **Puertas + políticas**: construidas y exigibles hoy sobre el paquete de contexto.
- **Control de coste**: aquí es **declaración + topes de recuperación**. El **medidor en tiempo real**
  (tope por consulta y por dominio, con contabilidad) pertenece al **Context Engine (Fase 3)**: no hay
  runtime que sirva consultas con un contador todavía.
- No sustituye el juicio humano para obligaciones legales concretas (ver `humano_requerido`).

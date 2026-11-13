---
tema: ADR-001 Ontología del grafo de conocimiento EUDI (Fase 0)
estado: aceptada
actualizado: 2026-11-13
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, ontologia, grafo, public-brain]
capa: interno
---

# ADR-001 — Ontología del grafo de conocimiento EUDI (Fase 0)

## Estado
aceptada

## Contexto

El corpus `conocimiento-eudi/` **ya es un proto-grafo**: cada ficha tiene front-matter (nodo) y los
`[[wikilinks]]` son aristas sin tipar. Queremos evolucionarlo hacia un grafo de conocimiento con
capacidades tipo "public brain": **semántica** (qué es cada cosa), **relaciones** tipadas,
**procedencia** (de qué norma/cláusula sale cada hecho), **validez** (qué está en vigor y qué fue
anulado) y **contexto** (cómo se conecta la norma con nuestro despliegue).

Restricciones: no romper el flujo actual (Markdown editable a mano), no comprometer todavía una
tecnología de grafo concreta, y que la primera fase aporte valor por sí sola (consistencia +
relaciones consultables) sin infraestructura nueva.

Esta es la **Fase 0** de la hoja de ruta (ver sección "Hoja de ruta"): tipar el front-matter. Las
fases 1-3 (emitir el grafo, GraphRAG, motor de conformidad) son ADRs posteriores.

## Decisión

1. **El Markdown es la fuente de verdad; el grafo es un artefacto generado** (build), nunca se edita
   el grafo a mano.
2. Se adopta una **ontología ligera** (abajo) y se **tipa el front-matter** de las fichas con
   `id`, `node_type`, `in_force`, `provenance` y `relations`.
3. La elección **RDF/OWL vs grafo de propiedades (Neo4j)** se **aplaza** a la Fase 1 (ADR futuro).
   La ontología de aquí es neutra respecto al store: se puede serializar a RDF (con ELI/PROV-O/SHACL)
   o a un property graph.
4. Se pilota primero en `10-normas/04-protocolos/` y en el tracker legal
   (`01-marco-legal/_tracker-eur-lex.md`) — el subgrafo de la pregunta de los grants de emisión.

### Convención de identificadores
- `id` = el **slug del fichero** (sin extensión). Estable; si se renombra un fichero, el `id` lo
  sigue. Ejemplo: `openid4vci`, `etsi-119-472-3-emision`.
- **Nodos virtuales de instrumento legal**: hasta que cada acto tenga ficha propia (Fase 1), se usan
  ids canónicos `reg-AAAA-NNNN` (p.ej. `reg-2024-2982`, `reg-2026-1731`) anclados en el tracker.
  En RDF cada uno mapeará a su **URI ELI** de EUR-Lex.
- Requisitos a nivel de cláusula: `<id-ficha>#<clausula>` (p.ej. `etsi-119-472-3-emision#gen-req-4.1-04`).

### Tipos de nodo (`node_type`)
| Tipo | Qué es | Ejemplos |
|---|---|---|
| `InstrumentoLegal` | eIDAS, actos de ejecución/delegados, enmiendas | `reg-2024-2982`, `reg-2026-1731` |
| `Estandar` | norma técnica (ETSI/ISO/IETF/OpenID) | `openid4vci`, `token-status-list` |
| `Perfil` | perfil que restringe otro estándar | `haip`, `etsi-119-472-3-emision` |
| `Requisito` | cláusula normativa con ID | `...#gen-req-4.1-04` |
| `Rol` | actor del ecosistema | wallet-provider, pid-provider, qtsp |
| `Artefacto` | credencial/certificado/atestación | wia, ka, wrpac, wrprc, pid |
| `Proceso` | flujo | emision, presentacion, revocacion |
| `Lista` | trusted list / LoTE / registro / índice | trusted-list, lote, `_tracker-eur-lex` |
| `Despliegue` | nuestro código/config (capa interna) | despliegue-pid-aead |
| `Concepto` | noción transversal | over-asking, device-binding |

### Tipos de arista (`relations[].tipo`)
Dirigidas, **salientes** del nodo que las declara (`{ tipo, destino }`). Vocabulario cerrado:

| Arista | Semántica | Dominio → Rango | Capacidad |
|---|---|---|---|
| `mandata` / `mandatado-por` | obliga a usar | InstrumentoLegal ↔ Estandar/Perfil | relación |
| `perfila` / `perfilado-por` | restringe/concreta | Perfil ↔ Estandar | relación |
| `usa` | depende de | Estandar → Estandar | relación |
| `define` | especifica | Estandar → Estandar/Concepto | relación |
| `referencia` | cita genérica (wikilink sin tipar aún) | cualquiera | relación |
| `anula` / `anulado-por` | deroga | Instrumento/Requisito ↔ Requisito | **validez** |
| `en-vigor-desde` / `en-vigor-hasta` | ventana temporal (valor = fecha) | Requisito/Instrumento | **validez** |
| `firma-con` | firma/sella con | Artefacto/Proceso → Artefacto(cert) | relación |
| `ancla-en` | confía vía | Artefacto/Rol → Lista | contexto |
| `interviene-en` | participa | Rol/Artefacto → Proceso | contexto |
| `implementa` / `incumplido-por` | conformidad | Despliegue ↔ Requisito | **conformidad** |

Regla: si no se puede tipar un wikilink con confianza, se deja como `referencia` (nunca se pierde la
arista; se refina después).

### Procedencia y validez (campos)
- `provenance: { instrumento, version, fecha_consulta }` por ficha; a nivel de cláusula, cada
  `requisitos[]` lleva su `id`, `en_vigor` y, si aplica, `anulado_por`.
- **Nada se borra**: un requisito derogado queda con `en_vigor: false` + `anulado_por`, no se elimina.
  Esto habilita responder "X estuvo en vigor hasta Y" en vez de dar por buena una norma caduca.

### Esquema de front-matter (añadido, no sustituye el actual)
```yaml
id: etsi-119-472-3-emision
node_type: Perfil
in_force: true
provenance: { instrumento: "ETSI TS 119 472-3", version: "V1.1.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: perfila, destino: openid4vci }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
requisitos:
  - { id: gen-req-4.1-04, en_vigor: true,  enunciado: "el provider soporta ≥1 grant" }
  - { id: gen-req-4.1-05, en_vigor: false, anulado_por: reg-2026-1731 }
```

## Alternativas consideradas (y por qué se descartaron)
- **Escribir el grafo a mano (Neo4j/Turtle) desde ya**: descartada — duplica la fuente de verdad y
  se desincroniza con las fichas; además obliga a decidir store antes de tiempo.
- **Elegir RDF o Neo4j ahora**: aplazada, no descartada — la ontología es neutra y la decisión de
  store se toma en Fase 1 con el piloto ya hecho. RDF+ELI+PROV-O+SHACL es la favorita por interop
  con data.europa.eu; Neo4j es la vía rápida de prototipo.
- **Seguir solo en prosa (status quo)**: descartada — no da consultas de validez/conformidad ni
  detección de inconsistencias, que es el valor diferencial frente a un RAG genérico.
- **Ontología exhaustiva (OWL completa) de entrada**: descartada — sobrecoste; se empieza con el
  vocabulario mínimo y se amplía cuando un caso lo pida.

## Consecuencias
- **Positivas**: el corpus queda consultable como grafo sin infraestructura; se pueden detectar
  aristas rotas y nodos huérfanos (validación de consistencia); la pregunta de los grants queda
  trazable de punta a punta; preparado para emitir RDF o cargar Neo4j en Fase 1.
- **Negativas / deuda asumida**: el front-matter crece y hay que mantener los `relations` a mano
  hasta que haya tooling; los `node_type`/aristas pueden necesitar refinamiento; los nodos de
  `Despliegue` viven en el workspace de código (`eudi-workspace`), no en este repo — en Fase 0 se
  referencian como ids, sin ficha aquí.
- **Revisar si cambia la norma/ARF**: nuevas enmiendas añaden aristas `anula`/`anulado-por`
  (no se reescribe el requisito viejo); nuevos roles/artefactos amplían los tipos de nodo.

## Hoja de ruta (contexto; cada fase = ADR propio)
- **Fase 0 (este ADR)**: tipar front-matter. Piloto en `04-protocolos/` + tracker, y
  **extendida (2026-11-13) a todas las familias de `10-normas/`**: 112 nodos tipados, 551
  aristas (las generadas en masa son `referencia` desde los wikilinks que resuelven, a refinar),
  0 rotas. Verificable con `_tooling/validate_graph.py`.
- **Fase 1**: script front-matter → grafo (RDF Turtle o carga Neo4j); elegir store.
  Prerrequisito **ya resuelto** (2026-11-13): se entrecomillaron los valores con dos puntos sin
  comillas en todo el corpus — `fuente: norma: …` (50 fichas) y `tema:`/`version_norma:` con colon
  embebido (6 fichas). Todo el front-matter del repo parsea como YAML (**133 válido, 0 inválido**);
  verificable con `_tooling/validate_graph.py`.
- **Fase 2**: GraphRAG — recuperación híbrida (vectorial + travesía) para el agente.
- **Fase 3**: motor de conformidad (SHACL/queries): `Despliegue` vs `Requisito`.

## Referencias
- Normas del subgrafo piloto: [[openid4vci]], [[haip]], [[etsi-119-472-3-emision]],
  [[openid4vp]], [[dcql]], [[siopv2-y-client-auth]], [[token-status-list]].
- Tracker legal (nodos de instrumento): [[_tracker-eur-lex]].
- Estándares externos de referencia para Fase 1: ELI (EUR-Lex), PROV-O (W3C), SHACL (W3C).

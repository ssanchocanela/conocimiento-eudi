---
tema: ADR-003 GraphRAG — recuperación híbrida para el agente (Fase 2)
estado: aceptada
actualizado: 2026-11-15
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, graphrag, rag, agente, recuperacion]
capa: interno
---

# ADR-003 — GraphRAG: recuperación híbrida para el agente (Fase 2)

## Estado
aceptada

## Contexto
La [Fase 1](adr-002-emision-grafo-rdf.md) emite el grafo a RDF/Turtle y lo consulta con SPARQL. La
Fase 2 debía **enchufar el grafo al agente** `eudi-normas` para que responda cruzando **texto** (qué
dice la ficha) con **grafo** (relaciones, validez, procedencia), y cite nodos y aristas.

Restricción dura del harness: el subagente `eudi-normas` solo tiene **Read, Grep, Glob** — no ejecuta
Python ni SPARQL, y no hay servicio de embeddings disponible en el entorno. Un GraphRAG "de libro"
(vector store + endpoint de grafo) no es viable aquí sin infraestructura nueva.

## Decisión
1. **Índice del grafo greppable, committeado**: el emisor produce, junto al `.ttl`, tres TSV en
   `graph/` — `nodes.tsv`, `edges.tsv`, `requisitos.tsv` — que el agente lee y filtra con Grep. Son
   artefactos **derivados** (regenerables) pero se **committean** (como un lockfile) para que el
   agente los consuma sin ejecutar nada.
2. **Recuperación híbrida**: la mitad "vector" se aproxima con **recuperación léxica** (dado el tamaño
   del corpus, ~130 fichas, Grep/solapamiento de términos basta); la mitad "grafo" añade travesía de
   aristas tipadas, validez (`en_vigor`/`in_force`/`anulado_por`) y procedencia (fuente/ELI).
3. **Protocolo en la definición del agente** (`.claude/agents/eudi-normas.md`, sección "Recuperación
   híbrida (GraphRAG)"): semilla → travesía → validez → procedencia → **citar nodos y aristas**.
4. **Recuperador runnable** `_tooling/graphrag.py` (solo stdlib): dado un texto, devuelve un paquete de
   contexto (semillas + relaciones tipadas + validez). Sirve de demostración y de base para un RAG
   standalone futuro.

## Alternativas consideradas (y por qué se descartaron)
- **Embeddings + vector store (RAG clásico)**: aplazado — no hay servicio de embeddings en el entorno
  y el corpus es pequeño; la recuperación léxica + grafo cubre el caso. Se retomará en un RAG
  standalone (fuera de Claude Code), reutilizando el mismo grafo.
- **Dar al agente un endpoint SPARQL / tool de grafo**: descartado — el subagente no puede ejecutar
  procesos; además ataría el agente a infraestructura. Los TSV + Grep son nativos de sus herramientas.
- **No committear el índice (regenerar al vuelo)**: descartado para el agente — no puede regenerarlo
  (no ejecuta Python). Se committea y se regenera en el flujo de quien edita las fichas.

## Consecuencias
- **Positivas**: el agente ya distingue "relacionado" de "mandata/perfila/anula", y **no presenta como
  vigente lo anulado** (validez explícita). Cita nodos+aristas. Funciona con Read/Grep, sin infra.
- **Negativas / deuda**: recuperación léxica (no semántica) — puede fallar en sinónimos; mitigable con
  buenos `tags`/`label`. El índice TSV puede quedar **desfasado** si se editan fichas y no se
  regenera: la ficha manda; conviene regenerar antes de commitear cambios de front-matter (idealmente
  un pre-commit hook, pendiente). Las aristas en masa siguen siendo `referencia` (refinamiento
  pendiente), lo que limita la precisión de la travesía.
- **Revisar si**: se monta el RAG standalone (→ añadir embeddings sobre el mismo grafo), o se refinan
  las aristas `referencia` (→ travesías más expresivas).

## Referencias
- Depende de: [[adr-001-ontologia-grafo-conocimiento]], [[adr-002-emision-grafo-rdf]].
- Tooling: `_tooling/emit_graph.py` (emite TSV+ttl), `_tooling/graphrag.py` (recuperador),
  `_tooling/query_graph.py` (SPARQL), `_tooling/validate_graph.py`.
- Agente: `.claude/agents/eudi-normas.md` (sección "Recuperación híbrida (GraphRAG)").
- Índice: `graph/nodes.tsv`, `graph/edges.tsv`, `graph/requisitos.tsv`.

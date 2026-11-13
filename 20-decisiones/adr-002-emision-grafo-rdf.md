---
tema: ADR-002 Emisión del grafo a RDF/Turtle (Fase 1)
estado: aceptada
actualizado: 2026-11-13
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, rdf, turtle, sparql, store]
capa: interno
---

# ADR-002 — Emisión del grafo a RDF/Turtle (Fase 1)

## Estado
aceptada

## Contexto
La [Fase 0](adr-001-ontologia-grafo-conocimiento.md) dejó todo `10-normas/` con front-matter tipado
(112 nodos, 551 aristas, YAML válido). La Fase 1 debía **emitir el grafo** a un formato consultable y
**decidir el store** (que el ADR-001 aplazaba). Restricciones del entorno: esta máquina **no tiene
Node de sistema y Docker se cuelga** (ver memoria del proyecto), así que levantar un servidor (Neo4j,
triplestore) es costoso; se busca algo que funcione **sin servidor** y que no comprometa la interop.

## Decisión
1. **Serializar el grafo a RDF/Turtle** (`graph/eudi-kg.ttl`) con `_tooling/emit_graph.py`, leyendo el
   front-matter. El Markdown sigue siendo la fuente de verdad; el `.ttl` es artefacto generado
   (gitignored, se regenera con un comando).
2. **Consultar con `rdflib` + SPARQL en local** (`_tooling/query_graph.py`), sin servidor.
3. **Store**: fichero RDF por ahora; la carga en un triplestore/endpoint (o Neo4j vía n10s) se decide
   más adelante, cuando haya un consumidor que lo pida (agente, UI). La ontología y el `.ttl` no
   cambian al migrar.
4. **Vocabularios**: IRIs propias bajo `https://w3id.org/eudi-kg/` (placeholder), con `owl:sameAs` a
   **ELI** de EUR-Lex para los instrumentos legales, `dcterms:source` para procedencia y
   `rdfs:label` para el título. Preparado para **SHACL** en la Fase 3.

### Mapeo (resumen; detalle en el emisor)
- nodo `kg:<id>` ·a· `o:<NodeType>`; arista `kg:<src> o:<tipo> kg:<dst>`.
- validez: `o:inForce` (bool) y requisitos como nodos `req:<id>__<clausula>` con `o:enVigor` /
  `o:anulado-por`.
- legislación: `kg:reg-AAAA-NNNN owl:sameAs <http://data.europa.eu/eli/...>`.

## Alternativas consideradas (y por qué se descartaron)
- **Neo4j / property graph ahora**: descartada de momento — requiere servidor y la máquina no lo pone
  fácil (sin Node, Docker se cuelga). RDF en fichero da el mismo valor para consultar sin esa fricción.
- **Triplestore con endpoint SPARQL (Fuseki, GraphDB)**: aplazada — útil cuando haya un consumidor
  multiusuario; hoy `rdflib` en local basta para validar y para GraphRAG de la Fase 2.
- **JSON-LD en vez de Turtle**: descartada como formato primario — Turtle es más legible para revisar a
  mano; JSON-LD se puede generar del mismo grafo si un consumidor web lo pide (`g.serialize(format=...)`).

## Consecuencias
- **Positivas**: grafo consultable con SPARQL sin infraestructura; la pregunta de los grants se resuelve
  por travesía (demostrado); interop vía ELI/PROV-O/RDF; base lista para SHACL (Fase 3) y para cargar en
  un triplestore sin reescribir nada.
- **Negativas / deuda**: `rdflib` en memoria no escala a millones de tripletas (irrelevante a esta
  escala: ~1k tripletas); las IRIs `w3id.org/eudi-kg` son placeholder y habría que registrarlas si el
  grafo se publica; las aristas en masa siguen siendo `o:referencia` (refinamiento pendiente, no bloquea).
- **Revisar si**: aparece un consumidor que necesite endpoint/multiusuario (→ triplestore), o se decide
  publicar el grafo (→ fijar el espacio de IRIs y alinear con vocabularios UE).

## Referencias
- Depende de: [[adr-001-ontologia-grafo-conocimiento]].
- Tooling: `_tooling/emit_graph.py`, `_tooling/query_graph.py`, `_tooling/validate_graph.py`.
- Salida: `graph/eudi-kg.ttl` (generada) + `graph/README.md`.

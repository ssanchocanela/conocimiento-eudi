# Grafo de conocimiento (artefacto generado)

El grafo RDF se **genera desde el front-matter** de `10-normas/` (fuente de verdad). No se edita a
mano. Ver decisiones: [`../20-decisiones/adr-001-ontologia-grafo-conocimiento.md`](../20-decisiones/adr-001-ontologia-grafo-conocimiento.md)
y [`../20-decisiones/adr-002-emision-grafo-rdf.md`](../20-decisiones/adr-002-emision-grafo-rdf.md).

Artefactos en `graph/`:
- `eudi-kg.ttl` — grafo RDF/Turtle (SPARQL con rdflib). **Gitignored** (build).
- `nodes.tsv`, `edges.tsv`, `requisitos.tsv`, `conformidad.tsv` — **índice greppable committeado** que
  consume el agente `eudi-normas` (Read/Grep) y el recuperador GraphRAG. Derivados, pero se committean
  como un lockfile; **regenerar al cambiar front-matter**.
- `shapes.ttl` — **shapes SHACL escritas a mano** (integridad del grafo + conformidad). Versionada,
  NO es build.

```bash
pip install pyyaml rdflib          # una vez (idealmente en un venv)
python3 _tooling/validate_graph.py # consistencia: aristas + vocabulario + YAML
python3 _tooling/emit_graph.py     # -> graph/eudi-kg.ttl + nodes/edges/requisitos.tsv
python3 _tooling/query_graph.py    # consultas SPARQL de demostración
python3 _tooling/graphrag.py "pre-auth code grant conformidad"   # recuperación híbrida (sin deps)
pip install pyshacl                 # para el motor de conformidad
python3 _tooling/conformance.py    # SHACL: integridad del grafo + conformidad (Despliegue vs Requisito)
```

## Estado actual (2026-11-15)
- ~122 nodos, 573 aristas, 5 requisitos, ~1072 tripletas.
- Tipos de nodo: Estandar · Perfil · InstrumentoLegal · Concepto · Lista · Proceso · Despliegue · Requisito.
- Backbone semántico añadido: `mandatado-por` 21 (qué acto incorpora cada estándar), `usa` 15,
  `perfila`/`perfilado-por` 9, `define`/`ancla-en`. El resto (`referencia`) son citas genéricas.
- Refinar más aristas: edita las propuestas y aplícalas con `_tooling/apply_edges.py propuestas.txt`
  (retipa `referencia` existentes o añade aristas tipadas, con validación de ids).

## Ejemplo: "¿es pre-auth-only conforme?" en SPARQL
```sparql
PREFIX o: <https://w3id.org/eudi-kg/onto#>
PREFIX kg: <https://w3id.org/eudi-kg/node/>
SELECT ?req ?enVigor ?anuladoPor WHERE {
  kg:etsi-119-472-3-emision o:tieneRequisito ?req .
  ?req o:enVigor ?enVigor .
  OPTIONAL { ?req o:anulado-por ?anuladoPor }
}
# gen-req-4.1-04 -> true ; gen-req-4.1-05 -> false (anulado-por kg:reg-2026-1731)
```

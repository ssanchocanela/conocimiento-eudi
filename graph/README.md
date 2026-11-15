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
- `explorer.html` — **explorador visual interactivo** (autocontenido, se genera con el resto).
  Ábrelo con doble clic (o `open graph/explorer.html`): grafo navegable con nodos coloreados por
  tipo, aristas tipadas en color (`referencia` en gris), buscador, filtros por tipo, toggle para
  ocultar `referencia`, y panel de ficha + relaciones al pulsar un nodo. Sin servidor.

```bash
pip install pyyaml rdflib          # una vez (idealmente en un venv)
python3 _tooling/validate_graph.py # consistencia: aristas + vocabulario + YAML
python3 _tooling/emit_graph.py     # -> graph/eudi-kg.ttl + nodes/edges/requisitos.tsv
python3 _tooling/query_graph.py    # consultas SPARQL de demostración
python3 _tooling/graphrag.py "pre-auth code grant conformidad"   # recuperación híbrida (sin deps)
pip install pyshacl                 # para el motor de conformidad
python3 _tooling/conformance.py    # SHACL: integridad del grafo + conformidad (Despliegue vs Requisito)
pip install matplotlib networkx     # para el render a imagen sin navegador
python3 _tooling/render_graph.py            # PNG agrupado por acto (graph/grafo-agrupado-por-acto.png)
python3 _tooling/render_graph.py --backbone --dpi 300 --out grafo.png   # solo backbone, alta res
```

Dos formas de obtener imagen: el botón **PNG** del `explorer.html` (en el navegador, máxima
resolución) o `_tooling/render_graph.py` (desde el terminal, sin navegador; `--backbone` oculta
`referencia` y los nodos sin acto, `--dpi` fija la resolución). Los PNG generados están gitignored.

## Automatización (mantener el índice fresco)

El grafo se **deriva** del front-matter, así que `graph/*.tsv` puede quedar desfasado si alguien edita
fichas y no regenera. Dos redes de seguridad:

- **Pre-commit hook** (`_tooling/hooks/pre-commit`): valida y regenera el índice en cada commit.
  Actívalo una vez:
  ```bash
  git config core.hooksPath _tooling/hooks
  # si pyyaml/rdflib no están en el python del sistema, apunta el hook a un venv:
  #   PYTHON=/ruta/al/venv/bin/python  (exportado o en tu entorno)
  ```
- **CI** (`.github/workflows/graph.yml`): en cada push/PR valida la consistencia y **falla si el índice
  committeado está desfasado** respecto a las fichas; además publica el informe de conformidad SHACL.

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

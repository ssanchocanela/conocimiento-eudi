# Conformidad (capa interna)

Nodos `Despliegue` y sus aristas `incumple`/`implementa` → `Requisito`, que el motor SHACL
(`_tooling/conformance.py`) contrasta contra los requisitos **en vigor** del grafo.

- `despliegue-cebsi.md` — **ejemplo manual** (los gaps de la sesión 1). Hoy se mantiene a mano.
- El **extractor automático** (código→grafo) que generará estas fichas desde el repo de código está
  **diseñado** en [`../20-decisiones/adr-005-extractor-codigo-a-grafo.md`](../20-decisiones/adr-005-extractor-codigo-a-grafo.md)
  (pendiente de implementar cuando haya acceso a `eudi-workspace`).

**Contrato**: una ficha `despliegue-<env>.md` con bloque `conformidad:` (requisito · estado · nota).
Nada más aguas abajo cambia: `emit_graph.py` escanea `conformidad/**` y el resto del pipeline sigue.
Los `requisito` ids (`<ficha>__<clausula>`, catálogo en `graph/requisitos.tsv`) son el vocabulario
compartido con el repo de código.

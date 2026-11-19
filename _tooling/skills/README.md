# Skills del corpus EUDI

Procedimientos **con nombre y contrato** que ejecutan el agente `eudi-normas` (y cualquier otro
consumidor del brain). Cada skill define: **entrada → qué hace → salida → reglas de cita**. No son
prosa libre: son el paso reproducible que convierte una pregunta en una respuesta citada.

| Skill | Para qué | Herramienta que envuelve |
|---|---|---|
| [`recuperar-contexto`](recuperar-contexto.md) | Dada una consulta, traer el paquete de contexto (semillas + relaciones + validez + bloque citar). **Paso 1 obligatorio de toda respuesta.** | `_tooling/graphrag.py` |
| [`aplicar-politicas`](aplicar-politicas.md) | Pasar el contexto por las puertas (evidencia·validez·autoridad·confianza·coste) → veredicto + etiquetas. **Paso 2 obligatorio antes de responder.** | `_tooling/politicas.py` |
| [`validar-artefacto`](validar-artefacto.md) | Dado un artefacto (JWT, mdoc, SD-JWT VC, perfil de cert, config issuer/verifier…), producir un checklist de conformidad ✅/❌/❓ con veredicto. | `recuperar-contexto` + `aplicar-politicas` + `conformance.py` |

Flujo: **`recuperar-contexto` → `aplicar-politicas` → responder**.
Principio: la máquina recupera, estructura y aplica puertas; el agente razona y cita; el humano verifica lo legal.
El Markdown de las fichas es la fuente de verdad; el grafo/índice se deriva (`emit_graph.py`).

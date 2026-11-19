# Skills del corpus EUDI

Procedimientos **con nombre y contrato** que ejecutan el agente `eudi-normas` (y cualquier otro
consumidor del brain). Cada skill define: **entrada → qué hace → salida → reglas de cita**. No son
prosa libre: son el paso reproducible que convierte una pregunta en una respuesta citada.

| Skill | Para qué | Herramienta que envuelve |
|---|---|---|
| [`ensamblar-contexto`](ensamblar-contexto.md) | **Punto de entrada**: dada una situación (intención+rol+paso+dominio), ensambla el *Context Product* (contexto + puertas + exposición por rol + presupuesto + caché). Contiene a los dos siguientes. | `_tooling/contexto.py` |
| [`recuperar-contexto`](recuperar-contexto.md) | Dada una consulta, traer el paquete de contexto (semillas + relaciones + validez + bloque citar). **Paso 1** del ensamblado. | `_tooling/graphrag.py` |
| [`aplicar-politicas`](aplicar-politicas.md) | Pasar el contexto por las puertas (evidencia·validez·autoridad·confianza·coste) → veredicto + etiquetas. **Paso 2** del ensamblado. | `_tooling/politicas.py` |
| [`validar-artefacto`](validar-artefacto.md) | Dado un artefacto (JWT, mdoc, SD-JWT VC, perfil de cert, config issuer/verifier…), producir un checklist de conformidad ✅/❌/❓ con veredicto. | `ensamblar-contexto` + `conformance.py` |

Flujo: **`ensamblar-contexto(situación)` → responder** (contiene recuperar + puertas), o en detalle `recuperar-contexto` → `aplicar-politicas` → responder.
Principio: la máquina recupera, estructura, filtra por rol, mide y aplica puertas; el agente razona y cita; el humano verifica lo legal.
El Markdown de las fichas es la fuente de verdad; el grafo/índice se deriva (`emit_graph.py`).

---
tema: ADR-006 Servicio de recuperación + skills con nombre (Fase 1 del brain)
estado: aceptada
actualizado: 2026-11-18
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, graphrag, skills, agente, recuperacion, brain]
capa: interno
---

# ADR-006 — Servicio de recuperación + skills con nombre

## Estado
aceptada

## Contexto
Situar el corpus en la arquitectura de referencia "Public Brain" dejó claro que el activo está en las
capas de **Conocimiento** y **Confianza** (hechas), y que la primera fase para que "los agentes
decidan" es **Recuperación gobernada**: convertir lo que ya existe —`graphrag.py` y el protocolo del
agente `eudi-normas`— en (a) un **servicio de recuperación** con interfaz estable y (b) **skills con
nombre y contrato**, en vez de un script-atajo y procedimientos en prosa.

Punto de partida real (no se construye de cero):
- `_tooling/graphrag.py` ya hace recuperación híbrida (léxico + travesía del grafo) y cubre todo el
  grafo (las rutas de `nodes.tsv` son relativas a `10-normas/` y usan `../` cuando salen).
- `.claude/agents/eudi-normas.md` ya tiene protocolo de recuperación, tres niveles de autoridad y
  modo validación — pero diluidos en prosa, con graphrag como "atajo" opcional.
- Restricción vigente (ver [ADR-003](adr-003-graphrag.md)): el subagente solo tiene **Read/Grep/Glob**,
  no ejecuta Python. El índice greppable committeado sigue siendo la vía del subagente.

## Decisión
1. **`graphrag.py` pasa a servicio con contrato estable.** Nueva salida `--json`
   (`seeds[] · relations[] · requisitos[] · citar[] · empty/hint`) consumible por programa/agente,
   junto a la salida markdown legible. Se añade un **bloque `citar:`** ya montado (ficha·fuente/ELI·
   validez) y un **`hint` de vacío** (reformular / remitir a fuente oficial, no inventar). La lógica de
   recuperación se factoriza en `retrieve()` para que markdown y JSON compartan el mismo paquete.
2. **Skills con nombre en `_tooling/skills/`**, cada uno con contrato entrada→acción→salida→citas:
   - `recuperar-contexto` — envuelve el servicio; **paso 1 obligatorio** de toda respuesta.
   - `validar-artefacto` — el modo validación (checklist ✅/❌/❓ + veredicto), apoyado en
     `recuperar-contexto` y, para nodos `Despliegue`, en `conformance.py`.
3. **El agente llama al skill siempre, no como atajo.** `eudi-normas.md` recablea su paso 1 a
   `recuperar-contexto` y enlaza ambos skills. Dualidad explícita: el subagente lo ejecuta **a mano**
   (protocolo Grep, por su restricción de herramientas); quien puede correr Python usa `graphrag.py --json`.
4. **Criterio de cierre de fase**: un set de **preguntas-oro** (`golden/preguntas-oro.md`) que el
   agente debe responder citando nodo+arista+versión, más una validación de artefacto de ejemplo.

## Consecuencias
- **+** Interfaz estable: el mismo paquete de contexto sirve al subagente, al Project y a un futuro
  orquestador (Fase 3) sin reescribir la recuperación.
- **+** Lo tácito (modo validación) queda explícito, versionado y testeable.
- **−** Dos caminos (automatizado / a mano) que deben mantenerse equivalentes; el skill lo documenta.
- **Fuera de alcance** (fases siguientes): puertas/políticas/coste (Fase 2), Context Engine e
  intención/situación (Fase 3), wrapper MCP para el Project (puente a Fase 4).

## Alternativas descartadas
- **Skills nativos de Claude Code** (`.claude/skills` / slash-commands) en vez de `_tooling/skills/*.md`:
  más acoplado al harness; se prefiere Markdown portable (fuente de verdad) que sirve al agente y al
  Project por igual. Se puede añadir encima más adelante sin rehacer esto.
- **Embeddings / vector store**: misma razón que en ADR-003 — no hay servicio disponible y el corpus
  (~150 fichas) se recupera bien por léxico + grafo.

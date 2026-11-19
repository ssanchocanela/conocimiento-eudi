---
tema: ADR-007 Puertas y políticas ejecutables (Fase 2 del brain)
estado: aceptada
actualizado: 2026-11-19
responsable: (por asignar)
tags: [decision, arquitectura, brain, politicas, puertas, gobernanza, autoridad, confianza, agente]
capa: interno
---

# ADR-007 — Puertas y políticas ejecutables

## Estado
aceptada

## Contexto
Con la [Fase 1](adr-006-servicio-recuperacion-y-skills.md) el agente ya **recupera y cita** desde un
servicio con contrato. La Fase 2 del brain ("Public Brain") es **gobierno antes de la inferencia**:
poner un filtro delante de cada respuesta —nivel de autoridad, validez, confianza y coste— que haga la
decisión del agente **gobernable y defendible**. El agente `eudi-normas` ya tenía estas reglas, pero
**en prosa**: no eran ni versionables ni comprobables.

Señales disponibles (exploradas antes de decidir):
- **`in_force` de nodo es `true` en los 156 nodos** → inútil como señal de validez. La validez real
  está a **nivel de cláusula** en `requisitos.tsv` (`en_vigor`, `anulado_por`).
- **No hay campo de "nivel de autoridad"** en el front-matter; `estado` (borrador/revisado/curado) es
  madurez de la ficha, no autoridad (el Reglamento eIDAS2 está `estado: borrador`). El nivel se debe
  **derivar** de `provenance` + `node_type` + aristas `mandatado-por`.
- El entorno no garantiza pyyaml; el tooling de recuperación es **stdlib** (ver ADR-006).

## Decisión
1. **Política ejecutable versionada** en `politicas/`:
   - `politicas.json` — la política **enforced** (umbrales, marcadores de derivación de autoridad,
     puertas). JSON por ser config stdlib-parseable (no pyyaml) y **fuente única** de lo exigible.
   - `README.md` — el porqué y la tabla de puertas (humano + aplicación a mano del subagente).
2. **Motor de puertas** `_tooling/politicas.py` (stdlib), que **compone sobre graphrag**: recupera el
   paquete de contexto y lo pasa por cinco puertas → veredicto (`OK` / `OK_CON_MARCAS` / `RECHAZAR`),
   nivel de **confianza** (ALTA/MEDIA/BAJA, derivado), **autoridad por semilla** y **etiquetas
   obligatorias** para la respuesta. Markdown y `--json`.
3. **Derivación de autoridad** declarada en la política: `vinculante` (Reglamento/IA), `tecnico-mandado`
   (estándar con arista `mandatado-por` a un acto), `tecnico` (estándar sin mandato conocido),
   `operativo` (ARF), `borrador`, `exploratorio` (ZKP TS4/13/14 por id). Un claim de exigibilidad legal
   exige `mandatado-por`; sin él, "técnico, no vinculante por sí solo".
4. **Flujo del agente**: `recuperar-contexto → aplicar-politicas → responder`, con el skill
   `aplicar-politicas` como **paso 2 obligatorio**. El subagente (solo Read/Grep/Glob) aplica las
   puertas a mano con la tabla del README; quien puede ejecutar Python usa `politicas.py --json`.

## Alcance y límites (honesto)
- **Puertas + políticas**: construidas y exigibles hoy sobre el paquete de contexto.
- **Control de coste**: aquí es **declaración + topes de amplitud de recuperación** (`max_k`,
  `max_hops`). El **medidor en tiempo real** por consulta/dominio pertenece al **Context Engine
  (Fase 3)**: no hay runtime que sirva consultas con contador todavía.
- **Confianza** es **derivada por reglas** (mezcla de autoridad + validez), no un score ML.
- No sustituye el juicio humano para obligaciones legales (campo `humano_requerido`).

## Consecuencias
- **+** Las reglas del agente pasan de prosa a **artefacto auditable y testeable**; cada respuesta
  lleva confianza + avisos de validez/autoridad trazables.
- **+** La política se ajusta editando un JSON, sin tocar código.
- **−** La derivación de autoridad depende de marcadores de texto en `provenance`; si una ficha nueva
  usa otra redacción, hay que revisar el marcador (documentado en el README de políticas).
- **Fuera de alcance**: Context Engine, intención/situación, CRO (Fase 3); identidad/delegación y
  consumo en proceso real (Fase 4).

## Alternativas descartadas
- **Añadir un campo `autoridad` al front-matter de cada ficha**: más explícito pero exige re-tocar ~150
  fichas y mantenerlo a mano; se prefiere derivarlo y, si hace falta, promover el campo más adelante.
- **YAML para la política**: requeriría pyyaml, que el entorno no garantiza; JSON cumple igual.

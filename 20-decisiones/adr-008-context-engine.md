---
tema: ADR-008 Context Engine — ensamblado por situación, rol, presupuesto y caché (Fase 3)
estado: aceptada
actualizado: 2026-11-19
responsable: (por asignar)
tags: [decision, arquitectura, brain, context-engine, situacion, cache, presupuesto, rol, orquestacion]
capa: interno
---

# ADR-008 — Context Engine (Fase 3)

## Estado
aceptada

## Contexto
Con la [Fase 1](adr-006-servicio-recuperacion-y-skills.md) el brain recupera y cita, y con la
[Fase 2](adr-007-puertas-y-politicas.md) pone puertas antes de responder. La Fase 3 es el
**orquestador**: dada una **situación** (quién pregunta, qué, en qué paso), ensambla el contexto
gobernado componiendo lo anterior, lo **cachea** y lo **sirve empaquetado** como *Context Product*.
Aquí aterriza también el **medidor de coste** que se difirió en Fase 2.

Decisiones de alcance tomadas con el usuario antes de picar código:
- **Forma del motor**: orquestador **sin servidor** (librería + CLI + JSON, stdlib). El servicio HTTP
  es Fase 4, cuando haya consumidor real.
- **Medidor de coste**: **proxy de recuperación + estimación de tokens**, con topes por dominio/rol.
  Sin euros ni coste del LLM (fuera del tooling).
- **Exposición por rol**: **incluida ahora** (qué ve cada rol). La identidad criptográfica es Fase 4;
  el rol es una etiqueta de entrada.

## Decisión
1. **`_tooling/contexto.py`** (stdlib) — motor transporte-agnóstico con `ensamblar(situación)` que
   compone: enrutar intención → `graphrag.retrieve` → filtrar por rol → `politicas.evaluar_paquete` →
   medir presupuesto → cachear. Markdown y `--json`.
   - `politicas.py` se refactoriza para exponer `evaluar_paquete(pkg, …)`, de modo que el motor
     **recupera una sola vez** (no dos).
2. **Situación** = `{ intencion, rol?, paso? (id de nodo Proceso/CasoDeUso), dominio?, restricciones? }`.
3. **Enrutado de intención por reglas** (sin LLM): relación / validez / procedencia / validación /
   general → elige `k`/`hops`; el `paso` sesga la consulta.
4. **Exposición por rol** declarada en `politicas.json` (`exposicion`): filtra semillas por prefijo de
   ruta y `node_type`. Ej.: `copiloto-ciudadano` no ve `Despliegue` ni `../conformidad/` / `../30-interno/`.
5. **Presupuesto** declarado en `politicas.json` (`presupuesto`, tokens aprox): tope por rol/dominio;
   si se excede, el motor **recorta** la semilla más débil hasta entrar y lo marca.
6. **Caché** local en `.cache/contexto/` (gitignored), key = `hash(situación) + versión_corpus`
   (hash de `nodes/edges/requisitos.tsv`). **"Optimiza, no define"**: mismo producto que en frío; se
   invalida al cambiar el corpus.
7. **Skill `ensamblar-contexto`** como punto de entrada (contiene `recuperar-contexto` +
   `aplicar-politicas`); el agente queda `ensamblar-contexto(situación) → responder`. El subagente lo
   hace a mano (recuperar → filtrar por rol → políticas).

## Alcance y límites (honesto)
- **Se construye y prueba ahora**: el motor componible, la situación, el enrutado, el filtro por rol,
  el medidor-proxy y la caché.
- **Queda listo pero inerte hasta Fase 4**: la caché y el medidor **solo ahorran con un proceso
  persistente o un consumidor real** (servidor). En el subagente de un turno son correctos pero no lucen.
- **Proxy de tokens imperfecto**: estima por tamaño de fichas semilla; varias semillas que apuntan a la
  misma ficha grande (p. ej. `_tracker-eur-lex.md`) inflan la cuenta y pueden recortar de más. Es un
  proxy a propósito; el medidor real por tenant es Fase 4.
- **Enrutado por reglas**, no clasificación fina; el propio agente LLM puede además declarar intención.
- **Fuera de alcance**: servicio HTTP, identidad/delegación criptográfica, consumo en proceso real
  (BPMN) — todo Fase 4.

## Consecuencias
- **+** Un único punto de entrada gobernado: contexto + puertas + exposición + presupuesto + caché en
  un paquete, reutilizable por el subagente, el Project y un futuro servidor sin reescribir nada.
- **+** Exposición y presupuesto se ajustan editando `politicas.json`, sin tocar código.
- **−** Dos caminos (automatizado / a mano) a mantener equivalentes; el skill lo documenta.

## Alternativas descartadas
- **Servicio HTTP ya**: más infra/deps para un consumidor inexistente; el núcleo es el mismo y se
  envuelve en Fase 4.
- **Solo proxy de recuperación (sin tokens)**: menos visibilidad del coste del prompt; se eligió añadir
  la estimación de tokens.
- **Dejar la exposición para Fase 4**: se prefiere gobernar ya qué ve cada rol, aunque la identidad sea
  todavía una etiqueta.

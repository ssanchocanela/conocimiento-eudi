---
tema: ADR-009 Servicio, identidad y proceso — el brain punta a punta (Fase 4)
estado: implementada
actualizado: 2026-11-20
responsable: (por asignar)
tags: [decision, arquitectura, brain, fase-4, mcp, identidad, tenant, cuotas, callback, proceso, servicio]
capa: interno
---

# ADR-009 — Servicio, identidad y proceso (Fase 4)

## Estado
implementada · Fase 4 cerrada en `_tooling/` (stdlib): `servidor_mcp.py` (transporte MCP),
`identidad.py` (consumidor→Principal), `contador.py` (contador+cuotas por tenant) y `proceso.py`
(callback). Preguntas-oro **19-22** pasan sobre el corpus/servidor reales. Pendiente **Fase 4b**:
servidor de red HTTP con auth por petición; identidad EUDI real sigue siendo costura.

## Contexto
Con las Fases 1-3 el brain es una **librería gobernada** stdlib: `ensamblar(situación)` compone
recuperación ([ADR-006](adr-006-servicio-recuperacion-y-skills.md)), puertas
([ADR-007](adr-007-puertas-y-politicas.md)) y orquestación por situación/rol/presupuesto/caché
([ADR-008](adr-008-context-engine.md)) → un *Context Product*. Hoy la consumen (a) el subagente
`eudi-normas` a mano y (b) el Project de claude.ai leyendo la fuente. La Fase 4 la hace **servible punta
a punta**: un **servicio** que cualquier cliente llama, con **identidad del consumidor → rol/tenant**,
**contabilidad por tenant** y un **contrato de enganche a proceso**. Aterriza aquí el medidor por tenant
que el ADR-008 dejó como proxy por llamada.

Decisiones de alcance tomadas con el usuario antes de picar código:
- **Forma del servicio**: **MCP server (stdlib)**. El brain ya sirve a Claude; se expone como
  herramientas MCP sobre JSON-RPC/stdio. Sin framework, sin dependencias. El servidor **de red** (HTTP)
  es un paso posterior (**Fase 4b**) sobre el mismo núcleo.
- **Identidad**: **token/mTLS → rol**, con **costura pluggable** para identidad EUDI después. El motor
  nunca ve credenciales: recibe un `Principal{tenant, rol}` ya resuelto.
- **Proceso**: **parámetro `paso` + callback agnóstico**. Ningún acoplamiento a un motor BPMN concreto.

## Decisión
1. **Transporte — `_tooling/servidor_mcp.py`** (stdlib): bucle **JSON-RPC 2.0 sobre stdio** (MCP) con
   solo `json` + `sys.stdin/stdout`. Expone los skills como **tools**: `ensamblar_contexto`,
   `recuperar_contexto`, `aplicar_politicas`, `validar_artefacto`. Cada llamada → `contexto.ensamblar(...)`
   → devuelve el **Context Product**. El servidor se arranca con una **config de consumidor** (tenant/rol
   por defecto): en stdio la confianza es **por lanzamiento**.
2. **Identidad — `_tooling/identidad.py`** (stdlib): `Principal = {tenant, rol, scopes}` y
   `autenticar(cred, modo) → Principal`. Backends:
   - `estatico` — token en `politicas/consumidores.json` (gitignored; se versiona `*.sample`). **Por defecto.**
   - `mtls` — CN del certificado → tenant. **Costura, no implementada.**
   - `eudi` — el consumidor **presenta una credencial verificable + cadena de delegación** que se
     comprueba. **Costura (el "dogfooding"), no implementada.**
   El motor recibe un `Principal` resuelto, **nunca la credencial**: cambiar de token a EUDI no toca
   `contexto.py`.
3. **Medidor por tenant — `_tooling/contador.py`** (stdlib): libro **append-only**
   `.cache/contador/<tenant>.jsonl` → `{ts, tenant, rol, situacion_hash, tokens_estimados, veredicto,
   recortado}`. **Cuotas** declaradas en `politicas.json` (`cuotas`: tokens/día o llamadas/día por
   tenant); el motor comprueba cuota **antes** de servir y rechaza con veredicto `CUOTA_EXCEDIDA` al
   excederla. Sigue siendo **proxy de tokens**, no euros.
4. **Proceso / callback — contrato + `_tooling/proceso.py` fino**: `situación.callback_url?` → tras
   ensamblar, **POST** del Context Product con `urllib.request` (best-effort). **Contrato de service task**:
   entrada `{intencion, rol, paso, dominio, callback_url?}` → salida Context Product (síncrono) o callback
   (asíncrono). Se entrega **contrato + ejemplo**, no un conector de motor.
5. **Gobierno**: identidad, cuotas y exposición se ajustan editando `politicas.json` /
   `consumidores.json`, **sin tocar código**. Preguntas-oro **19-22** como criterio de cierre.

## Alcance y límites (honesto)
- **Se construye**: servidor MCP stdlib, identidad con backend token + costuras mTLS/EUDI, contador +
  cuotas por tenant, contrato de callback.
- **MCP-sobre-stdio ≠ servicio de red**: la confianza es **por lanzamiento** del servidor. Un servidor de
  red multi-tenant (HTTP, mTLS/token **por petición**) es **Fase 4b**; la costura de identidad y el
  contador lo dejan *drop-in*.
- **Identidad EUDI**: es **costura**, no implementación. Presentar+verificar una VC y una cadena de
  delegación = usar la wallet para gobernar el brain = **proyecto propio**.
- **Coste**: proxy de tokens **por tenant**, no dinero ni coste del LLM. La facturación real es infra aparte.
- **Callback**: HTTP stdlib best-effort, **sin reintentos ni cola** (eso sería un broker).

## Consecuencias
- **+** Un mismo núcleo sirve a Claude (MCP hoy), a un proceso (callback) y a un futuro servidor de red
  (4b) **sin reescribir**.
- **+** Dos regímenes de confianza cubiertos por una sola costura de identidad: *por lanzamiento* (stdio)
  y *por petición* (HTTP futuro).
- **−** Esos dos regímenes hay que documentarlos bien para no confundir "autenticado" en stdio con
  autenticación de red real.
- **−** Un tercer camino (MCP) a mantener equivalente al automatizado/a-mano ya existentes.

## Alternativas descartadas
- **HTTP de red ya**: más infra/deps para un consumidor de red aún inexistente; el núcleo es el mismo y
  se envuelve en 4b.
- **Conector BPMN concreto** (Camunda/Flowable): ata el diseño a un motor; se prefiere el contrato
  agnóstico `paso` + callback.
- **Facturación en euros**: fuera del tooling; el medidor-proxy por tenant es lo gobernable aquí.
- **Implementar identidad EUDI en Fase 4**: desplaza el foco a un subproyecto de verificación de
  credenciales; se deja como costura lista para enchufar.

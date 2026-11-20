---
tema: ADR-010 Servidor de red HTTP — el brain como servicio multi-tenant (Fase 4b)
estado: aceptada
actualizado: 2026-11-20
responsable: (por asignar)
tags: [decision, arquitectura, brain, fase-4b, http, servicio, identidad, tenant, auth, red]
capa: interno
---

# ADR-010 — Servidor de red HTTP (Fase 4b)

## Estado
aceptada. Cierra lo que [ADR-009](adr-009-servicio-identidad-proceso.md) dejó anunciado como **Fase
4b**: el mismo núcleo gobernado, servido por **red** con **autenticación por petición**.

## Contexto
La Fase 4 ([ADR-009](adr-009-servicio-identidad-proceso.md)) hizo el brain **servible** como MCP sobre
**stdio**: un servidor, **un** principal **por lanzamiento** (la confianza la da quien arranca el
proceso). Eso sirve a un cliente local (Claude), no a varios consumidores de red. La Fase 4b añade un
**servidor HTTP multi-tenant**: muchos clientes, cada petición con su **propia** identidad. El ADR-009
ya dejó las costuras listas: `identidad.autenticar()` resuelve credencial→`Principal` y `contador`
mide/limita por tenant; solo faltaba el transporte de red y mover la resolución de identidad de
**por lanzamiento** a **por petición**.

## Decisión
1. **Transporte — `_tooling/servidor_http.py`** (stdlib, `http.server.ThreadingHTTPServer`): sin
   framework ni dependencias.
   - `POST /rpc` — cuerpo = **un** mensaje **JSON-RPC 2.0**; se delega en `servidor_mcp.handle(msg)`
     (mismo dispatch de tools que stdio: `ensamblar_contexto`, `recuperar_contexto`,
     `aplicar_politicas`, `validar_artefacto`). **Mismo contrato**, dos transportes.
   - `GET /salud` — sondeo de vida, **sin auth** (no toca el corpus ni revela nada).
2. **Auth por petición**: cabecera `Authorization: Bearer <token>` → `identidad.autenticar(token,
   modo="estatico")` → `Principal{tenant, rol}`. **Fail-closed**: sin cabecera o token inválido →
   **401**, no se sirve, no se filtra qué parte falló. El token viaja en **cabecera, nunca en la URL**.
3. **Identidad por petición sin tocar el motor** — costura `contextvar` en `servidor_mcp.py`:
   `principal_actual()` consulta primero un `ContextVar`; el servidor HTTP lo **fija por petición** con
   el principal autenticado y lo **resetea** al terminar. El Context Engine (`contexto.py`) sigue
   identidad-agnóstico; stdio sigue resolviendo por lanzamiento (env) cuando el `ContextVar` está vacío.
4. **Reúso de cuota y exposición**: `ensamblar_contexto` ya pasa por `_servir_con_cuota` (contador por
   tenant) y por la exposición/presupuesto del rol. Al venir el principal de la petición, **cuota por
   tenant y filtrado por rol salen gratis** en HTTP, sin código nuevo.
5. **Gobierno sin tocar código**: tokens→tenant/rol en `consumidores.json`, cuotas en `politicas.json`.
   Host/puerto por entorno (`BRAIN_HTTP_HOST`/`BRAIN_HTTP_PORT`). Preguntas-oro **23-25** como cierre.

## Alcance y límites (honesto)
- **`http.server` no es un servidor de producción**: hilos por conexión, sin límites de carga finos. Para
  exponerlo de verdad hace falta **TLS** y robustez de un **proxy inverso** (nginx/Caddy) o un WSGI/ASGI
  por delante. Aquí se entrega el **núcleo correcto y gobernado**, no el borde endurecido.
- **Sin TLS en el proceso**: el token va en claro sobre HTTP; **TLS lo termina el proxy**. Por eso el
  bind por defecto es **`127.0.0.1`** (local), no `0.0.0.0`.
- **mTLS por petición**: sigue siendo **costura** (`identidad.autenticar(modo="mtls")` no implementado);
  con terminación TLS en proxy, el CN llegaría por cabecera de confianza. No se finge aquí.
- **Identidad EUDI**: costura, como en ADR-009 (presentar+verificar VC = proyecto propio).
- **Un mensaje por petición** (sin batching JSON-RPC): simplicidad; el batching es un añadido fino.
- **Coste**: el contador sigue siendo **proxy de tokens por tenant**, no euros.

## Consecuencias
- **+** Un mismo núcleo y un mismo contrato de tools sirven a Claude (MCP/stdio) **y** a consumidores de
  red (HTTP), con los **dos regímenes de confianza** (por lanzamiento / por petición) sobre **una** costura
  de identidad.
- **+** Cuota por tenant y exposición por rol funcionan en HTTP sin lógica nueva: el borde solo resuelve
  identidad y delega.
- **−** Hay que dejar **muy claro** que "autenticado" aquí es token sobre HTTP tras un proxy TLS, no una
  malla mTLS; el `contextvar` es estado por petición que exige disciplina (fijar/resetear) para no
  filtrar principal entre hilos.
- **−** Un transporte más que mantener equivalente a stdio (los dos comparten `handle()`, que mitiga).

## Alternativas descartadas
- **Framework (Flask/FastAPI)**: dependencias y un runtime más para lo que `http.server` + `handle()`
  resuelven; se mantiene la regla stdlib-puro.
- **Rutas REST por tool** (`POST /ensamblar_contexto`, …): más superficie y divergencia del contrato MCP;
  se prefiere **un** `/rpc` JSON-RPC que reutiliza el dispatch. Añadir REST encima sería trivial si hace
  falta.
- **Auth por lanzamiento también en HTTP**: rompería el multi-tenant (un proceso por consumidor); la
  identidad **por petición** es justo lo que aporta la Fase 4b.
- **TLS/mTLS dentro del proceso**: gestión de certificados y terminación es trabajo de proxy; meterla en
  el tooling stdlib lo volvería frágil y menos honesto.

# Herramientas (`_tooling/`)

Todo Python, dependencias abiertas (pip), sin binarios externos ni Node. El **Markdown es la fuente
de verdad**; grafo, índice, explorador, PNG y shapes son derivados regenerables.

| Script | Qué hace | Deps |
|---|---|---|
| `validate_graph.py` | Valida consistencia: aristas (destino existe, tipo en vocabulario), YAML del front-matter y refs de conformidad. Exit 1 si falla. | — (YAML opc.) |
| `emit_graph.py` | Front-matter → `graph/`: `eudi-kg.ttl` (RDF), índice `*.tsv`, y `explorer.html` (visual). | pyyaml, rdflib |
| `query_graph.py` | Consultas SPARQL de demostración sobre el grafo. | rdflib |
| `graphrag.py` | **Servicio de recuperación** híbrida (léxico + travesía) → paquete de contexto (semillas, relaciones, validez, bloque `citar:`). `--json` = contrato estable para programa/agente. | — (stdlib) |
| `politicas.py` | **Puertas antes de la inferencia**: evalúa el paquete de contexto (evidencia·validez·autoridad·confianza·coste) → veredicto + etiquetas. Política en [`../politicas/`](../politicas/README.md). `--json` para programa/agente. | — (stdlib) |
| `contexto.py` | **Context Engine (Fase 3)**: `ensamblar(situación)` compone graphrag+politicas y añade enrutado de intención, filtrado por rol, medidor de coste y caché → *Context Product*. `--json`. | — (stdlib) |
| `servidor_mcp.py` | **Servidor MCP (Fase 4, transporte)**: expone los skills como tools MCP (JSON-RPC/stdio) sobre `contexto.ensamblar`. Resuelve el principal por lanzamiento vía `identidad.py` (`BRAIN_TOKEN`/`BRAIN_TENANT`/`BRAIN_ROL`), fail-closed. `--selftest` para el roundtrip. Cablea cuota por tenant (`contador.py`) y callback de proceso (`proceso.py`, arg `callback_url`). Ver [ADR-009](../20-decisiones/adr-009-servicio-identidad-proceso.md). | — (stdlib) |
| `identidad.py` | **Identidad del consumidor (Fase 4)**: resuelve credencial → `Principal{tenant,rol,scopes}`. Backend `estatico` (token en `politicas/consumidores.json`, gitignored; se versiona `.sample`); backend `eudi` → `eudi_vp.py` (ADR-011); `mtls` sigue siendo costura. El motor nunca ve la credencial. | — (stdlib) |
| `eudi_vp.py` | **Costura de identidad EUDI (ADR-011)**: verifica una presentación **SD-JWT VC** (+ cadena de **mandato** mandante→mandatario, TS 119 471/472) → `Principal`. Reales en stdlib: parseo, anclaje de *disclosures* en `_sd`, validez temporal, **trust-list** (`politicas/trust_eudi.json`, gitignored; `.sample` versionado) y cadena de mandato. La **firma** es un **hook** (`registrar_verificador_firma`; por defecto no verificada → `firma_verificada=false`; `exigir_firma`/`BRAIN_EUDI_EXIGIR_FIRMA` → fail-closed). Hook de firma real en `eudi_firma.py`. Incluye emisor de demo y `--demo`. | — (stdlib) |
| `eudi_firma.py` | **Verificador de firma ES256 (ADR-012)**: ECDSA **P-256** en **Python puro** (solo `hashlib`+enteros, sin dependencias). `verificar_jws_es256(jwt, jwk_pub)`; `activar(trust)` enchufa el hook de `eudi_vp` leyendo `issuers[iss].clave` (JWK). `firmar_es256`/`generar_claves` solo para demo/pruebas. En producción: `activar()` + `exigir_firma=True`. Solo ES256 (sin EdDSA/ES384, sin cadena X.509, sin key-binding). `--selftest`/`--genclaves`. | — (stdlib) |
| `contador.py` | **Contador por tenant (Fase 4)**: contabilidad + cuotas diarias (UTC) en la capa de servicio. Libro append-only `.cache/contador/<tenant>.jsonl`; cuotas (`llamadas_dia`/`tokens_dia`) en `politicas.json` (`cuotas`). El servidor verifica antes de servir y registra después → `CUOTA_EXCEDIDA` al exceder. Proxy, no euros. | — (stdlib) |
| `proceso.py` | **Enganche a proceso (Fase 4)**: contrato de service task `{intencion,rol,paso,dominio,callback_url?}`. Con `callback_url` hace **POST** best-effort del mismo Context Product síncrono (sin mutarlo, solo http/https, sin reintentos). `--receptor` levanta un receptor de prueba. Ver [ADR-009](../20-decisiones/adr-009-servicio-identidad-proceso.md). | — (stdlib) |
| `servidor_http.py` | **Servidor de red HTTP (Fase 4b)**: el mismo núcleo con auth **por petición**. `POST /rpc` (JSON-RPC, reutiliza `servidor_mcp.handle`) con `Authorization: Bearer <token>` → `identidad.autenticar` → `Principal` fijado por petición (costura `contextvar`); sin/mal token → **401 fail-closed**. `GET /` sirve la **consola web** (`consola.html`), `GET /salud` sin auth. Cuota por tenant y exposición por rol salen gratis. Bind 127.0.0.1 (sin TLS: tras proxy). `--selftest`. Ver [ADR-010](../20-decisiones/adr-010-servidor-de-red-http.md). | — (stdlib) |
| `consola.html` | **Consola web del brain** (SPA, sin dependencias): la sirve `servidor_http.py` en `GET /`. Escribes una intención, eliges rol/token, y ves el **Context Product en vivo** (vía `POST /rpc`): veredicto de puertas, confianza, semillas con autoridad/validez (cláusulas anuladas en rojo), semillas ocultadas por rol, barra de presupuesto, tenant/cuota y JSON crudo. Navega la **capa gobernada** que el `graph/explorer.html` (grafo) no cubre. | — (navegador) |
| `skills/` | Procedimientos con nombre y contrato (`ensamblar-contexto`, `recuperar-contexto`, `aplicar-politicas`, `validar-artefacto`) que ejecuta el agente. Ver [`skills/README.md`](skills/README.md). | — |
| `conformance.py` | Motor SHACL: integridad del grafo + conformidad (Despliegue vs Requisito). | pyshacl, rdflib |
| `apply_edges.py` | Aplica aristas tipadas propuestas al front-matter (retipa/añade, con validación). | — (stdlib) |
| `render_graph.py` | PNG del grafo agrupado por acto, alta resolución, sin navegador. | matplotlib, networkx |
| `watch_norms.py` | **Watcher #2**: detecta y LISTA qué fichas podrían estar desactualizadas (IETF automático vía datatracker; EUR-Lex/ETSI/ISO/OpenID como checklist manual con URL). No toca nada. | pyyaml |
| `hooks/pre-commit` | Valida y regenera el índice en cada commit (activar: `git config core.hooksPath _tooling/hooks`). | — |

Instalar todo de una vez (en un venv):
```bash
python3 -m venv .venv && .venv/bin/pip install pyyaml rdflib pyshacl matplotlib networkx
```

## El watcher (#2) en una línea
```bash
.venv/bin/python _tooling/watch_norms.py            # IETF en vivo + checklist manual
.venv/bin/python _tooling/watch_norms.py --offline  # solo checklist (sin red)
.venv/bin/python _tooling/watch_norms.py --json      # salida para CI
```
Salida: `⚠` posible versión nueva (RFC obsoleto / draft con revisión mayor o ya RFC), `❓` a comprobar
manual (con URL), `✅` al día. **Es una lista de revisión: un humano verifica y actualiza la ficha.**
Modelo semi-automático a propósito: la máquina detecta, el humano confirma (es normativa legal).

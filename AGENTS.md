# AGENTS.md — guía para agentes (Codex, Claude, orquestadores)

Punto de entrada para cualquier agente que trabaje sobre este repo. Convención `AGENTS.md`
(equivalente a `CLAUDE.md`). Para el **diseño** del agente de consulta/validación ver
[`AGENTE.md`](AGENTE.md); para la taxonomía del corpus, el [`README.md`](README.md).

## Qué es este repo

Dos cosas en uno:

1. **Corpus de conocimiento EUDI** (Markdown = fuente de verdad): normas técnicas, de confianza y
   legales de la EUDI Wallet + conocimiento operativo del equipo. Taxonomía en `10-normas/`,
   `20-decisiones/` (ADRs), `30-interno/` (crudo, **no publicable**), `40-curado/` (publicable).
2. **Public Brain**: tooling que convierte ese corpus en **contexto gobernado** para un agente —
   recuperación + puertas (políticas) + exposición por rol + presupuesto + servicio HTTP/MCP.
   Todo en `_tooling/` (ver [`_tooling/README.md`](_tooling/README.md)).

**Regla de oro para el agente:** no respondas de memoria. **Recupera contexto, pásalo por las
puertas y cita fuente + versión.** Si el veredicto es `RECHAZA`, no inventes.

## Arranque rápido (el núcleo es stdlib puro — SIN pip)

Python 3.11+ (probado en 3.14). El núcleo del brain no necesita dependencias:

```bash
# Servicio HTTP: consola web + API JSON-RPC (auth por petición)
python3 _tooling/servidor_http.py          # http://127.0.0.1:8899/  (consola en GET /, POST /rpc, GET /salud)

# Context Engine por CLI (sin servidor)
python3 _tooling/contexto.py "grants de emisión y su vigencia" --json

# Comprobaciones de que todo responde
python3 _tooling/servidor_http.py --selftest   # arranca, llama por HTTP real y para
python3 _tooling/servidor_mcp.py  --selftest   # roundtrip MCP (stdio)
python3 _tooling/eudi_firma.py    --selftest   # ECDSA P-256 en Python puro
```

Llamada a la API con credencial (tokens demo en `politicas/consumidores.sample.json`):

```bash
curl -s -X POST http://127.0.0.1:8899/rpc \
  -H "Authorization: Bearer demo-dev-0000" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"ensamblar_contexto","arguments":{"intencion":"grants de emisión y su vigencia"}}}'
```

Sin token o token inválido → **401 fail-closed**. Cambia el token (`demo-ciudadano-0000`) y verás
cómo el mismo texto devuelve menos semillas y oculta nodos según el rol.

## El flujo gobernado (contrato estable)

Punto de entrada: **`ensamblar_contexto(situación)`** → devuelve un **Context Product** con esta forma:

```
situacion, intencion_detectada, parametros{k,hops},
contexto{seeds, relations, requisitos, citar},
puertas{veredicto, confianza, autoridad_por_semilla, etiquetas},
exposicion{rol, semillas_ocultadas},
presupuesto{estimado, tope, dentro, recortado},
cache{hit, version_corpus, key},
tenant            # lo añade la capa de servicio
```

- **veredicto**: `OK` · `OK_CON_MARCAS` · `RECHAZA` · `CUOTA_EXCEDIDA`. **confianza**: `ALTA`/`MEDIA`/`BAJA`.
- **autoridad** por semilla (derivada, no hay campo): `vinculante` · `tecnico-mandado` · `tecnico` ·
  `operativo` · `borrador` · `exploratorio`.
- **validez** a nivel de cláusula (`graph/requisitos.tsv`): cláusulas anuladas se marcan y se cita
  `anulado_por`; nunca presentarlas como vigentes.
- **exposición por rol**: cada rol solo ve ciertos tipos/rutas; lo demás se recupera y se **oculta**
  (declarado en `semillas_ocultadas`, auditable).

Las cuatro tools (sobre `contexto.ensamblar`): `ensamblar_contexto`, `recuperar_contexto`,
`aplicar_politicas`, `validar_artefacto`. Los **skills** (procedimientos con contrato) están en
`_tooling/skills/` para quien ejecuta a mano (Read/Grep/Glob) en vez de Python.

## Indexación (para Codex)

Hay **dos caminos**. Elige según lo que necesite el brain corporativo.

### Camino A — reutilizar el índice gobernado (recomendado)

**No construyas un índice nuevo.** El brain ya tiene recuperación gobernada (léxico + travesía de grafo)
sobre un índice versionado. Codex solo **llama** al contrato:

- Por servicio: `POST /rpc` a `ensamblar_contexto` (o `recuperar_contexto`), o `python3 _tooling/contexto.py "<intención>" --json`.
- Qué devuelve: semillas + relaciones + validez por cláusula + puertas + `citar`. Úsalo y **cita fuente+versión**.

El "índice" son 3 TSV versionados + las fichas, y se regeneran desde el Markdown:
- `graph/nodes.tsv` — `id · node_type · in_force · provenance_o_eli · ruta · label`
- `graph/edges.tsv` — `src · tipo · dst` (tipos: `mandata` · `mandatado-por` · `perfila` · `perfilado-por` · `usa` · `ancla-en` · `referencia`)
- `graph/requisitos.tsv` — `ficha · clausula · en_vigor · anulado_por · enunciado` (validez a nivel cláusula)
- Regenerar tras editar fichas: `python3 _tooling/emit_graph.py` (necesita `pyyaml`, `rdflib`).

### Camino B — índice vectorial / RAG propio (solo si el stack corporativo lo exige)

Si Codex **debe** cargar esto en su propio vector store, sigue estas reglas (si no, usa el Camino A):

1. **Indexa fichas, NO los PDFs.** La verdad curada son los `.md` bajo `10-normas/` y `40-curado/`. Los
   originales (SharePoint / `fuentes-brain-eudi/`) son materia prima; indéxalos aparte y con **menor
   autoridad** (solo para verificar citas o full-text de respaldo), nunca por encima de la ficha.
2. **Respeta las capas. Indexa** `10-normas/`, `40-curado/` y, si quieres el porqué, `20-decisiones/`.
   **Excluye** `30-interno/`, `00-extraccion-companero/`, `_bundle-claude-project/` (crudo/no publicable).
3. **Chunking por concepto.** Un fichero = un tema. Trocea por encabezado (`##`) y **adjunta el
   front-matter a cada chunk** como metadatos filtrables: `id`, `node_type`, `estado`, `version_norma`,
   `fuente`, `in_force`, `tags`, `actualizado`, `provenance`.
4. **Validez a nivel cláusula (crítico).** Lleva `en_vigor` y `anulado_por` de `graph/requisitos.tsv` al
   metadato del chunk. **Nunca** devuelvas una cláusula `en_vigor=false` como vigente; cita `anulado_por`.
5. **Relaciones del grafo.** Carga `graph/edges.tsv` como aristas para travesía/rerank y para exigir que
   un claim **vinculante** tenga arista `mandatado-por` a un `InstrumentoLegal`.
6. **Conserva la cita.** Cada chunk guarda `fuente` + `version_norma`. Para el original, enlaza vía
   `fuentes-brain-eudi/MANIFIESTO.tsv` (columnas `ficha_principal`/`otras_fichas`): de ficha → fichero fuente.
7. **Autoridad derivada.** Deriva el tier (`vinculante` · `tecnico-mandado` · `tecnico` · `operativo` ·
   `borrador` · `exploratorio`) de `provenance` + `node_type` + aristas `mandatado-por`, con los marcadores
   de `politicas/politicas.json`. No hay campo de autoridad en el front-matter.
8. **Mantén las puertas.** Aunque la recuperación sea tuya, pasa los resultados por las puertas
   (evidencia · validez · autoridad · confianza · coste) de `politicas.py` **antes de responder**, y
   aplica la exposición por rol. Un índice sin puertas no es este brain.
9. **Re-indexa** cuando cambie una ficha o se destile una fuente nueva. El Markdown es la fuente de
   verdad; todo lo demás (TSV, TTL, vectores) es derivado.

**Vocabularios** (para facetas/filtros): `node_type` ∈ {Estandar, InstrumentoLegal, Perfil, Concepto,
Lista, CasoDeUso, Proceso, Despliegue}; `estado` ∈ {borrador, revisado, curado}.

> Regla de oro para ambos caminos: la respuesta sale **con** su etiqueta de confianza/validez y su cita;
> si el veredicto es `RECHAZA`, no se responde de memoria.

## Mapa de piezas (`_tooling/`)

| Pieza | Qué hace | Deps |
|---|---|---|
| `contexto.py` | **Context Engine**: intención→recupera→filtra por rol→puertas→presupuesto→caché. | stdlib |
| `graphrag.py` | Recuperación híbrida (léxico + travesía) → semillas + relaciones + validez. | stdlib |
| `politicas.py` | Puertas antes de la inferencia (evidencia·validez·autoridad·confianza·coste). | stdlib |
| `servidor_mcp.py` | Servidor **MCP** (JSON-RPC/stdio), 4 tools. Principal por lanzamiento. | stdlib |
| `servidor_http.py` | Servidor **HTTP** (Fase 4b): auth **por petición** (Bearer), sirve la consola. | stdlib |
| `consola.html` | Consola web (SPA): navega el Context Product en vivo. La sirve `servidor_http.py`. | navegador |
| `identidad.py` | Credencial → `Principal{tenant,rol,scopes}`. Backend token; costura EUDI/mTLS. | stdlib |
| `eudi_vp.py` | Verifica presentación **SD-JWT VC** + cadena de **mandato** (TS 119 471/472) → Principal. | stdlib |
| `eudi_firma.py` | **ECDSA P-256 en Python puro** (sin dependencias); cierra el hook de firma de `eudi_vp`. | stdlib |
| `contador.py` | Contabilidad + cuotas diarias por tenant → `CUOTA_EXCEDIDA`. | stdlib |
| `proceso.py` | Callback de proceso: POST best-effort del Context Product (arg `callback_url`). | stdlib |
| `emit_graph.py` · `render_graph.py` · `conformance.py` · `query_graph.py` | Grafo: TTL/índice/`explorer.html`, PNG, SHACL, SPARQL. | **pip** (pyyaml, rdflib, pyshacl, matplotlib, networkx) |
| `watch_norms.py` | Watcher: lista fichas posiblemente desactualizadas (IETF auto + checklist manual). | pyyaml |

El **grafo visual** (`graph/explorer.html`) es derivado; sírvelo en vivo con
`python3 -m http.server` desde `graph/` para que el JS corra (no abrir como `file://`).

Instalar el lado-grafo (opcional):

```bash
python3 -m venv .venv && .venv/bin/pip install pyyaml rdflib pyshacl matplotlib networkx
```

## Configuración y secretos (importante)

- **Nunca** commitees configuración real con claves. Solo se versionan los `.sample`:
  - `politicas/consumidores.json` ← copia de `consumidores.sample.json` (tokens→tenant/rol).
  - `politicas/trust_eudi.json` ← copia de `trust_eudi.sample.json` (trust-list EUDI, claves JWK).
  Ambos reales están en `.gitignore`. Si no existen, el servicio cae al `.sample` (modo demo).
- `.cache/` (ledgers + caché) y `.venv/` son regenerables y están gitignored. No migrar.
- `30-interno/` y `_bundle-claude-project/*.md` (salvo `INSTRUCCIONES-PROJECT.md`) son **internos**,
  no publicables; respétalo.

## Convenciones del repo

- **Markdown versionado = fuente de verdad.** Grafo, índices, TTL, PNG y shapes son **derivados
  regenerables** (nunca editar a mano; regenerar con `emit_graph.py`).
- **Un tema por fichero**, nombre en kebab-case, **front-matter obligatorio** (`tema`, `fuente`,
  `version_norma`, `estado`, `actualizado`, `responsable`, `tags`).
- **Decisiones de arquitectura** → un ADR en `20-decisiones/` (con el *por qué* y lo descartado).
- **Dos capas**: lo crudo/no verificado va a `30-interno/` (`estado: borrador`); al revisarse pasa a
  `40-curado/` (`estado: curado`). El agente externo solo indexa `40-curado/` + `10-normas/`.
- **Fail-closed en todo**: token/credencial/firma inválidos → rechazar, nunca privilegiar.

## Qué NO hacer (agente)

- No responder de memoria ni saltarse las puertas: `ensamblar_contexto` primero, luego responder.
- No presentar como vigente una cláusula con `en_vigor=false`; citar `anulado_por`.
- No exponer semillas ocultadas por el rol del consumidor.
- No sustituir el juicio humano en obligaciones legales concretas (ver `humano_requerido`).

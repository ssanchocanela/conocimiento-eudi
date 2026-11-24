# Políticas ejecutables — puertas antes de la inferencia

La capa que hace la decisión del agente **gobernable y defendible**: antes de emitir una respuesta, el
contexto recuperado pasa por **puertas** que comprueban evidencia, validez, autoridad, confianza y
coste. Formaliza —de forma **auditable y versionada**— las reglas que el agente `eudi-normas` ya
aplicaba en prosa. Es la Fase 2 del brain (ver [`../20-decisiones/adr-007-puertas-y-politicas.md`](../20-decisiones/adr-007-puertas-y-politicas.md)).

## Ficheros

- **[`politicas.json`](politicas.json)** — la política **enforced** (umbrales, derivación de autoridad,
  puertas). Es config, por eso JSON (stdlib, sin pyyaml): lo lee `_tooling/politicas.py`. **Fuente única**
  de lo que se hace cumplir; editar aquí cambia el comportamiento de la puerta.
- Este README — el **porqué** y cómo se aplica (humano + agente).

## Las puertas

| Puerta | Qué comprueba | Al fallar |
|---|---|---|
| **evidencia** | ¿hay ≥1 ficha recuperada? | **rechaza**: declara que no está en el corpus, remite a fuente oficial |
| **validez** | ¿hay requisitos `en_vigor=false` en el contexto? (nivel cláusula, `requisitos.tsv`) | **marca**: no presentar como vigente; citar `anulado_por` |
| **autoridad** | nivel de cada fuente (vinculante / técnico-mandado / técnico / operativo / borrador / exploratorio) | **marca**: si solo borrador → exploratorio; un claim vinculante exige arista `mandatado-por` |
| **confianza** | mezcla de autoridad + validez → ALTA / MEDIA / BAJA | etiqueta la respuesta |
| **coste** | topes de amplitud de recuperación (`max_k`, `max_hops`) | recorta y avisa |

> **Derivación de autoridad** (no hay campo en el front-matter): se deriva de `provenance` + `node_type`
> + aristas `mandatado-por`, con los marcadores declarados en `politicas.json`. `in_force` de nodo **no**
> se usa (hoy es `true` en todos); la validez vive a nivel de cláusula en `requisitos.tsv`.

## Cómo se aplica

- **Automatizado** (quien ejecuta Python): `python3 _tooling/politicas.py "<consulta>" --json` corre
  `graphrag` y evalúa las puertas → **veredicto** (por puerta + global + etiqueta de confianza + etiquetas
  obligatorias).
- **A mano** (subagente `eudi-normas`, solo Read/Grep/Glob): aplica el skill
  [`aplicar-politicas`](../_tooling/skills/aplicar-politicas.md) siguiendo esta tabla sobre el contexto
  que recuperó.

## Secciones añadidas en Fase 3

`politicas.json` también declara, para el Context Engine (`_tooling/contexto.py`, ver
[ADR-008](../20-decisiones/adr-008-context-engine.md)):

- **`exposicion`** — qué puede ver cada **rol** (filtro por prefijo de ruta y `node_type`). Ej.:
  `copiloto-ciudadano` no ve `Despliegue` ni `../conformidad/` / `../30-interno/`.
- **`presupuesto`** — topes de coste (tokens aprox) por rol/dominio que el motor hace cumplir recortando.

## Alcance (honesto)

- **Puertas + políticas + exposición por rol**: construidas y exigibles hoy.
- **Control de coste**: en Fase 2 era declaración; en Fase 3 el motor lo **mide y recorta** por llamada
  (proxy de tokens); en Fase 4 el **contador por tenant** (`contador.py`) añade **contabilidad + cuotas
  diarias** (`cuotas` en este JSON) exigidas en la capa de servicio → `CUOTA_EXCEDIDA`. Sigue siendo
  proxy, no euros.
- **Fase 4 (cerrada)**: servicio **MCP** (`servidor_mcp.py`), **identidad** consumidor→rol/tenant
  (`identidad.py` + `consumidores.json`), **contador + cuotas** por tenant y **callback** de proceso
  (`proceso.py`, arg `callback_url`) — **hechos** (preguntas-oro 19-22). Ver [`../20-decisiones/adr-009-servicio-identidad-proceso.md`](../20-decisiones/adr-009-servicio-identidad-proceso.md).
- **Fase 4b (hecha)**: servidor de red **HTTP** (`servidor_http.py`) con **auth por petición**
  (`Authorization: Bearer` → `Principal`, 401 fail-closed) sobre el mismo núcleo; cuota por tenant y
  exposición por rol salen gratis (preguntas-oro 23-25). Sin TLS en el proceso (tras proxy inverso);
  mTLS sigue siendo costura. Ver [`../20-decisiones/adr-010-servidor-de-red-http.md`](../20-decisiones/adr-010-servidor-de-red-http.md).
- **Identidad EUDI (hecha, ADR-011)**: backend `eudi` (`eudi_vp.py`) que verifica una presentación
  **SD-JWT VC** + **cadena de mandato** (`mandatado-por`, TS 119 471/472) → `Principal`. La trust-list
  EUDI y los mapeos `vct_rol`/`poder_rol` van en `trust_eudi.json` (gitignored; `.sample` versionado).
  Verificación real salvo la **firma** (hook; por defecto no verificada, `exigir_firma` para fail-closed).
  Preguntas-oro 26-29. Ver [`../20-decisiones/adr-011-costura-identidad-eudi.md`](../20-decisiones/adr-011-costura-identidad-eudi.md).
- **Verificador de firma ES256 (hecho, ADR-012)**: `eudi_firma.py` implementa **ECDSA P-256 en Python
  puro** (sin dependencias) y cierra el hook de firma: `activar(trust)` + `exigir_firma=True` → el
  `Principal` solo si la firma del issuer confiable valida (`firma_verificada=true`). La clave pública del
  issuer va en `trust_eudi.json` (`issuers[iss].clave`, JWK). Solo ES256. Preguntas-oro 30-31. Ver
  [`../20-decisiones/adr-012-verificador-firma-es256.md`](../20-decisiones/adr-012-verificador-firma-es256.md).
- No sustituye el juicio humano para obligaciones legales concretas (ver `humano_requerido`).

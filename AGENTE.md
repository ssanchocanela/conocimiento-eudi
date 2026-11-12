---
tema: Diseño del agente de consulta y validación + ruta de migración
estado: revisado
actualizado: 2026-11-12
tags: [agente, rag, arquitectura]
capa: interno
---

# Agente EUDI — consulta, explicación y validación

Objetivo: un agente al que poder **preguntar** ("¿qué dice el implementing act sobre X?"),
que **explique** ("por qué firmamos cada credencial con su propio cert") y que **valide
implementaciones** ("revisa esta config de issuer contra los requisitos de la norma").

Estrategia **híbrida** elegida: arrancar dentro de Claude (rápido, poca infra) con el corpus
diseñado para migrar a un RAG standalone sin rehacer nada.

## Fase 1 — Claude Project (ya, días)

- **Fuente**: esta carpeta `conocimiento-eudi/` (markdown versionado).
- **Montaje**: crear un Claude Project y adjuntar/sincronizar `10-normas/`, `20-decisiones/`,
  `40-curado/` (+ `30-interno/` solo para la variante interna del equipo).
- **Instrucciones del Project** (system prompt) — borrador en `instrucciones-agente.md` (crear):
  - Responde solo desde el corpus; si no está, dilo — no inventes artículos de normas.
  - Cita siempre fuente y versión (`version_norma` del front-matter).
  - Para validación: contrasta la entrada del usuario contra las fichas/ADRs y señala
    desviaciones, con referencia a la norma concreta.
  - Distingue "lo que dice la norma" de "lo que hacemos nosotros" (campo de las fichas).
- **Dos agentes / dos capas**:
  - *Interno* (equipo): indexa todo, incluido `30-interno/`.
  - *Externo* (partners/auditores): indexa solo `40-curado/` + `10-normas/`.
- **Límite**: para PDFs largos de normas, Claude Project resume bien pero no da cita literal
  por página tan fiable como un RAG con chunks. Para eso → Fase 2.

## Fase 2 — RAG standalone (cuando el corpus crezca / haga falta cita literal)

Pipeline típico, encaja en vuestro stack (Docker, Spring/Angular ya presentes):

```
PDFs normas + markdown corpus
      │  ingest + chunking (respeta front-matter como metadatos)
      ▼
  embeddings  ──▶  vector DB (pgvector / Qdrant / Weaviate)
      │                     │  filtros por metadatos: capa, version_norma, tags
      ▼                     ▼
   consulta  ──▶  retriever  ──▶  LLM (Claude API)  ──▶  respuesta con citas
```

- **Reutiliza el front-matter** de cada fichero como metadatos del chunk → permite filtrar
  "solo capa curada", "solo ARF 1.4", etc. Por eso el front-matter es obligatorio desde ya.
- **Separación de capas** = un filtro de metadatos (`capa: curado`) o dos colecciones. El
  agente externo nunca ve `interno`.
- **Validación de implementaciones** como herramienta: el agente recibe una config (JSON/YAML
  de issuer/verifier) y, con los requisitos recuperados del RAG, produce un checklist de
  conformidad. Semilla perfecta: los `cebsi-MDOC_*-content.json`, seeds y configs del proyecto.
- Modelo: Claude API (ver skill `claude-api` para ids/precios vigentes).

## Qué NO cambia al migrar

El corpus (`conocimiento-eudi/`) es el activo. Fase 1 y Fase 2 son solo dos formas de
consultarlo. Por eso invertimos en **estructura + front-matter + curado**, no en el agente.

## Siguientes pasos concretos

1. Llenar corpus mínimo: 5-8 fichas de `10-normas` (ARF, eIDAS2, mdoc, SD-JWT VC, OpenID4VCI/VP,
   trust/status list) + ingesta de HANDOFF existentes (ver `INGESTA-material-existente.md`).
2. ✅ Redactado el system prompt → [`instrucciones-agente.md`](instrucciones-agente.md) (reglas de
   grounding, modo validación, variantes interno/externo, banco de pruebas).
3. Crear el Claude Project interno y probar con 10 preguntas reales del día a día.
4. Cuando el volumen lo pida, levantar el RAG (Fase 2) reutilizando el mismo corpus.

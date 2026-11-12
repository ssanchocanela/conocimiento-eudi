# Base de conocimiento EUDI — Normas técnicas y de confianza

Repositorio de conocimiento sobre las **normas técnicas, estándares, actos de ejecución
y confianza (trust)** de la EUDI Wallet, más el **conocimiento operativo y tácito** del
equipo. Diseñado para alimentar un **agente de consulta y validación** (hoy en Claude,
mañana en un RAG standalone — ver [`AGENTE.md`](AGENTE.md)).

> Estado: **arranque**. Prioridad #1 = extraer el conocimiento del compañero que se va
> (ver [`00-extraccion-companero/`](00-extraccion-companero/)). El corpus de normas se
> construye en paralelo y de forma incremental.

## Principios de diseño

0. **Concepto global primero, proyecto como ejemplo.** El eje de la base es la **norma/concepto
   de la EUDI Wallet** (modelo de confianza, status lists, firma mdoc, OpenID4VCI/VP, POR/PDI
   como patrón…), reutilizable en cualquier proyecto o despliegue. La experiencia concreta
   (CEBSI, FNMT, EUDIPLO…) **no es el tema**: entra como *ejemplo, evidencia o gotcha* dentro
   de la ficha de concepto. Una ficha nunca se titula por un proyecto; se titula por el concepto,
   y cita los proyectos como "así se vio en la práctica". `10-normas/` y `40-curado/` son
   **agnósticos de proyecto**; lo específico de un despliegue vive en `30-interno/` (crudo) o
   como ejemplo acotado.
1. **Markdown versionado = fuente de verdad.** Independiente de la tecnología del agente.
   Todo (normas resumidas, fichas, decisiones, transcripciones) vive en texto plano.
2. **Migración sin rehacer.** La estructura sirve igual para un Claude Project que para un
   RAG con vector DB. Un documento = un tema acotado + metadatos en cabecera (front-matter).
3. **Dos capas de acceso** (equipo + externos):
   - `30-interno/` → crudo, borradores, notas internas, brain-dumps sin pulir. **No se publica.**
   - `40-curado/` → fichas revisadas, listas para que las consulten externos/partners/auditores.
   El agente externo solo indexa `40-curado/` + `10-normas/`.
4. **Cada fichero lleva front-matter** (ver plantillas) con: `tema`, `fuente`, `version_norma`,
   `estado` (borrador/revisado/curado), `actualizado`, `responsable`, `tags`. Esto es lo que
   luego usa el RAG para filtrar citas y el agente para saber qué es autoritativo.

## Estructura

| Carpeta | Qué contiene | Capa |
|---|---|---|
| [`00-extraccion-companero/`](00-extraccion-companero/) | Kit para vaciar el conocimiento del compañero: temario, guion de entrevista, plantillas, brain-dump. **Urgente.** | interno |
| [`10-normas/`](10-normas/) | Corpus de estándares: ARF, eIDAS2 + implementing acts, ISO mdoc, SD-JWT VC, OpenID4VCI/VP, ETSI, trust model. Resúmenes + enlaces a fuentes oficiales. | curado |
| [`20-decisiones/`](20-decisiones/) | ADRs: decisiones de arquitectura del proyecto y su *por qué* (qué norma, qué opción, qué se descartó). | interno→curado |
| [`30-interno/`](30-interno/) | Capa cruda: transcripciones sin pulir, brain-dumps, notas. No publicable. | interno |
| [`40-curado/`](40-curado/) | Fichas revisadas y publicables. Lo que indexa el agente externo. | curado |

- [`AGENTE.md`](AGENTE.md) — diseño del agente de consulta/validación y ruta de migración.
- [`INGESTA-material-existente.md`](INGESTA-material-existente.md) — mapa de los HANDOFF/INTEROP/VALIDACION ya existentes en el proyecto hacia esta taxonomía.

## Flujo de trabajo

```
compañero  ──(sesión)──▶  brain-dump (30-interno)  ──(curado)──▶  ficha (40-curado)
norma PDF  ──(resumen)──▶ 10-normas (resumen + enlace a fuente oficial + versión)
decisión   ──────────────▶ 20-decisiones (ADR)
                                   │
                                   ▼
                        Agente (Claude Project / RAG)
                     consulta · explica · valida implementaciones
```

## Cómo contribuir (regla de oro)

- Un tema por fichero. Nombre descriptivo en kebab-case.
- Siempre rellena el front-matter.
- Si es conocimiento del compañero sin verificar → va a `30-interno/` con `estado: borrador`.
- Cuando alguien lo revisa y lo da por bueno → se mueve/copia a `40-curado/` con `estado: curado`.
- Nunca borres la fuente cruda: la trazabilidad "de dónde salió esto" vale oro en auditoría.

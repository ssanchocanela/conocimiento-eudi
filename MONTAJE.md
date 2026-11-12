---
tema: Cómo montar y usar el agente EUDI
estado: revisado
fuente: proyecto
actualizado: 2026-11-12
responsable: (por asignar)
tags: [montaje, agente, claude-project, subagente]
capa: interno
---

# Montaje del agente EUDI

Hay dos formas de usar el agente sobre el corpus `conocimiento-eudi/`. El system prompt común está
en [`instrucciones-agente.md`](instrucciones-agente.md).

## Opción A — Subagente de Claude Code (listo, funciona aquí)

Ya está creado en `.claude/agents/eudi-normas.md`. Lee el corpus del repo con Grep/Glob/Read, así
que **siempre responde sobre la última versión de las fichas** (no hay que resubir nada al curar).

Uso:
- En Claude Code, pídelo por su nombre: *"pregunta al agente eudi-normas: ¿qué versión de TS 119 612
  es la vinculante?"*, o deja que se use solo para preguntas de normas EUDI.
- Ideal para el **equipo** trabajando en el repo (ve también `30-interno/`).

> Nota: si acabas de crear el fichero del subagente, puede que Claude Code necesite recargar la
> sesión para detectarlo. Si no aparece, reinicia la sesión/CLI.

## Opción B — Claude Project en claude.ai (para compartir con el equipo/externos)

Un Claude Project se crea desde la web (no se puede automatizar desde aquí). Pasos:

1. En claude.ai → **Projects** → **Create project**. Nombre: p.ej. "Normas EUDI".
2. **Instrucciones del proyecto**: pega el bloque PROMPT de [`instrucciones-agente.md`](instrucciones-agente.md)
   (desde "Eres un asistente experto..." hasta "## (fin del prompt)").
3. **Conocimiento (Project knowledge)**: sube los ficheros empaquetados de
   [`_bundle-claude-project/`](_bundle-claude-project/) según la variante:
   - **Agente interno (equipo)**: sube `01-marco-legal.md`, `02-arf.md`, `03-estandares.md`,
     `04-equipo-interno.md`.
   - **Agente externo (partners/auditores)**: sube `01-marco-legal.md`, `02-arf.md`,
     `03-estandares.md`, `04-curado-publicable.md`, y añade al prompt la línea de la variante
     externa (no revelar hosts/credenciales/incidencias internas). *(Hoy la capa curada está casi
     vacía; crecerá al curar fichas con el compañero.)*
4. **Prueba** con el banco de pruebas del final de `instrucciones-agente.md`.

Alternativa: `_bundle-claude-project/corpus-eudi.zip` tiene el corpus completo por si prefieres
subir los ficheros originales uno a uno o transferirlo a otro sitio.

### Mantenimiento de los bundles

Los bundles son una **foto** del corpus; hay que regenerarlos cuando cambien las fichas. Desde
`conocimiento-eudi/`:

```bash
bash _bundle-claude-project/regenerar.sh
```

(ver el script más abajo). El subagente de la Opción A no necesita esto: lee el repo en vivo.

## Añadir el conocimiento del compañero (cuando vuelva)

El flujo ya está preparado: el compañero rellena/valida fichas (empezando por los huecos marcados
en `30-interno/` y el temario de `00-extraccion-companero/`), se curan a `40-curado/`, y:
- Opción A (subagente): no hay que hacer nada, lee en vivo.
- Opción B (Project): regenera los bundles y vuelve a subir `04-*`.

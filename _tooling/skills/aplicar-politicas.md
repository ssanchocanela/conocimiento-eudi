# Skill: aplicar-politicas

**Propósito.** Pasar el contexto recuperado por las **puertas** (evidencia · validez · autoridad ·
confianza · coste) **antes de emitir** la respuesta, y producir las **etiquetas obligatorias** que
deben acompañarla. Hace la decisión del agente gobernable y defendible. Política versionada en
[`../../politicas/politicas.json`](../../politicas/politicas.json) (ver su [README](../../politicas/README.md)).

## Contrato

| | |
|---|---|
| **Entrada** | el paquete de contexto de [`recuperar-contexto`](recuperar-contexto.md) (semillas + relaciones + requisitos). |
| **Acción** | **Automatizado**: `python3 _tooling/politicas.py "<consulta>" --json` (corre graphrag + evalúa). **A mano** (subagente): aplica la tabla de puertas del README de políticas sobre el contexto recuperado. |
| **Salida** | `veredicto` (OK / OK_CON_MARCAS / RECHAZAR) · `confianza` (ALTA/MEDIA/BAJA) · `autoridad_por_semilla` · `etiquetas[]` a incluir en la respuesta. |

## Las puertas (qué comprobar)

1. **evidencia** — ¿≥1 semilla? Si no, **no respondas**: declara que no está en el corpus y remite a
   la fuente oficial. `RECHAZAR`.
2. **validez** — ¿algún requisito del contexto con `en_vigor=false`? Márcalo y **nunca lo presentes
   como vigente**; di `anulado_por` (clave: 2026/1731, 2026/1730, 2026/1735). *(La validez vive a
   nivel de cláusula en `requisitos.tsv`; el `in_force` de nodo hoy es uniformemente `true` y no sirve.)*
3. **autoridad** — nivel de cada fuente (vinculante · técnico-mandado · técnico · operativo · borrador
   · exploratorio), derivado de `provenance` + `node_type` + aristas `mandatado-por`. Si todo es
   borrador/exploratorio → **marca exploratorio**. Un claim de exigibilidad legal exige un estándar
   con arista `mandatado-por`; sin ella, "técnico, no vinculante por sí solo".
4. **confianza** — ALTA (hay vinculante/técnico-mandado, sin anulados), BAJA (solo borrador o hay
   anulado), MEDIA en el resto. Etiqueta la respuesta con el nivel.
5. **coste** — respeta `max_k`/`max_hops`; si excedes, recorta y avisa. *(El medidor en tiempo real
   por consulta/dominio es Fase 3.)*

## Cómo usar la salida

- Si `RECHAZAR`: no inventes; aplica el mensaje de la puerta de evidencia.
- Si `OK` / `OK_CON_MARCAS`: responde **incluyendo las `etiquetas[]`** (confianza, avisos de validez y
  autoridad, recordatorio de verificación humana). La respuesta sin su etiqueta de confianza/validez
  está incompleta.

## Relación con otros skills

`recuperar-contexto` → **`aplicar-politicas`** → responder. En validación, `validar-artefacto` también
pasa por aquí: el checklist no se emite sin su veredicto de puertas.

# Skill: recuperar-contexto

**Propósito.** Convertir una consulta en un **paquete de contexto gobernado** (fichas semilla,
relaciones tipadas, validez a nivel de cláusula y un bloque `citar:` ya montado). Es el **paso 1
obligatorio** de toda respuesta del agente: no se responde sin recuperar primero.

## Contrato

| | |
|---|---|
| **Entrada** | `consulta` (texto libre; incluye números de estándar: `"119 182"`, `"18013-5"`, `"OpenID4VP"`). Opc.: `hops` (saltos de travesía, def. 1), `k` (nº de semillas, def. 5). |
| **Acción** | **Automatizado** (quien pueda ejecutar Python: sesión principal, Project, orquestador): `python3 _tooling/graphrag.py "<consulta>" [--hops N] [--k N] --json`. **A mano** (el subagente `eudi-normas`, que solo tiene Read/Grep/Glob): el protocolo de la sección "Recuperación híbrida" de `.claude/agents/eudi-normas.md` —Grep sobre `graph/*.tsv` + Read de fichas— que produce el mismo paquete. |
| **Salida** | `seeds[]`, `relations[]` (aristas tipadas + `referencia` resumida), `requisitos[]` (validez por cláusula), `citar[]` (ficha·fuente·validez) y `empty`/`hint`. |

## Cómo se usa

```bash
python3 _tooling/graphrag.py "pre-auth code grant conformidad" --json
```

1. **Ejecuta** el comando con la consulta del usuario. Trabaja sobre su salida, **no** respondas de
   memoria. (El modo markdown sin `--json` es la versión legible para un humano.)
2. **Lee las semillas** y, para afirmaciones concretas, abre la `ruta` de la ficha (Read) y
   confirma el texto. Las aristas `referencia` son "relacionado": confirma el tipo real en el texto.
3. **Comprueba validez**: usa `requisitos[]` y `seeds[].in_force`. **Nunca presentes como vigente**
   algo con `en_vigor:false` o `in_force:false`; di por qué norma se anuló (`anulado_por`).
4. **Cita desde `citar[]`**: cada entrada trae `ficha (ruta) · fuente/ELI · validez`, lista para
   pegar. Si hay ELI, es el enlace autoritativo a EUR-Lex.
5. **Si `empty:true`**: aplica `hint` — reformula/amplía, o declara que el tema no está en el corpus
   y remite a la fuente oficial. **No inventes.**

## Reglas de cita (no negociables)

- Toda afirmación lleva: **ficha (ruta) + documento normativo (acto/anexo o TS) + versión**.
- Distingue autoridad: **vinculante** (Reglamento + Implementing Acts) · **operativo/informativo**
  (ARF v3.0.0, HLR/TS) · **borrador** (drafts IETF, versiones ETSI V0.0.x, ZKP exploratorio).
- Ante contradicción, **gana lo verificado en EUR-Lex** (`01-marco-legal/_tracker-eur-lex.md`).

## Si el índice parece desfasado

El grafo se **deriva** del front-matter: la ficha manda. Regenera con
`python3 _tooling/emit_graph.py` y vuelve a recuperar.

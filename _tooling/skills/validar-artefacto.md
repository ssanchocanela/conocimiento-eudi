# Skill: validar-artefacto

**Propósito.** Dado un **artefacto** de implementación, contrastarlo con los requisitos del corpus y
producir un **checklist de conformidad ✅/❌/❓** con veredicto y acciones correctivas. Es el modo
validación del brain, con nombre y contrato.

## Contrato

| | |
|---|---|
| **Entrada** | `artefacto` (JWT/JWS, mdoc/COSE, SD-JWT VC, perfil de certificado X.509, cadena `x5c`, config de issuer/verifier, trusted list, registro de RP…) + opc. `escenario` si el usuario lo indica. |
| **Acción** | 1) identificar escenario · 2) `recuperar-contexto` de los requisitos aplicables · 3) contrastar campo a campo · 4) (si aplica a un `Despliegue` del grafo) `python3 _tooling/conformance.py`. |
| **Salida** | Checklist (tabla) + **veredicto** + acciones correctivas priorizadas, cada una con su referencia. |

## Procedimiento

1. **Identifica el escenario** y qué norma/perfil aplica según el mapa
   (`10-normas/00-indice-y-mapa-referencias.md`): emisión OID4VCI, presentación OID4VP / ISO 18013-5,
   firma mdoc, trusted list, registro de RP (TS 119 475), revocación (Token Status List)…
2. **Recupera requisitos** con el skill [`recuperar-contexto`](recuperar-contexto.md): acto/anexo +
   TS/HLR + ficha de estándar + su **validez** (clave: el stack cambió con 2026/1731, 2026/1730,
   2026/1735 — no valides contra una cláusula anulada).
3. **Contrasta** el artefacto campo a campo contra cada requisito recuperado.
4. **Checklist de conformidad**:

   | Requisito | Fuente (acto/anexo o TS + versión) | ¿Cumple? ✅/❌/❓ | Observación |
   |---|---|---|---|

   - ❓ cuando no puedas determinarlo con lo aportado; **lista qué datos faltarían**.
5. **Veredicto**: `conforme con el corpus` / `no conforme` / `insuficiente`, + acciones correctivas
   priorizadas con referencia. **No afirmes conformidad legal plena**; recomienda verificación humana.

## Motor SHACL (cuando el artefacto es un nodo `Despliegue` del grafo)

Si el artefacto corresponde a un despliegue modelado (p. ej. `conformidad/despliegue-cebsi.md`),
`python3 _tooling/conformance.py` valida automáticamente los **requisitos EN VIGOR incumplidos** por
ese Despliegue (violaciones) más la higiene del grafo (avisos). Úsalo como contraste objetivo; el
razonamiento sobre el artefacto crudo sigue siendo tuyo.

## Límites

- Soporte técnico-normativo, **no asesoría legal**: remite al artículo/anexo oficial.
- Separa "qué dice la norma" de "qué hace un proyecto concreto" (la experiencia de `30-interno`/
  `40-curado` es ejemplo, no requisito).

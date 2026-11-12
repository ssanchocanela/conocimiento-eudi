---
tema: Ingesta del material ya existente en el proyecto
estado: borrador
actualizado: 2026-11-12
tags: [ingesta, migracion, inventario]
capa: interno
---

# Ingesta del material existente

El directorio del proyecto ya contiene mucho conocimiento del equipo a medio documentar
(`HANDOFF-*`, `INTEROP-*`, `VALIDACION-*`, `informe-*`, configs, seeds). **No empieces de cero:**
convierte esto en fichas/ADRs. Mucho de lo que sabe el compañero ya está aquí en bruto — úsalo
para preparar las sesiones y preguntar solo lo que falta.

## Mapa aproximado material → taxonomía

| Material existente | Tema | Destino sugerido |
|---|---|---|
| `HANDOFF-CEBSI-redeploy-fixes.md` | CEBSI trust-chain, PDI/mDL | ficha `40-curado` + ADR |
| `HANDOFF-FNMT-attestation-mdoc-signer.md`, `HANDOFF-issuer-kid-*` | firma mdoc por credencial, x5c | ficha trust (curado) |
| `HANDOFF-wallet-RPRC-statuslist-TLS-block.md`, `workaround-statuslist/`, `verifier-statuslist-fix/` | status lists / revocación | ficha trust + ADR del plan B |
| `HANDOFF-por-pubeaa-corpme.md`, `viabilidad-presentation-during-issuance-POR.md`, `por-presentation-config/` | POR / presentation during issuance | ficha protocolos + ADR |
| `INTEROP-WIA-statuslist-trust.md`, `informe-final-eudi-interop-y-despliegue-fnmt.md` | interoperabilidad / conformance | ficha `10-normas` interop |
| `config-rpac-rprc-trustlist-cebsi.md`, `trustlist-legalnotice-fix/`, `wrpac-trustlist-fix/` | trusted lists / registros RP | ficha trust (clave) |
| `VALIDACION-certs-AEAD-vs-listas-CE.md` | certificados vs listas CE | ficha trust/PKI |
| `verifier-mdoc-x5chain-fix/`, `cebsi-MDOC_*-content.json` | contenido mdoc, x5chain | ficha formatos + semilla validación |
| `seed-*.sql` | clientes/wallet FNMT | contexto de entornos (interno) |
| `requisitos-para-implementar-y-desplegar.md`, `resumen-ejecutivo-eudi.md` | visión general | `40-curado` intro |
| `plan-prs-eudi-compatibilidad.md`, `pr-*-esbozo.md` | decisiones de compatibilidad | ADRs |

## Proceso de ingesta (por lote)

1. Lee el documento origen.
2. Extrae el "qué + por qué + gotcha" a una ficha o ADR con la plantilla correspondiente.
3. Rellena front-matter (fuente = el fichero origen, para trazabilidad).
4. Clasifica capa: lo que tenga endpoints/credenciales/nombres internos → `30-interno`;
   el conocimiento normativo general → `40-curado`.
5. Enlaza desde la ficha al origen y marca en el temario si cubre un punto pendiente.

> Sugerencia: esta ingesta es un buen trabajo para delegar a un agente/subagente que recorra
> los `HANDOFF-*` y proponga fichas borrador, que luego el compañero valida en sesión.

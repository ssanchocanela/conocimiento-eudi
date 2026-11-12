# 30 · Interno / crudo — NO PUBLICABLE

Capa de trabajo: transcripciones de sesiones sin pulir, brain-dumps, notas, borradores y
**evidencia cruda de proyecto** (CEBSI, FNMT, EUDIPLO…).

- El agente externo NO indexa esta carpeta. Solo el agente interno del equipo.
- No borres lo crudo aunque ya lo hayas curado: la trazabilidad "de dónde salió esto" vale
  para auditoría y para resolver dudas futuras.

## Reorientación concepto-primero (importante)

Estas fichas se generaron ingiriendo los `HANDOFF-*` / `INTEROP-*` / `VALIDACION-*` del proyecto,
así que **huelen a CEBSI/FNMT**. Eso aquí está bien: es la capa cruda. Pero al **curar** hacia
`10-normas/` y `40-curado/`, el resultado debe ser **agnóstico de proyecto**: la ficha se titula
por el *concepto/norma* y usa CEBSI/FNMT solo como *ejemplo* ("así se vio en la práctica"). Ver
principio 0 del [README raíz](../README.md).

## Índice de fichas borrador y su ficha de concepto destino

| Borrador (crudo, este dir) | Concepto destino (agnóstico) | Carpeta destino | Pendiente de curar |
|---|---|---|---|
| [`trust-trusted-lists-registros-rp.md`](trust-trusted-lists-registros-rp.md) | Modelo de confianza, trusted lists (LOTL/LoTE) y registros RP (RPAC/RPRC) | `10-normas/` | Separar mecanismo normativo de los hosts/flags de FNMT-dev |
| [`firma-mdoc-certs-x5c.md`](firma-mdoc-certs-x5c.md) | Firma mdoc por credencial y cadenas x5c/x5chain (COSE) | `10-normas/` | Generalizar el patrón "una key/cert por credencial"; CEBSI/FNMT como ejemplo |
| [`status-lists-revocacion.md`](status-lists-revocacion.md) | Revocación con IETF Token Status List | `10-normas/` | Extraer el concepto; bloqueos TLS/Accept → gotchas de ejemplo |
| [`por-presentation-during-issuance.md`](por-presentation-during-issuance.md) | Presentation During Issuance (PDI) y POR como patrón | `10-normas/` | CORPME/CEBSI → ejemplo de datasource |
| [`emision-openid4vci-fnmt.md`](emision-openid4vci-fnmt.md) | Emisión OpenID4VCI (pre-auth vs auth code, PAR, resource) | `10-normas/` | FNMT y los 401 → ejemplos ilustrativos |
| [`interop-conformance-despliegue.md`](interop-conformance-despliegue.md) | Interoperabilidad y conformance EUDI | `10-normas/` | Jenkins/Nexus/ACR → ejemplo; destacar suites/eventos genéricos |
| [`cebsi-despliegue-contenido-mdoc.md`](cebsi-despliegue-contenido-mdoc.md) | **(ejemplo, sin ficha propia)** aporta a: estructura de contenido mdoc (namespaces/claims) y "redeploy no idempotente" como gotcha operativo | reparte a `10-normas/` (mdoc) | CEBSI es el caso de ejemplo, no un tema |
| [`adr-000-compatibilidad-eudi-prs.md`](adr-000-compatibilidad-eudi-prs.md) | 11 decisiones → renumerar a ADRs individuales reutilizables | `20-decisiones/` | Redactar cada Dx como patrón de decisión, no como lista de PRs |

> **Regla de promoción:** ninguna de estas pasa a `10-normas/`/`40-curado/` hasta que (a) el
> compañero valide los huecos marcados en "Preguntas abiertas" y (b) se hayan quitado los
> datos específicos de despliegue (hosts internos, flags, credenciales, nombres de personas).

## Huecos comunes detectados (a cerrar con el compañero)

Todas las fichas dejaron `responsable` y "personas que saben" **(por asignar)** — asígnalos.
Temas recurrentes marcados como pregunta abierta: estado real tras el redeploy del 2026-10-27;
qué fixes son upstream (Kaytrust) vs plan-B por entorno; inventario de aliases cert↔credencial;
quién firma la revocación de la WIA (gap de interop); accesos y contactos. Son justo el guion
de las primeras sesiones de extracción ([`../00-extraccion-companero/temario-prioritario.md`](../00-extraccion-companero/temario-prioritario.md)).

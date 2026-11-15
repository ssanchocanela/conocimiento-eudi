---
tema: OpenID4VP — OpenID for Verifiable Presentations
estado: borrador          # borrador | revisado | curado
fuente: "norma: OpenID for Verifiable Presentations 1.0 (OIDF DCP WG)"
version_norma: OpenID4VP 1.0 Final (9 jul 2025)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [openid4vp, presentacion, dcql, response-mode, transaction-data, dc-api]
capa: curado             # interno | curado
id: openid4vp
node_type: Estandar
in_force: true
provenance: { instrumento: "OpenID4VP", version: "1.0 Final (2025-07-09)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: define, destino: dcql }
  - { tipo: perfilado-por, destino: haip }
  - { tipo: usa, destino: siopv2-y-client-auth }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
---

# OpenID4VP — OpenID for Verifiable Presentations

## En una frase
Protocolo (sobre OAuth 2.0) con el que un verificador (Relying Party) pide a la wallet que presente credenciales; es el canal de **presentación** de la EUDI Wallet.

## Contexto / dónde encaja
- Es el protocolo de **presentación**: complementa a la emisión por [[openid4vci]].
- La consulta de qué se pide se expresa con [[dcql]] (Digital Credentials Query Language), que en **1.0 Final sustituye por completo a Presentation Exchange**.
- Puede operar de forma "clásica" (redirecciones/`direct_post`) o sobre la **Digital Credentials API** del navegador/SO (Appendix A, `dc_api`).
- Autenticación del verificador y binding de identidad se apoyan en SIOPv2 / atestación de cliente — ver [[siopv2-y-client-auth]].
- El ARF perfila OpenID4VP 1.0 Final; HAIP 1.0 añade el perfil de alto aseguramiento.

## Cómo funciona (lo real, no la teoría)
- **Authorization Request**: el verificador manda una petición (firmada/`request_uri`) con la **query DCQL** (§6) describiendo credenciales y claims requeridos.
- **Response modes**:
  - `direct_post` (§8.2): la wallet POSTea la respuesta por HTTPS a un endpoint del verificador (sirve también para cross-device).
  - `direct_post.jwt` (§8.3.1): variante **cifrada** (respuesta en JWT/JWE).
  - `dc_api` / `dc_api.jwt`: respuesta a través de la Digital Credentials API (Appendix A), con variante cifrada.
- **Transaction data** (`transaction_data`, §5.1 y §8.4): permite vincular la presentación a la aprobación de una transacción concreta (p.ej. firmar un pago/consentimiento). Reglas específicas por formato (mdoc, SD-JWT VC) en Appendix B.
- La respuesta incluye las presentaciones (`vp_token`) con las credenciales en el formato correspondiente (mdoc ISO 18013-5, SD-JWT VC, etc.).

> Pendiente: rellenar con el response_mode usado en el proyecto, uso (o no) de la DC API, y si se cifra la respuesta.

## Qué dice la norma vs qué hacemos nosotros
- (Por completar). Nota de atención conocida: en integraciones con verificadores mdoc se han visto problemas con la forma de `trust_lists` — ver nota interna "CEBSI redeploy: PDI/mDL fixes".

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **PE eliminado**: si venías de drafts previos con `presentation_definition`, en 1.0 Final ya no existe — todo es DCQL. Migración obligatoria.
- `direct_post.jwt` (respuesta cifrada) exige gestión de claves de cifrado del verificador; fácil de olvidar en pruebas.
- "Presentation during issuance" (PDI) combina OpenID4VP dentro del flujo de emisión; depende de que exista un AS de presentación desplegado — ver nota interna "PDI POR (presentation during issuance)".

## Preguntas abiertas / sin confirmar
- Confirmar versión exacta en uso (1.0 Final vs. draft 29 previo). El ARF/OIDF ya mencionan trabajos hacia OpenID4VP 1.1 (sin confirmar su impacto aquí).

## Referencias
- Fuente oficial: https://openid.net/specs/openid-4-verifiable-presentations-1_0.html — **Status: Final**, 9 jul 2025.
- DCQL: §6 de la propia spec — ver [[dcql]].
- Perfil HAIP 1.0: https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html
- Material interno relacionado: "PDI POR (presentation during issuance)", "CEBSI redeploy: PDI/mDL fixes".
- Personas que saben de esto: "(por asignar)".

---
tema: SIOPv2 y autenticación de cliente (atestación, PAR, Resource Indicators)
estado: borrador          # borrador | revisado | curado
fuente: "mixto: SIOPv2 (OIDF) + drafts/RFCs IETF OAuth"
version_norma: SIOPv2 1.0 Implementer's Draft; draft-ietf-oauth-attestation-based-client-auth-12 (16 abr 2027); RFC 8707; RFC 9126
actualizado: 2026-11-15
responsable: "(por asignar)"
tags: [siopv2, client-auth, attestation, par, resource-indicators, oauth2]
capa: curado             # interno | curado
id: siopv2-y-client-auth
node_type: Estandar
in_force: true
provenance: { instrumento: "SIOPv2 + OAuth attestation-based client auth", version: "SIOPv2 1.0 ID; draft-attestation-11 (2026-09)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
---

# SIOPv2 y autenticación de cliente (atestación, PAR, Resource Indicators)

## En una frase
Conjunto de piezas que resuelven **quién es el cliente/emisor-verificador y cómo se autentica** en los flujos de la wallet: SIOPv2 (la wallet como su propio OP) más extensiones OAuth para autenticar al cliente y acotar la petición.

## Contexto / dónde encaja
Agrupa cuatro especificaciones que aparecen alrededor de [[openid4vci]] y [[openid4vp]]:
- **SIOPv2** (Self-Issued OpenID Provider v2, OIDF): permite que la **wallet actúe como su propio OpenID Provider**, emitiendo un ID Token auto-emitido sobre una clave controlada por el usuario. Da la capa de "login con la wallet".
- **OAuth 2.0 Attestation-Based Client Authentication** (IETF): el cliente (p.ej. la wallet) se autentica ante el AS presentando una **atestación firmada** por un "Client Attester" + una prueba de posesión (client attestation JWT + PoP). Base de la WIA (Wallet Instance Attestation), que junto con la Key Attestation forma la WUA, en el ecosistema EUDI.
- **RFC 8707 Resource Indicators**: el parámetro `resource` acota para qué recurso/audiencia se pide el token (evita tokens demasiado amplios).
- **RFC 9126 PAR (Pushed Authorization Requests)**: la petición de autorización se envía primero por canal servidor-a-servidor y luego se referencia con `request_uri`; endurece integridad y confidencialidad de la request.

## Cómo funciona (lo real, no la teoría)
- **PAR** (RFC 9126): usado en el flujo `authorization_code` de OpenID4VCI (§5.1.4 de la spec) para no exponer la petición en la URL.
- **Resource Indicators** (RFC 8707): `resource`/audiencia del access token hacia el credential endpoint.
- **Attestation-based client auth**: en el token request el cliente aporta `OAuth-Client-Attestation` (JWT del attester) + `OAuth-Client-Attestation-PoP` (prueba de posesión). Reemplaza secretos de cliente estáticos, encaja con wallets sin registro previo.
- **SIOPv2**: ID Token auto-emitido con `sub` = thumbprint de la clave (`sub_jwk`); el verificador valida la firma contra la propia clave presentada.

> Pendiente: confirmar cuáles de estas piezas están realmente activas en el stack (p.ej. si se usa WIA/attestation-based client auth hoy o está pospuesto).

## Qué dice la norma vs qué hacemos nosotros
- (Por completar). Nota: el AS de presentación necesario para ciertos flujos (PDI) aún no está desplegado — ver nota interna "PDI POR".

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **SIOPv2 sigue en Implementer's Draft** (no Final): algunos perfiles/proyectos (p.ej. análisis POTENTIAL) lo dejan fuera de alcance para los flujos same-device. No asumir que es obligatorio.
- Attestation-based client auth es **draft IETF en evolución** (va por -11, sep 2026, Standards Track): los nombres de cabecera/claims han cambiado entre revisiones; fijar la revisión contra la que se implementa.
- PAR y Resource Indicators **sí son RFCs publicados y estables**; no confundir su madurez con la de los drafts anteriores.

## Preguntas abiertas / sin confirmar
- Versión/revisión concreta de attestation-based client auth soportada por los componentes (sin confirmar).
- Si el proyecto usa SIOPv2 como tal o sólo OpenID4VP para el binding de identidad (sin confirmar).

## Referencias
- SIOPv2 (OIDF): https://openid.net/specs/openid-connect-self-issued-v2-1_0.html — Implementer's Draft (no Final).
- Attestation-Based Client Auth: https://datatracker.ietf.org/doc/draft-ietf-oauth-attestation-based-client-auth/ — última rev **-12 (16 abr 2027)**, Standards Track (draft).
- RFC 8707 Resource Indicators for OAuth 2.0 (feb 2020, Proposed Standard): https://www.rfc-editor.org/rfc/rfc8707
- RFC 9126 OAuth 2.0 Pushed Authorization Requests (sep 2021, Proposed Standard): https://www.rfc-editor.org/rfc/rfc9126
- Material interno relacionado: "PDI POR (presentation during issuance)".
- Personas que saben de esto: "(por asignar)".

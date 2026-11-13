---
tema: Familia OAuth 2.0 (IETF) — base de los protocolos EUDI
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFCs IETF OAuth WG (6749/6750/7009/7521/7523/7662/8414/8693)"
version_norma: RFC 6749, 6750, 7009, 7521, 7523, 7662, 8414, 8693
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [oauth, oauth2, bearer, revocation, introspection, metadata, token-exchange, ietf]
capa: curado             # interno | curado
id: oauth2-familia
node_type: Concepto
in_force: true
provenance: { instrumento: "RFC 6749, 6750, 7009, 7521, 7523, 7662, 8414, 8693", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: pkce-rfc7636 }
  - { tipo: referencia, destino: par-rfc9126 }
  - { tipo: referencia, destino: dpop-rfc9449 }
  - { tipo: referencia, destino: jar-rfc9101 }
  - { tipo: referencia, destino: attestation-based-client-auth-draft }
  - { tipo: referencia, destino: token-status-list }
---

# Familia OAuth 2.0 (IETF) — base de los protocolos EUDI

## En una frase
El conjunto de RFCs de OAuth 2.0 que forman el **sustrato de autorización** sobre el que se construyen OID4VCI (emisión) y OID4VP (presentación): sin ellos no hay `authorization_code`, ni `access_token`, ni endpoints de token/metadata.

## Contexto / dónde encaja
- [[openid4vci]] es, literalmente, un perfil de OAuth 2.0: la emisión de credenciales reutiliza el *authorization code grant*, el *token endpoint* y los *access tokens* de 6749.
- [[haip]] (HAIP) endurece ese perfil obligando a extensiones concretas de esta misma familia + las fichas propias: [[pkce-rfc7636]], [[par-rfc9126]], [[dpop-rfc9449]], [[jar-rfc9101]] y [[attestation-based-client-auth-draft]].
- Esta ficha es **índice**: los RFCs "pesados" para EUDI tienen ficha propia; aquí quedan los básicos, una línea cada uno.

## Los RFCs básicos (papel de cada uno)
- **RFC 6749 — OAuth 2.0 Authorization Framework**: define roles (client, authorization server, resource server, resource owner), los *grant types* (destaca *authorization code*, §4.1) y el *token endpoint*. Es el tronco; todo lo demás lo extiende.
- **RFC 6750 — Bearer Token Usage**: cómo se presenta el access token al recurso protegido, cabecera `Authorization: Bearer <token>` (§2.1). En HAIP se sustituye por DPoP (tokens *sender-constrained*, ver [[dpop-rfc9449]]).
- **RFC 7009 — Token Revocation**: endpoint `/revoke` para invalidar access/refresh tokens (§2). No confundir con la revocación de *credenciales* (eso es Token Status List, [[token-status-list]]).
- **RFC 7521 — Assertion Framework**: marco genérico para usar *assertions* (p.ej. JWT) como *authorization grant* o como *client authentication* (§4, §6.1). Es el paraguas abstracto de 7523.
- **RFC 7523 — JWT Profile (client auth + grant)**: instancia 7521 con JWT. Aporta `private_key_jwt` (client auth con JWT firmado, §2.2) y el *JWT bearer grant* (§2.1). Relevante como alternativa clásica de autenticación de cliente frente a la *wallet attestation*.
- **RFC 7662 — Token Introspection**: endpoint `/introspect` para que el resource server pregunte al AS si un token sigue activo y qué *scopes* tiene (§2).
- **RFC 8414 — Authorization Server Metadata**: documento `.well-known/oauth-authorization-server` que publica endpoints y capacidades del AS (§2, §3). OID4VCI lo extiende con `credential_issuer` metadata; el *issuer* EUDI expone aquí `pushed_authorization_request_endpoint`, `dpop_signing_alg_values_supported`, etc.
- **RFC 8693 — Token Exchange**: `grant_type=urn:ietf:params:oauth:grant-type:token-exchange` para intercambiar un token por otro (§2). Útil en arquitecturas con *presentation during issuance* y delegación.

## Qué dice la norma vs qué hacemos nosotros
- (Por completar con el stack real: qué endpoints de esta familia expone efectivamente el issuer/verifier EUDIPLO y cuáles no.)
- Nota: EUDIPLO sirve la API bajo prefijo `/api` y el AS de metadata debe reflejarlo (ver memoria del proyecto sobre EUDIPLO v7.6.0).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Bearer (6750) vs DPoP (9449)**: HAIP prohíbe *bearer puro*; si un componente devuelve `token_type: Bearer` en vez de `DPoP`, el access token no queda ligado a la clave y el verifier lo rechazará.
- **Revocación de token (7009) ≠ revocación de credencial**: son capas distintas; mezclarlas lleva a diseñar mal el estado de las VC.
- **Metadata (8414)**: si el issuer no anuncia una capacidad (p.ej. PAR, DPoP algs), los wallets conformes a HAIP pueden negarse a arrancar el flujo aunque el endpoint exista.

## Preguntas abiertas / sin confirmar
- Cuáles de estos endpoints (revoke, introspect, token-exchange) están realmente habilitados en el despliegue y cuáles quedan fuera de perfil.

## Referencias
- RFC 6749 https://www.rfc-editor.org/rfc/rfc6749 · RFC 6750 https://www.rfc-editor.org/rfc/rfc6750
- RFC 7009 https://www.rfc-editor.org/rfc/rfc7009 · RFC 7521 https://www.rfc-editor.org/rfc/rfc7521 · RFC 7523 https://www.rfc-editor.org/rfc/rfc7523
- RFC 7662 https://www.rfc-editor.org/rfc/rfc7662 · RFC 8414 https://www.rfc-editor.org/rfc/rfc8414 · RFC 8693 https://www.rfc-editor.org/rfc/rfc8693
- Fichas propias: [[pkce-rfc7636]], [[jar-rfc9101]], [[par-rfc9126]], [[dpop-rfc9449]], [[attestation-based-client-auth-draft]].
- Perfiles que los consumen: [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

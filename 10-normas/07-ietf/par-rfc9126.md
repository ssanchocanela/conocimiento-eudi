---
tema: PAR (RFC 9126) — Pushed Authorization Requests
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 9126 (IETF OAuth WG)"
version_norma: RFC 9126 (sept 2021, Proposed Standard)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [par, request-uri, oauth, front-channel, integridad, ietf]
capa: curado             # interno | curado
id: par-rfc9126
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 9126 (sept 2021, Proposed Standard)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: jar-rfc9101 }
  - { tipo: referencia, destino: pkce-rfc7636 }
  - { tipo: referencia, destino: dpop-rfc9449 }
  - { tipo: referencia, destino: oauth2-familia }
  - { tipo: referencia, destino: attestation-based-client-auth-draft }
---

# PAR (RFC 9126) — Pushed Authorization Requests

## En una frase
El cliente **empuja** los parámetros de la *authorization request* directamente al AS por un canal *back channel* autenticado y recibe a cambio un `request_uri` corto; el navegador solo lleva esa referencia, no la petición entera.

## Contexto / dónde encaja
- Exigido por [[haip]] para la emisión [[openid4vci]]: evita que parámetros sensibles pasen por el *front channel* y da integridad desde el primer paso.
- Trabaja con [[jar-rfc9101]] (lo que se empuja es, en esencia, un Request Object) y precede a [[pkce-rfc7636]] + [[dpop-rfc9449]] en el flujo. Ver índice [[oauth2-familia]].

## Cómo funciona (lo real, no la teoría)
- **PAR endpoint** (§2): el cliente hace POST con todos los parámetros de autorización (`response_type`, `client_id`, `redirect_uri`, `scope`, `code_challenge`…), **autenticándose igual que en el token endpoint** (§2 paso 1) — aquí encaja la *wallet attestation*, ver [[attestation-based-client-auth-draft]].
- **Respuesta** (§2.2): devuelve `request_uri` (p.ej. `urn:ietf:params:oauth:request_uri:...`) y `expires_in` (TTL corto, típicamente segundos/minutos).
- **Authorization request** (§4): el navegador abre el *authorization endpoint* solo con `client_id` + `request_uri`; el AS recupera la petición empujada, de un solo uso.
- **Metadata** (§5): el AS anuncia `pushed_authorization_request_endpoint` y puede exigir PAR con `require_pushed_authorization_requests=true`.

## Qué dice la norma vs qué hacemos nosotros
- HAIP: PAR obligatorio; el issuer debería anunciar `require_pushed_authorization_requests=true`. (Confirmar en la metadata del issuer EUDIPLO.)
- La autenticación en el PAR endpoint es el punto donde EUDI inserta la *Wallet Attestation* como *client authentication*.
- (Por completar: TTL real del `request_uri` configurado.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El `request_uri` es **de un solo uso y efímero**: reintentos o `request_uri` caducado dan error opaco; relojes desincronizados lo empeoran.
- PAR **autentica al cliente en el primer paso** (§2): si la attestation falla aquí, el flujo muere antes del navegador — mirar logs del PAR endpoint, no del authorize.
- No sustituye a PKCE: PAR protege el *canal de entrada*, PKCE liga el *canje del code*. Se usan juntos.

## Preguntas abiertas / sin confirmar
- Valor exacto de `expires_in` del `request_uri` y si el issuer fuerza PAR (sin confirmar).

## Referencias
- Fuente oficial: https://www.rfc-editor.org/rfc/rfc9126 — §2 (endpoint), §2.2 (respuesta/`request_uri`), §4 (authorization request), §5 (metadata).
- Relacionado: [[jar-rfc9101]], [[pkce-rfc7636]], [[dpop-rfc9449]], [[attestation-based-client-auth-draft]], [[oauth2-familia]], [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

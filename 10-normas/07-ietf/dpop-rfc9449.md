---
tema: DPoP (RFC 9449) — Demonstrating Proof of Possession
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 9449 (IETF OAuth WG)"
version_norma: RFC 9449 (sept 2023, Proposed Standard)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [dpop, proof-of-possession, sender-constrained, oauth, jwt, cnf, jkt, ietf]
capa: curado             # interno | curado
id: dpop-rfc9449
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 9449 (sept 2023, Proposed Standard)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: oauth2-familia }
  - { tipo: referencia, destino: pkce-rfc7636 }
  - { tipo: referencia, destino: par-rfc9126 }
  - { tipo: referencia, destino: attestation-based-client-auth-draft }
---

# DPoP (RFC 9449) — Demonstrating Proof of Possession

## En una frase
Liga el *access token* (y el *authorization code*) a una **clave privada que solo tiene el cliente**: el token deja de ser *bearer* (robable y reutilizable) y pasa a ser *sender-constrained* — solo sirve si se acompaña de una prueba firmada con esa clave.

## Contexto / dónde encaja
- Exigido por [[haip]] en la emisión [[openid4vci]]: sustituye al *Bearer* de RFC 6750 (ver [[oauth2-familia]]) para que un token robado no valga sin la clave DPoP.
- Complementa a [[pkce-rfc7636]] (protege el code) y [[par-rfc9126]] (protege la entrada): DPoP protege el *token y su uso* contra el recurso protegido (`/credential` del issuer).

## Cómo funciona (lo real, no la teoría)
- **DPoP proof JWT** (§4): JWT con header `typ: dpop+jwt`, `alg` asimétrico (p.ej. `ES256`) y `jwk` (la clave pública del cliente); claims `htm` (método HTTP), `htu` (URI), `iat`, `jti` (anti-replay) y, en acceso a recurso, `ath` (hash del access token).
- **Token request** (§5): el cliente manda la proof en la cabecera `DPoP`; el AS emite un token **ligado** a esa clave.
- **Public key confirmation** (§6): el *binding* se expresa con el *confirmation claim* `cnf` = `{ "jkt": <SHA-256 thumbprint de la JWK> }`, dentro del access token (JWT) o consultable por introspección.
- **Acceso al recurso** (§7): se envía `Authorization: DPoP <token>` + cabecera `DPoP` con una proof nueva; el RS comprueba que el `jkt` del token coincide con la clave de la proof.
- **Nonce** (§8/§9): AS o RS pueden exigir `DPoP-Nonce` para forzar frescura y evitar *pre-generación* de proofs.
- **Authorization code binding** (§10): el code puede ligarse también a la clave DPoP (vía `dpop_jkt`).

## Qué dice la norma vs qué hacemos nosotros
- HAIP: DPoP obligatorio; el token es `token_type: DPoP`, no `Bearer`. El issuer debe anunciar `dpop_signing_alg_values_supported` en su metadata (RFC 8414).
- (Por completar: si el issuer EUDIPLO exige `DPoP-Nonce` y qué `alg` se usa realmente.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- `htm`/`htu` deben coincidir **exactamente** con método y URI de *esta* request (§4.3): un proxy que reescribe la URL, un `/api` perdido o un trailing slash rompen la validación.
- La proof es **de un solo uso por request** (`jti` + ventana de `iat`): reusarla falla por anti-replay.
- `DPoP-Nonce`: si el servidor lo pide y el cliente no reintenta con el nonce, el flujo se cuelga con un 401 `use_dpop_nonce` que parece un error de auth genérico.
- No confundir: `jkt` (DPoP, liga token↔clave) vs `code_challenge` (PKCE) vs `cnf` de la credencial (key binding del holder). Tres *confirmations* en capas distintas.

## Preguntas abiertas / sin confirmar
- Uso de `DPoP-Nonce` en el issuer/verifier y algoritmos soportados (sin confirmar).

## Referencias
- Fuente oficial: https://www.rfc-editor.org/rfc/rfc9449 — §4 (proof JWT), §5 (token request), §6 (`cnf`/`jkt`), §7 (recurso), §8–§9 (nonce), §10 (code binding).
- Relacionado: [[pkce-rfc7636]], [[par-rfc9126]], [[attestation-based-client-auth-draft]], [[oauth2-familia]], [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

---
tema: PKCE (RFC 7636) — Proof Key for Code Exchange
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 7636 (IETF OAuth WG)"
version_norma: RFC 7636 (sept 2015, Proposed Standard)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [pkce, oauth, code-exchange, s256, code-interception, ietf]
capa: curado             # interno | curado
id: pkce-rfc7636
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7636 (sept 2015, Proposed Standard)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: par-rfc9126 }
  - { tipo: referencia, destino: dpop-rfc9449 }
  - { tipo: referencia, destino: oauth2-familia }
---

# PKCE (RFC 7636) — Proof Key for Code Exchange

## En una frase
Extensión del *authorization code grant* que evita el robo del código de autorización: el cliente demuestra en el *token endpoint* que es el mismo que inició el flujo, presentando un secreto (`code_verifier`) cuyo hash envió al principio.

## Contexto / dónde encaja
- Obligatorio en la emisión [[openid4vci]] y exigido por [[haip]] para todo *authorization code flow* (los wallets son clientes públicos, sin secreto de cliente fiable).
- Es la contramedida al *authorization code interception attack* (§1): un app malicioso en el dispositivo captura el `code` del redirect, pero sin el `code_verifier` no puede canjearlo.
- Suele ir junto a [[par-rfc9126]] y [[dpop-rfc9449]]; ver índice [[oauth2-familia]].

## Cómo funciona (lo real, no la teoría)
- El cliente genera un `code_verifier` aleatorio (43–128 chars, §4.1).
- Calcula `code_challenge`:
  - `S256`: `BASE64URL(SHA256(code_verifier))` (§4.2) — **el único admisible en EUDI/HAIP**.
  - `plain`: el verifier tal cual (§4.2) — desaconsejado, solo compatibilidad.
- **Authorization request** (§4.3): envía `code_challenge` + `code_challenge_method=S256`.
- **Token request** (§4.5): envía el `code_verifier` original.
- El AS **verifica** (§4.6): recomputa el hash del verifier recibido y lo compara con el challenge almacenado; si no coincide, rechaza el canje.

## Qué dice la norma vs qué hacemos nosotros
- HAIP restringe `code_challenge_method` a `S256` (se descarta `plain`). (Confirmar que el issuer EUDIPLO rechaza `plain`.)
- (Por completar: dónde se almacena el challenge entre PAR y token endpoint en el stack.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- `plain` nunca en producción: si un cliente lo ofrece y el AS lo acepta, PKCE deja de proteger nada.
- El `code_verifier` debe ser **alta entropía** (§7.1); un verifier predecible reintroduce el ataque.
- No confundir `code_challenge` (PKCE, liga navegador↔token endpoint) con `cnf`/`jkt` de DPoP (liga token↔clave): resuelven cosas distintas y conviven.

## Preguntas abiertas / sin confirmar
- Si algún componente legacy aún admite `plain` (sin confirmar).

## Referencias
- Fuente oficial: https://www.rfc-editor.org/rfc/rfc7636 — §4.1–§4.6 (protocolo), §7 (seguridad), Apéndice B (ejemplo S256).
- Relacionado: [[oauth2-familia]], [[par-rfc9126]], [[dpop-rfc9449]], [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

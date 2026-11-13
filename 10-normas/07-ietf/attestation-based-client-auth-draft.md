---
tema: Attestation-Based Client Auth (draft IETF) — Wallet Attestation
estado: revisado          # borrador | revisado | curado
fuente: "norma: draft-ietf-oauth-attestation-based-client-auth (IETF OAuth WG)"
version_norma: draft-ietf-oauth-attestation-based-client-auth-12 (expira 16 abr 2027; Standards Track)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [attestation, wallet-attestation, client-auth, oauth, jwt, pop, ietf, draft]
capa: curado             # interno | curado
id: attestation-based-client-auth-draft
node_type: Estandar
in_force: true
provenance: { instrumento: "draft-ietf-oauth-attestation-based-client-auth-12 (expira 16 abr 2027; Standards Track)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: oauth2-familia }
  - { tipo: referencia, destino: par-rfc9126 }
  - { tipo: referencia, destino: dpop-rfc9449 }
---

# Attestation-Based Client Auth (draft IETF) — Wallet Attestation

## En una frase
Define cómo un cliente (la wallet) se **autentica ante el AS presentando una attestation emitida por un tercero de confianza** (el *Client Attestation JWT*) más una **prueba de posesión** de su clave (*Client Attestation PoP*); es el mecanismo IETF detrás de la **Wallet Attestation** de EUDI.

## Contexto / dónde encaja
- Es la **"W" de PAR+PKCE+DPoP+Wallet Attestation** en la emisión [[openid4vci]] / [[haip]]: resuelve *client authentication* para clientes públicos (wallets) que no pueden guardar un secreto de cliente clásico.
- Sustituye/alternativa a `private_key_jwt` de RFC 7523 (ver [[oauth2-familia]]); se presenta típicamente en el **PAR endpoint** (ver [[par-rfc9126]]) y en el *token endpoint*.
- Sigue siendo **Internet-Draft** (rev -12): estable en lo esencial pero sujeto a cambios.

## Cómo funciona (lo real, no la teoría)
- **Client Attestation JWT** (§4): JWT firmado por el *Client Attester* (backend del proveedor de la wallet). `iss` = attester, `sub` = `client_id`, y un `cnf` con la **clave pública de la instancia** de wallet. Certifica que esa instancia es genuina/íntegra.
- **Client Attestation PoP** (§5): segundo JWT, firmado por la **clave de la instancia** (la del `cnf` anterior), que prueba posesión. Claims: `iss` (= client), `aud` (el AS), `iat`/`exp`, `jti`, y si hay reto del servidor, `challenge`.
- **Transporte** (§5): dos cabeceras HTTP:
  - `OAuth-Client-Attestation`: el Client Attestation JWT.
  - `OAuth-Client-Attestation-PoP`: la prueba de posesión.
- **Challenges** (§6): el AS puede exponer un *challenge endpoint* para dar un `challenge` fresco y evitar replay de la PoP.
- **Verificación** (§7): el AS valida la firma del attester (cadena de confianza), que `cnf` ↔ firma de la PoP, frescura y `aud`.
- **Combina con DPoP** (§7): la clave de la instancia puede ser la misma que ancla DPoP; el draft fija cómo encajan (la PoP referencia/alinea con la proof DPoP, ver [[dpop-rfc9449]]).

## Qué dice la norma vs qué hacemos nosotros
- EUDI lo usa como **Wallet Attestation**: el *Client Attester* es el *Wallet Provider*; la cadena de confianza del attester se ancla en el ecosistema EUDI (listas de confianza).
- (Por completar: formato exacto de la Wallet Attestation del proyecto, emisor de la attestation y si se usa el *challenge endpoint*.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Dos JWT, dos firmantes distintos**: el Attestation JWT lo firma el *attester* (provider); la PoP la firma la *instancia*. Confundir qué clave firma qué es el error nº1 al integrarlo.
- `aud` de la PoP debe ser el **AS correcto** (y con `/api` si aplica en EUDIPLO): un `aud` mal puesto da rechazo silencioso en el PAR.
- Sin *challenge*/nonce, la PoP es replayable dentro de su ventana `exp`: si el deployment es sensible, habilitar el challenge endpoint (§6).
- Es **draft**: nombres de cabecera y claims han cambiado entre revisiones (p.ej. rev -07 vs -12); fijar la revisión implementada por wallet y AS.

## Preguntas abiertas / sin confirmar
- Revisión exacta del draft implementada por los componentes del stack (-12 u otra) — sin confirmar.
- Si se usa el *challenge endpoint* y cómo se ancla la cadena del attester en las listas de confianza EUDI.

## Referencias
- Fuente oficial: https://datatracker.ietf.org/doc/draft-ietf-oauth-attestation-based-client-auth/ — rev **-12** · §4 (Attestation JWT), §5 (PoP + cabeceras), §6 (challenges), §7 (verificación).
- Relacionado: [[par-rfc9126]], [[dpop-rfc9449]], [[oauth2-familia]] (alt. RFC 7523), [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

---
tema: JWT — JSON Web Token (RFC 7519)
estado: revisado
fuente: "norma: RFC 7519"
version_norma: RFC 7519
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwt, claims, token]
capa: curado
id: jwt-rfc7519
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7519", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jose-jws-rfc7515 }
  - { tipo: referencia, destino: jose-jwe-rfc7516 }
  - { tipo: referencia, destino: sd-jwt-rfc9901 }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: cnf-rfc7800 }
  - { tipo: mandatado-por, destino: reg-2025-848 }
---

# JWT — JSON Web Token (RFC 7519)

## En una frase
Define un token compacto cuyo payload es un conjunto de claims JSON, protegido como [[jose-jws-rfc7515]] (firmado) o [[jose-jwe-rfc7516]] (cifrado); es el formato de base de la WIA y la Key Attestation (que juntas componen la WUA), de los access tokens y de SD-JWT.

## Contexto / dónde encaja
Un JWT firmado es un JWS cuyo payload es un JWT Claims Set. [[sd-jwt-rfc9901]] extiende el JWT para divulgación selectiva, y [[sd-jwt-vc]] lo perfila como credencial. Los claims de confirmación de holder (`cnf`) los añade [[cnf-rfc7800]]. En EUDI casi todo token (atestaciones, tokens OAuth, KB-JWT) es un JWT.

## Cómo funciona (lo real, no la teoría)
- Overview (§3): `header.payload.signature` en serialización compacta JWS.
- Claims registrados (§4.1):
  - `iss` (§4.1.1) emisor, `sub` (§4.1.2) sujeto, `aud` (§4.1.3) audiencia.
  - `exp` (§4.1.4) expiración, `nbf` (§4.1.5) no-antes, `iat` (§4.1.6) emisión — todos NumericDate (segundos epoch).
  - `jti` (§4.1.7) identificador único del token (anti-replay).
- JOSE Header (§5): `typ`="JWT"; se puede replicar claims en header (§5.3).
- Validación (§7.2): verificar firma, luego `exp`/`nbf`, `aud`, `iss` esperados.

## Qué dice la norma vs qué hacemos nosotros
Validamos siempre firma + `exp`/`nbf` (con margen de reloj acotado) + `aud` + `iss`. `jti` se usa para anti-replay donde aplica (p.ej. KB-JWT en presentación).

## Gotchas / cadáveres
- NumericDate es en **segundos**, no milisegundos; confundirlo da expiraciones absurdas.
- Si se firma y cifra, el orden recomendado es firmar primero y cifrar después (§11.2).
- `aud` puede ser string o array; comparar correctamente ambos casos.

## Preguntas abiertas / sin confirmar
- Margen de clock skew acordado en los verificadores EUDI nuestros.

## Referencias
- Fuente oficial: RFC 7519 (https://www.rfc-editor.org/rfc/rfc7519)
- Relacionadas: [[jose-jws-rfc7515]], [[cnf-rfc7800]], [[sd-jwt-rfc9901]], [[sd-jwt-vc]]

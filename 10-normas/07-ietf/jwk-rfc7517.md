---
tema: JWK — JSON Web Key (RFC 7517)
estado: revisado
fuente: "norma: RFC 7517"
version_norma: RFC 7517
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwk, claves, firma]
capa: curado
id: jwk-rfc7517
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7517", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jose-jws-rfc7515 }
  - { tipo: referencia, destino: jose-jwe-rfc7516 }
  - { tipo: referencia, destino: cnf-rfc7800 }
  - { tipo: referencia, destino: jwa-rfc7518 }
  - { tipo: referencia, destino: jwk-thumbprint-rfc7638 }
---

# JWK — JSON Web Key (RFC 7517)

## En una frase
Define cómo representar una clave criptográfica (y conjuntos de claves, JWK Set) como objeto JSON, para publicar/transportar claves públicas de verificación.

## Contexto / dónde encaja
Es el formato de clave de toda la familia JOSE: lo referencian las cabeceras de [[jose-jws-rfc7515]] (`jwk`, `jku`) y [[jose-jwe-rfc7516]], y el miembro `jwk` de [[cnf-rfc7800]] para el holder binding. Los parámetros concretos por tipo de clave (EC, RSA) los define [[jwa-rfc7518]] §6. En EUDI se usa para distribuir las claves públicas de verificación de la WIA/KA (componentes de la WUA) y de SD-JWT VC y como clave del holder dentro de `cnf`.

## Cómo funciona (lo real, no la teoría)
- Objeto JWK (§4): miembros comunes:
  - `kty` (tipo de clave: `EC`, `RSA`, `oct`) — obligatorio.
  - `use` (`sig` o `enc`), `key_ops` — para qué sirve la clave.
  - `alg` — algoritmo previsto.
  - `kid` — identificador, debe casar con el `kid` de la cabecera JWS/JWE.
  - `x5c`, `x5t`, `x5t#S256`, `x5u` — vinculación con certificados X.509.
- JWK Set (§5): objeto con array `keys`, usado en endpoints tipo `jwks_uri`.
- Parámetros por tipo (en [[jwa-rfc7518]] §6): EC usa `crv`,`x`,`y` (+`d` privada); RSA usa `n`,`e` (+`d`,`p`,`q`...).

## Qué dice la norma vs qué hacemos nosotros
Publicamos solo claves públicas (nunca `d` ni demás material privado, §9.2). El `kid` es nuestro nexo entre el token (header) y la clave del JWK Set.

## Gotchas / cadáveres
- El thumbprint canónico del JWK (identidad estable de la clave) lo define [[jwk-thumbprint-rfc7638]], no este RFC.
- Un JWK Set puede traer varias claves con el mismo `kty`; seleccionar por `kid` + `use`/`alg`, no por posición.

## Preguntas abiertas / sin confirmar
- Confirmar si exponemos `jwks_uri` propio o entregamos la clave vía `x5c` en el token.

## Referencias
- Fuente oficial: RFC 7517 (https://www.rfc-editor.org/rfc/rfc7517)
- Relacionadas: [[jose-jws-rfc7515]], [[jwa-rfc7518]], [[jwk-thumbprint-rfc7638]], [[cnf-rfc7800]]

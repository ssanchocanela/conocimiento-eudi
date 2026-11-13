---
tema: JWK Thumbprint (RFC 7638)
estado: revisado
fuente: "norma: RFC 7638"
version_norma: RFC 7638
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwk, thumbprint, identificador-clave]
capa: curado
id: jwk-thumbprint-rfc7638
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7638", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jwk-rfc7517 }
  - { tipo: referencia, destino: cnf-rfc7800 }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: sd-jwt-rfc9901 }
---

# JWK Thumbprint (RFC 7638)

## En una frase
Define un identificador canónico y reproducible de una clave JWK: el hash (SHA-256) de la representación JSON canónica de sus miembros obligatorios.

## Contexto / dónde encaja
Da una identidad estable a una clave [[jwk-rfc7517]] independiente de miembros opcionales. Se usa como `kid` reproducible y, de forma relevante en EUDI, para el holder binding: el `sub`/identificador del holder o la referencia de clave en `cnf` ([[cnf-rfc7800]]) puede derivarse del thumbprint de la clave pública del holder vinculada a [[sd-jwt-vc]].

## Cómo funciona (lo real, no la teoría)
- Cálculo (§3): construir un JSON **solo** con los miembros obligatorios del `kty`, con las claves en **orden lexicográfico**, sin espacios en blanco, y hacer SHA-256 de su representación UTF-8 (§3.3, §3.4).
- Miembros incluidos (§3.2):
  - EC: `crv`, `kty`, `x`, `y`.
  - RSA: `e`, `kty`, `n`.
  - oct: `k`, `kty`.
- Se excluyen deliberadamente miembros opcionales como `kid`, `use`, `alg` (§3.2.2), para que el resultado no dependa de ellos.
- El resultado suele presentarse en base64url (JWK Thumbprint URI, RFC 9278, fuera de alcance aquí).

## Qué dice la norma vs qué hacemos nosotros
Usamos SHA-256 (el hash por defecto). La canonicalización exacta (orden de claves, sin whitespace) es crítica: cualquier librería que serialice distinto rompe la igualdad del thumbprint.

## Gotchas / cadáveres
- Incluir por error un miembro opcional, o serializar con espacios, cambia el hash y rompe el binding.
- Los números/strings se toman tal cual del JWK (base64url de `x`,`y`,`n`,`e`); normalizaciones de padding cambian el resultado.

## Preguntas abiertas / sin confirmar
- Confirmar si nuestro holder binding usa JWK Thumbprint o `cnf.jwk` completo.

## Referencias
- Fuente oficial: RFC 7638 (https://www.rfc-editor.org/rfc/rfc7638)
- Relacionadas: [[jwk-rfc7517]], [[cnf-rfc7800]], [[sd-jwt-rfc9901]], [[sd-jwt-vc]]

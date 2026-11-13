---
tema: JWE — JSON Web Encryption (RFC 7516)
estado: revisado
fuente: "norma: RFC 7516"
version_norma: RFC 7516
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwe, cifrado, confidencialidad]
capa: curado
id: jose-jwe-rfc7516
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7516", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jose-jws-rfc7515 }
  - { tipo: referencia, destino: jwa-rfc7518 }
  - { tipo: referencia, destino: jwk-rfc7517 }
  - { tipo: referencia, destino: cnf-rfc7800 }
  - { tipo: referencia, destino: jwt-rfc7519 }
---

# JWE — JSON Web Encryption (RFC 7516)

## En una frase
Define cómo cifrar un contenido y empaquetar el resultado en una estructura compacta de cinco segmentos, para confidencialidad (no autenticidad de emisor) de payloads JSON/JWT.

## Contexto / dónde encaja
Es el gemelo "cifrado" de [[jose-jws-rfc7515]] dentro de la familia JOSE. Reutiliza la cabecera JOSE y los algoritmos de [[jwa-rfc7518]] (gestión de clave y cifrado de contenido) y claves [[jwk-rfc7517]]. En EUDI aparece cuando una respuesta/presentación debe viajar cifrada al verificador, y como forma de representar una PoP-key cifrada en [[cnf-rfc7800]] (miembro `jwe`).

## Cómo funciona (lo real, no la teoría)
- Serialización compacta (§3.1, §7.1): cinco segmentos base64url separados por puntos: `header . encrypted_key . iv . ciphertext . auth_tag`.
- JOSE Header (§4): `alg` = algoritmo de gestión de clave (p.ej. ECDH-ES, RSA-OAEP), `enc` = algoritmo de cifrado autenticado del contenido (p.ej. A128GCM, A256GCM).
- Modos de gestión de clave (§5.1, Apéndice A): Key Encryption, Key Wrapping, Direct/Agreement Key Agreement, Direct Encryption.
- Distinción JWS vs JWE (§9): se mira el header; JWE tiene `enc`, JWS no.

## Qué dice la norma vs qué hacemos nosotros
JWE da confidencialidad pero NO autenticidad del emisor; si hace falta ambas, se firma (JWS) y luego se cifra (JWE), en ese orden (ver [[jwt-rfc7519]] §11.2). En nuestro stack el uso principal es puntual (transporte cifrado); la firma de credenciales va por JWS/SD-JWT.

## Gotchas / cadáveres
- `enc` debe ser siempre un cifrado autenticado (AEAD); el tag de autenticación (§5.2) es obligatorio verificarlo antes de usar el plaintext.
- Emparejar fortalezas de `alg` y `enc` (§11.3): no envolver una clave AES-256 con un wrap débil.

## Preguntas abiertas / sin confirmar
- Confirmar si algún flujo EUDI nuestro usa realmente JWE o solo lo contempla el perfil.

## Referencias
- Fuente oficial: RFC 7516 (https://www.rfc-editor.org/rfc/rfc7516)
- Relacionadas: [[jose-jws-rfc7515]], [[jwa-rfc7518]], [[jwk-rfc7517]], [[cnf-rfc7800]]

---
tema: JWA — JSON Web Algorithms (RFC 7518)
estado: revisado
fuente: "norma: RFC 7518"
version_norma: RFC 7518
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwa, algoritmos, firma, cifrado]
capa: curado
id: jwa-rfc7518
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7518", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jose-jws-rfc7515 }
  - { tipo: referencia, destino: jose-jwe-rfc7516 }
  - { tipo: referencia, destino: jwk-rfc7517 }
  - { tipo: referencia, destino: sd-jwt-vc }
---

# JWA — JSON Web Algorithms (RFC 7518)

## En una frase
Registra los valores de los parámetros `alg`/`enc` de JOSE (algoritmos de firma, gestión de clave y cifrado) y los parámetros de clave por tipo (EC, RSA, oct).

## Contexto / dónde encaja
Es la tabla de algoritmos que usan [[jose-jws-rfc7515]] (firma), [[jose-jwe-rfc7516]] (cifrado) y los JWK de [[jwk-rfc7517]]. Fija qué significa `ES256`, `RS256`, etc. En EUDI determina los `alg` admitidos para firmar/verificar la WIA y la Key Attestation (componentes de la WUA) y [[sd-jwt-vc]] (típicamente ECDSA sobre P-256).

## Cómo funciona (lo real, no la teoría)
- Firmas/MAC (§3): `HS256/384/512` (HMAC), `RS256/...` (RSASSA-PKCS1-v1_5), `ES256/384/512` (ECDSA), `PS256/...` (RSASSA-PSS), y `none` (§3.6, sin firma).
- `ES256` (§3.4): ECDSA con curva P-256 y SHA-256 — el caso de uso habitual EUDI.
- Gestión de clave para JWE (§4): RSA-OAEP, ECDH-ES, AES Key Wrap, etc.
- Cifrado de contenido (§5): `A128GCM`/`A256GCM` (AES-GCM), `A128CBC-HS256`... (AES-CBC + HMAC).
- Parámetros de clave (§6): EC → `crv`,`x`,`y`,`d`; RSA → `n`,`e`,`d`,`p`,`q`,...; simétrica → `k`.

## Qué dice la norma vs qué hacemos nosotros
Restringimos el conjunto a algoritmos EC modernos (ES256/ES384). `none` (§3.6) está explícitamente vetado en validación. RSASSA-PKCS1-v1_5 se acepta solo si una contraparte lo impone.

## Gotchas / cadáveres
- ECDSA en JOSE usa la codificación **R||S concatenada** (§3.4), NO DER; los verificadores que esperan DER fallan silenciosamente.
- `alg` y curva deben ser coherentes: `ES256`⇒P-256, `ES384`⇒P-384 (ver gotcha P-384 en despliegues CEBSI).

## Preguntas abiertas / sin confirmar
- Lista exacta de `alg` permitidos por perfil EUDI/ARF en vigor.

## Referencias
- Fuente oficial: RFC 7518 (https://www.rfc-editor.org/rfc/rfc7518)
- Relacionadas: [[jose-jws-rfc7515]], [[jose-jwe-rfc7516]], [[jwk-rfc7517]]

---
tema: JWS — JSON Web Signature (RFC 7515)
estado: revisado
fuente: "norma: RFC 7515"
version_norma: RFC 7515
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jws, firma, jwt, sd-jwt]
capa: curado
id: jose-jws-rfc7515
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7515", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jwt-rfc7519 }
  - { tipo: referencia, destino: sd-jwt-rfc9901 }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: jwk-rfc7517 }
  - { tipo: referencia, destino: jwa-rfc7518 }
  - { tipo: mandatado-por, destino: reg-2025-848 }
requisitos:
  - { id: rfc7515-x5c-orden, en_vigor: true, enunciado: "la cadena x5c va ordenada: el certificado del firmante primero y cada uno certifica al anterior (RFC 7515 4.1.6)" }
---

# JWS — JSON Web Signature (RFC 7515)

## En una frase
Define cómo firmar (o MAC) un contenido y empaquetar firma + cabecera + payload en una estructura compacta `BASE64URL(header).BASE64URL(payload).BASE64URL(firma)`; es la base de todo JWT firmado y de SD-JWT.

## Contexto / dónde encaja
Es el contenedor de firma sobre el que se construyen [[jwt-rfc7519]] (JWT), [[sd-jwt-rfc9901]] (SD-JWT) y por tanto [[sd-jwt-vc]]. La cabecera JOSE referencia la clave de verificación (ver [[jwk-rfc7517]]) y el algoritmo (ver [[jwa-rfc7518]]). En EUDI firma la WIA (Wallet Instance Attestation) y la Key Attestation —que juntas forman la WUA (Wallet Unit Attestation)—, y las credenciales en formato SD-JWT VC.

## Cómo funciona (lo real, no la teoría)
- Serialización compacta (§3.1, §7.1): tres segmentos base64url separados por puntos. Es la que usamos en EUDI (tokens compactos en URLs/headers).
- JOSE Header (§4): parámetros registrados (§4.1):
  - `alg` (§4.1.1): algoritmo de firma, obligatorio.
  - `kid` (§4.1.4): identificador de la clave de verificación.
  - `jwk` (§4.1.3): clave pública embebida en la cabecera.
  - `x5c` (§4.1.6): cadena de certificados X.509 (DER base64) — clave en EUDI para firma mdoc/SD-JWT con cadena de confianza.
  - `x5t`/`x5t#S256` (§4.1.7-8), `jku`/`x5u` (§4.1.2, §4.1.5): referencias por thumbprint o por URL.
  - `typ` (§4.1.9), `cty` (§4.1.10): tipo del token / del contenido.
  - `crit` (§4.1.11): extensiones que el receptor DEBE entender.
- Producción/validación (§5.1-5.2): se firma `ASCII(header) . '.' . BASE64URL(payload)`.

## Qué dice la norma vs qué hacemos nosotros
Nos ceñimos a la serialización compacta y a la identificación de clave vía `x5c` (cadena a trust anchor) y/o `kid`. El `alg` "none" (§10.6, definido en [[jwa-rfc7518]] §3.6) está prohibido en nuestras validaciones.

## Gotchas / cadáveres
- `alg` del header NO debe deducirse del token sin validar contra la clave esperada (ataque de confusión de algoritmo). Fijar el conjunto de `alg` admitidos.
- `x5t` es SHA-1 y está desaconsejado (§10.11); preferir `x5t#S256`.
- Reglas de comparación de strings (§5.3): base64url sin padding; la cabecera se firma como ASCII literal, no re-serializar el JSON.

## Preguntas abiertas / sin confirmar
- Confirmar qué `alg` concretos admite cada verificador EUDI nuestro (ES256/ES384).

## Referencias
- Fuente oficial: RFC 7515 (https://www.rfc-editor.org/rfc/rfc7515)
- Relacionadas: [[jwt-rfc7519]], [[jwa-rfc7518]], [[jwk-rfc7517]], [[sd-jwt-rfc9901]], [[sd-jwt-vc]]

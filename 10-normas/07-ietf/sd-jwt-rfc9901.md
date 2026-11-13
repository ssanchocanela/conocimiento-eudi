---
tema: SD-JWT — Selective Disclosure JWT (RFC 9901)
estado: revisado
fuente: "norma: RFC 9901"
version_norma: RFC 9901
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [sd-jwt, divulgacion-selectiva, holder-binding, credenciales]
capa: curado
id: sd-jwt-rfc9901
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 9901", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jwt-rfc7519 }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: jose-jws-rfc7515 }
  - { tipo: referencia, destino: cnf-rfc7800 }
  - { tipo: referencia, destino: jwk-thumbprint-rfc7638 }
---

# SD-JWT — Selective Disclosure for JWTs (RFC 9901)

## En una frase
Extiende el [[jwt-rfc7519]] para que el emisor firme claims "ocultos" como digests y el holder decida cuáles revelar (Disclosures), con prueba opcional de posesión de clave (Key Binding JWT).

## Contexto / dónde encaja
Es la **base técnica de [[sd-jwt-vc]]**: SD-JWT define el mecanismo de divulgación selectiva y holder binding; SD-JWT VC lo perfila como formato de credencial verificable. El Issuer-signed JWT es un JWS ([[jose-jws-rfc7515]]); el binding usa `cnf` ([[cnf-rfc7800]]). En EUDI es el formato de credencial no-mdoc por defecto (PID y attestations en SD-JWT VC).

## Cómo funciona (lo real, no la teoría)
- Estructura combinada (§4): `<Issuer-signed JWT>~<Disclosure 1>~...~<Disclosure N>~` y, con binding, se añade el KB-JWT al final: `...~<KB-JWT>`. El tilde `~` separa; el `~` final distingue presencia/ausencia de KB-JWT (§4, §4.2).
- Disclosures (§4.2): array `[salt, nombre_claim, valor]` (objeto) o `[salt, valor]` (elemento de array), base64url. Su digest se calcula por hash (§4.2.3).
- Digests en el payload (§4.2.4): array `_sd` con los digests de los claims ocultables; `_sd_alg` (§4.1.1) indica el algoritmo de hash (p.ej. sha-256). Puede haber **decoy digests** (§4.2.5) y disclosures recursivas (§4.2.6).
- Key Binding JWT (§4.3): JWT firmado por la clave del holder (la de `cnf`), con `aud`, `nonce`, `iat` y `sd_hash` (digest del SD-JWT presentado) para ligar la presentación a esa audiencia.
- Verificación (§7): verificar firma del emisor, recomputar digests de cada Disclosure y casarlos con `_sd`, y validar el KB-JWT contra `cnf`.

## Qué dice la norma vs qué hacemos nosotros
Usamos SD-JWT como transporte de SD-JWT VC. El `_sd_alg` es SHA-256. El KB-JWT es obligatorio en presentación para probar posesión (su `sd_hash` + `nonce` + `aud` evitan replay y desvío de audiencia).

## Gotchas / cadáveres
- El `~` final es semántico: su ausencia/presencia cambia si hay KB-JWT (§4). No recortarlo.
- Los digests deben recomputarse **exactamente** sobre el string base64url de la Disclosure, no sobre el JSON re-serializado.
- El payload no debe contener los claims divulgables en claro (solo sus digests en `_sd`); `_sd` y `_sd_alg` son nombres reservados (no usar como claims normales).
- `sd_hash` del KB-JWT se calcula sobre la parte presentada (Issuer-JWT + Disclosures seleccionadas), antes del KB-JWT.

## Preguntas abiertas / sin confirmar
- Confirmar uso de decoy digests en nuestras emisiones (privacidad vs tamaño).

## Referencias
- Fuente oficial: RFC 9901 (https://www.rfc-editor.org/rfc/rfc9901)
- Relacionadas: [[sd-jwt-vc]], [[jwt-rfc7519]], [[jose-jws-rfc7515]], [[cnf-rfc7800]], [[jwk-thumbprint-rfc7638]]

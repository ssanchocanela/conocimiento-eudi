---
tema: CWT (RFC 8392) — CBOR Web Token
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 8392 (IETF)"
version_norma: RFC 8392 (Standards Track, mayo 2018)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [cwt, rfc8392, cbor, cose, claims, jwt, status-list]
capa: curado             # interno | curado
id: cwt-rfc8392
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 8392 (Standards Track, mayo 2018)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cbor-rfc8949 }
  - { tipo: referencia, destino: cose-rfc9052-9053 }
  - { tipo: referencia, destino: token-status-list }
  - { tipo: mandatado-por, destino: reg-2025-848 }
---

# CWT (RFC 8392) — CBOR Web Token

## En una frase
CWT es el **equivalente de JWT pero en CBOR**: claims codificados en CBOR y protegidos con COSE; aparece como representación de la Status List en CBOR y en el ecosistema mdoc.

## Contexto / dónde encaja
- Usa CBOR ([[cbor-rfc8949]]) para los claims y COSE ([[cose-rfc9052-9053]]) para firma/MAC/cifrado.
- La Status List ([[token-status-list]]) se publica también como **Status List Token en CWT** (`typ: statuslist+cwt`), alternativa al JWT.

## Cómo funciona (lo real, no la teoría)
Verbatim (Abstract):
> "CBOR Web Token (CWT) is a compact means of representing claims to be transferred between two parties. The claims in a CWT are encoded in the Concise Binary Object Representation (CBOR), and CBOR Object Signing and Encryption (COSE) is used for added application-layer security protection... CWT is derived from JSON Web Token (JWT) but uses CBOR rather than JSON." (RFC 8392, Abstract)

- **Claims estándar con clave entera** (§4, Tabla 1), verbatim:
  `iss | 1`, `sub | 2`, `aud | 3`, `exp | 4`, `nbf | 5`, `iat | 6`, `cti | 7`.
  (`cti` = CWT ID, byte string; análogo a `jti` de JWT. `exp/nbf/iat` son integer o float.)
- **Protección**: los claims se envuelven en una estructura COSE (p.ej. `COSE_Sign1` para firma, `COSE_Mac0` para MAC).
- **CWT CBOR Tag 61**: marca un objeto como CWT (`61(...)`), opcional según contexto.

## Qué dice la norma vs qué hacemos nosotros
- En la EUDI Wallet, CWT aparece sobre todo como la representación CBOR de la Status List, encajando con el mundo mdoc/COSE. Ver [[token-status-list]].
- (Confirmar si el stack consume Status List Token en CWT, en JWT, o ambos.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Las claves de claim son **enteros** (1..7), no strings: al depurar un CWT no busques `"iss"` sino la clave `1`.
- CWT hereda la semántica de validación de JWT (exp/nbf/iat) pero con la codificación determinista y los riesgos de CBOR ([[cbor-rfc8949]]).
- La firma/MAC es COSE: mismos cuidados de protected/unprotected header que en [[cose-rfc9052-9053]].

## Preguntas abiertas / sin confirmar
- Representación (CWT vs JWT) usada para la Status List en nuestro despliegue. (verificar)

## Referencias
- Fuente oficial: RFC 8392 — "CBOR Web Token (CWT)" (mayo 2018) — https://www.rfc-editor.org/rfc/rfc8392.html
- Base: [[cbor-rfc8949]], [[cose-rfc9052-9053]] · Consumidor: [[token-status-list]]
- Personas que saben de esto: "(por asignar)"

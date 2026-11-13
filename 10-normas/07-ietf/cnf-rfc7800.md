---
tema: cnf — Proof-of-Possession Key Semantics (RFC 7800)
estado: revisado
fuente: "norma: RFC 7800"
version_norma: RFC 7800
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jose, jwt, cnf, pop, holder-binding]
capa: curado
id: cnf-rfc7800
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 7800", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: jwt-rfc7519 }
  - { tipo: referencia, destino: jwk-rfc7517 }
  - { tipo: referencia, destino: jwk-thumbprint-rfc7638 }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: sd-jwt-rfc9901 }
  - { tipo: referencia, destino: jose-jwe-rfc7516 }
---

# cnf — Confirmation / Proof-of-Possession Key (RFC 7800)

## En una frase
Define el claim `cnf` (confirmation) de un JWT para declarar la clave de prueba de posesión (PoP) que el presentador debe demostrar que controla: es el mecanismo de **holder binding**.

## Contexto / dónde encaja
Es el puente entre una atestación/credencial [[jwt-rfc7519]] y la clave del holder: el emisor pone en `cnf` la clave pública del holder (como [[jwk-rfc7517]] o su [[jwk-thumbprint-rfc7638]]), y el holder prueba posesión firmando algo con la privada. En EUDI es el núcleo del binding de [[sd-jwt-vc]] (el `cnf` va en el Issuer-signed JWT y el KB-JWT de [[sd-jwt-rfc9901]] prueba la posesión) y de Key/Wallet attestations.

## Cómo funciona (lo real, no la teoría)
- Claim `cnf` (§3.1): objeto JSON con **exactamente uno** de los miembros de confirmación (§3).
- Miembros (§3.2-3.5):
  - `jwk` (§3.2): clave pública del holder embebida (caso habitual EUDI, clave asimétrica).
  - `jwe` (§3.3): clave simétrica de PoP cifrada (ver [[jose-jwe-rfc7516]]).
  - `kid` (§3.4): referencia a una clave acordada por otro canal.
  - `jku` (§3.5): URL a la clave.
- Regla clave (§3.1): `cnf` representa una **única** clave PoP; a lo sumo uno de `jwk`/`jwe`/`jku`.

## Qué dice la norma vs qué hacemos nosotros
Usamos `cnf.jwk` con clave EC pública del holder. La prueba de posesión en presentación la aporta el KB-JWT de SD-JWT (firmado por la clave de `cnf`), no este RFC directamente.

## Gotchas / cadáveres
- `cnf` NO debe llevar material privado; solo la parte pública.
- Un solo método por `cnf`: mezclar `jwk` y `kid` es inválido.
- El verificador debe comprobar que la firma del KB-JWT valida contra la clave de `cnf` del Issuer-signed JWT (encadenar el binding de extremo a extremo).

## Preguntas abiertas / sin confirmar
- Si en algún flujo usamos `cnf` por thumbprint (`kid`) en vez de `jwk` completo.

## Referencias
- Fuente oficial: RFC 7800 (https://www.rfc-editor.org/rfc/rfc7800)
- Relacionadas: [[jwt-rfc7519]], [[jwk-rfc7517]], [[jwk-thumbprint-rfc7638]], [[sd-jwt-rfc9901]], [[sd-jwt-vc]]

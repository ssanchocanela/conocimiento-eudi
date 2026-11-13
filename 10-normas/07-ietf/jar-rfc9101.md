---
tema: JAR (RFC 9101) — JWT-Secured Authorization Request
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 9101 (IETF OAuth WG)"
version_norma: RFC 9101 (ago 2021, Proposed Standard)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [jar, request-object, jwt, oauth, integridad, ietf]
capa: curado             # interno | curado
id: jar-rfc9101
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 9101 (ago 2021, Proposed Standard)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: par-rfc9126 }
  - { tipo: referencia, destino: oauth2-familia }
  - { tipo: referencia, destino: haip }
---

# JAR (RFC 9101) — JWT-Secured Authorization Request

## En una frase
Permite enviar los parámetros de la *authorization request* dentro de un **JWT firmado** (el *Request Object*) en lugar de como parámetros sueltos en la URL, dando **integridad y autenticidad** (y opcionalmente cifrado) a la petición.

## Contexto / dónde encaja
- Base conceptual del *Request Object* que usan [[openid4vci]] y OID4VP; en la práctica EUDI el Request Object viaja **por referencia** vía [[par-rfc9126]] (el cliente lo *empuja* y recibe un `request_uri`).
- Resuelve dos problemas (§1): parámetros manipulables en el *front channel* y URLs demasiado largas para algunos navegadores/móviles.
- Ver índice [[oauth2-familia]].

## Cómo funciona (lo real, no la teoría)
- **Request Object** (§4): JWT cuyos *claims* son los parámetros OAuth (`response_type`, `client_id`, `scope`, `redirect_uri`, `code_challenge`…), firmado (JWS) por el cliente; puede además cifrarse (JWE).
- Dos modos de pasarlo (§5):
  - **`request`** (§5.1): el JWT completo, *by value*, en el parámetro.
  - **`request_uri`** (§5.2): una URI *by reference* desde donde el AS lo recupera — el modo que habilita PAR.
- **Validación** (§6): el AS verifica firma, `iss`/`aud`, vigencia y que los parámetros del Request Object prevalecen sobre los que vayan sueltos.

## Qué dice la norma vs qué hacemos nosotros
- En EUDI el Request Object no se manda *by value* en la URL del navegador, sino *by reference* tras un PAR (ver [[par-rfc9126]]): se obtiene el mismo valor de integridad sin exponer la carga.
- (Por completar: algoritmo de firma del Request Object exigido por el perfil y si se usa cifrado.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Precedencia**: los claims del Request Object **ganan** a los parámetros OAuth de la query (§6.3). Si duplicas `scope` fuera y dentro con valores distintos, manda el de dentro; fuente clásica de "¿por qué ignora mi parámetro?".
- `request` y `request_uri` son **mutuamente excluyentes** en una misma petición.
- JAR firma la *petición*, no liga el token a ninguna clave (eso es DPoP) ni autentica al cliente por sí solo (eso es client auth / attestation).

## Preguntas abiertas / sin confirmar
- Si el perfil del proyecto admite Request Object *by value* o exige siempre PAR (sin confirmar).

## Referencias
- Fuente oficial: https://www.rfc-editor.org/rfc/rfc9101 — §4 (Request Object), §5 (request / request_uri), §6 (validación).
- Relacionado: [[par-rfc9126]], [[oauth2-familia]], [[openid4vci]], [[haip]].
- Personas que saben de esto: "(por asignar)".

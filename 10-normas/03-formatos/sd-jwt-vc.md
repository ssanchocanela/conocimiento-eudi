---
tema: SD-JWT VC (IETF) — credencial verificable basada en SD-JWT
estado: borrador          # borrador | revisado | curado
fuente: "norma: draft-ietf-oauth-sd-jwt-vc-26 + RFC 9901"
version_norma: "draft-ietf-oauth-sd-jwt-vc-26 (base: SD-JWT = RFC 9901)"
actualizado: 2026-11-12
responsable: (por asignar)
tags: [sd-jwt-vc, sd-jwt, selective-disclosure, ietf, formatos, jwt]
capa: curado             # interno | curado
id: sd-jwt-vc
node_type: Estandar
in_force: true
provenance: { instrumento: "draft-ietf-oauth-sd-jwt-vc-26 (base: SD-JWT = RFC 9901)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
  - { tipo: usa, destino: sd-jwt-rfc9901 }
  - { tipo: usa, destino: cnf-rfc7800 }
---

# SD-JWT VC (IETF) — credencial verificable basada en SD-JWT

## En una frase
SD-JWT VC es el formato de credencial verificable **basado en texto (JWT)** con **divulgación selectiva**, definido por el grupo OAuth del IETF; es una de las dos familias de formato de la EUDI Wallet (la otra es mdoc, ver [[iso-18013-5-mdoc-mdl]]), típica para PID y atestados "no documento-físico".

## Contexto / dónde encaja
- **Dos especificaciones en capas:**
  - **SD-JWT (base)**: el mecanismo genérico de divulgación selectiva sobre un payload JWS. Ya es **RFC 9901** ("Selective Disclosure for JSON Web Tokens (SD-JWT)", noviembre 2025, Standards Track / Proposed Standard).
  - **SD-JWT VC**: perfila SD-JWT para **credenciales verificables** (tipo de credencial `vct`, metadatos, binding del holder, reglas de confianza del emisor). Es el **draft-ietf-oauth-sd-jwt-vc** (Internet-Draft activo).
- En la EUDI Wallet convive con mdoc; OpenID4VCI emite y OpenID4VP presenta ambos formatos. SD-JWT VC es el formato "JSON/JWT" frente al "CBOR/COSE" de mdoc.

## Cómo funciona (lo real, no la teoría)
Anatomía de un SD-JWT VC (serialización por concatenación con `~`):

```
<SD-JWT (JWS)>~<Disclosure 1>~<Disclosure 2>~...~<KB-JWT (opcional)>
```

- **SD-JWT (el JWS del emisor)**: un JWT firmado por el emisor. En el payload, los claims divulgables selectivamente **no aparecen en claro**; en su lugar hay un array `_sd` con los **digests** de las disclosures (y `_sd_alg` indica el hash). Claims no selectivos (p.ej. `iss`, `vct`, `exp`, `cnf`) van en claro.
- **Disclosures**: por cada claim divulgable, una cadena base64url que codifica `[salt, nombre_claim, valor]` (o `[salt, valor]` para elementos de array). El holder **envía solo las disclosures que quiere revelar**; el verificador recalcula el digest de cada una y lo busca en `_sd`. Lo que no se envía, no se revela, y el verificador no puede reconstruirlo.
- **Holder binding (key binding)**: el claim `cnf` del SD-JWT lleva la clave pública del holder. En la presentación se añade un **KB-JWT** (Key Binding JWT) firmado por el holder sobre un `nonce`/`aud` y un hash (`sd_hash`) de lo presentado; prueba posesión de la clave, análogo al device binding de mdoc.
- **`vct` (Verifiable Credential Type)**: identifica el tipo de credencial y permite descubrir sus metadatos/esquema. Verbatim (draft-26 §2.2.2.1): *"This specification defines the new JWT claim vct... Its value MUST be a case-sensitive string serving as an identifier for the type of the SD-JWT VC. The vct value MUST be a Collision-Resistant Name as defined in Section 2 of [RFC7515]."*
- La divulgación selectiva es **opcional**: un SD-JWT VC puede no tener claims divulgables (sin disclosures).

**Citas verbatim de requisitos clave (draft-26):**
- Media type (§2.1), verbatim: *"Where a media type is used to identify an SD-JWT VC compliant with this specification, it MUST be application/dc+sd-jwt, where the base subtype name dc stands for \"digital credential\"."* Y `typ` (§2.2.1 JOSE Header): *"typ value MUST use dc+sd-jwt."*
- `cnf` para key binding (§2.2.2.3 Registered JWT Claims), verbatim: *"cnf: OPTIONAL unless cryptographic Key Binding is to be supported, in which case it is REQUIRED..."* (confirmation method, §3.2 de [RFC7800]).

## Qué dice la norma vs qué hacemos nosotros
- **Draft, no RFC**: SD-JWT VC sigue siendo un Internet-Draft; conviene fijar el **número de revisión** contra el que validamos, porque entre versiones cambian nombres y reglas. La base (SD-JWT = RFC 9901) sí está estabilizada.
- (Completar con el `vct` usado para el PID, los metadatos de tipo y el perfil de hash/algoritmos de firma adoptados.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Cambio de título del draft**: desde la v15 (feb 2026) el título pasó de "Verifiable Credentials" a **"SD-JWT-based Verifiable Digital Credentials"**. Mismo documento, no te despistes al citarlo.
- **Cambio de media type / `typ`**: en draft-26 el tipo es **`application/dc+sd-jwt`** y `typ: dc+sd-jwt` (`dc` = "digital credential"). Material antiguo usa `vc+sd-jwt`; verificadores y emisores deben alinearse al valor nuevo o la validación de `typ` falla.
- La base SD-JWT **ya no es draft**: es **RFC 9901** (nov 2025). Citar la base como draft es un error habitual en material antiguo.
- El `sd_hash` del KB-JWT se calcula sobre la **concatenación exacta** de SD-JWT + disclosures presentadas; cualquier reordenación o separador mal puesto rompe la verificación del binding.
- Los **digests en `_sd` deben ir ordenados/sin revelar correspondencia**; no incluir la disclosure correspondiente en claro, o se pierde el sentido de la divulgación selectiva.
- Es **texto** (base64url/JSON): legible y "grepeable", a diferencia de mdoc.

## Preguntas abiertas / sin confirmar
- Revisión exacta de SD-JWT VC contra la que valida nuestro stack (la más reciente localizada es **draft-26, 6 nov 2026**; estado "Active"). (verificar la que usamos nosotros)
- Milestone de envío a IESG / cuándo pasará a RFC. (sin confirmar)
- `vct` y metadatos de tipo concretos del PID europeo en nuestro despliegue. (pendiente)

## Referencias
- Fuente oficial (VC): draft-ietf-oauth-sd-jwt-vc — "SD-JWT-based Verifiable Digital Credentials (SD-JWT VC)" — https://datatracker.ietf.org/doc/draft-ietf-oauth-sd-jwt-vc/ (rev. más reciente localizada: 26, 2026-11-06)
- Fuente oficial (base): RFC 9901 — "Selective Disclosure for JSON Web Tokens (SD-JWT)" — https://www.rfc-editor.org/rfc/rfc9901.html (nov 2025, Proposed Standard)
- Repo WG: https://github.com/oauth-wg/oauth-sd-jwt-vc
- Formato hermano: [[iso-18013-5-mdoc-mdl]] (mdoc/CBOR)
- Personas que saben de esto: (por asignar)

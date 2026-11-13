---
tema: Trust Anchor Format (RFC 5914) — representación de anclas de confianza
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 5914 (IETF)"
version_norma: RFC 5914 (Standards Track, junio 2010)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust-anchor, rfc5914, pki, x509, confianza, taf]
capa: curado             # interno | curado
id: trust-anchor-rfc5914
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 5914 (Standards Track, junio 2010)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: x509-rfc5280 }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: access-certificates-y-registros }
---

# Trust Anchor Format (RFC 5914) — representación de anclas de confianza

## En una frase
RFC 5914 define **cómo se representa un trust anchor** (ancla de confianza): no solo una clave pública, sino clave + datos asociados que **acotan para qué es autoritativa** esa ancla.

## Contexto / dónde encaja
- Un trust anchor es el punto de partida de la validación de ruta X.509 ([[x509-rfc5280]] §6.1).
- Formaliza las anclas que alimentan el modelo de confianza EUDI ([[modelo-confianza-eudi]]) y las trusted lists ([[etsi-119-612-trusted-lists]]).

## Cómo funciona (lo real, no la teoría)
Verbatim (Abstract):
> "A trust anchor is an authoritative entity represented by a public key and associated data. The public key is used to verify digital signatures, and the associated data is used to constrain the types of information or actions for which the trust anchor is authoritative." (RFC 5914, Abstract)

- **Tres formas de representar un ancla** (`TrustAnchorChoice`, §3), verbatim:
  > `TrustAnchorChoice ::= CHOICE { certificate Certificate, tbsCert [1] EXPLICIT TBSCertificate, taInfo [2] EXPLICIT TrustAnchorInfo }`
  - `certificate`: un certificado X.509 completo (típico: CA raíz autofirmada).
  - `tbsCert`: solo el TBSCertificate (sin firma, p.ej. ancla sin autofirma).
  - `taInfo`: estructura dedicada `TrustAnchorInfo`.
- **`TrustAnchorInfo` (§2):** `version`, `pubKey` (SubjectPublicKeyInfo), `keyId` (KeyIdentifier), `taTitle` OPTIONAL, `certPath` (`CertPathControls`) OPTIONAL, `exts` OPTIONAL, `taTitleLangTag` OPTIONAL.
- **`CertPathControls`** permite imponer restricciones sobre las rutas que esa ancla puede validar (nombre, políticas, name/policy constraints, exts) — reemplazan/añaden a lo que haría un certificado raíz.
- **`TrustAnchorList ::= SEQUENCE SIZE (1..MAX) OF TrustAnchorChoice`**: conjunto de anclas.

## Qué dice la norma vs qué hacemos nosotros
- EUDI gestiona sus anclas mayoritariamente como **certificados** (CA raíces) publicados en trusted lists ETSI, más que como `taInfo` con `CertPathControls`. Ver [[etsi-119-612-trusted-lists]], [[access-certificates-y-registros]].
- (Confirmar si algún componente consume `TrustAnchorInfo`/`CertPathControls` o solo certificados.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Un trust anchor **no es solo una clave**: los `CertPathControls`/exts pueden restringir su alcance; ignorarlos amplía la confianza más de lo previsto.
- `tbsCert` (ancla sin firma) existe precisamente para anclas que no son certificados autofirmados; no confundir con un certificado incompleto.
- La seguridad del sistema depende de **cómo se gestionan** las anclas (ver Trust Anchor Management Requirements), no solo de su formato.

## Preguntas abiertas / sin confirmar
- Si en nuestro stack las anclas se modelan alguna vez como `taInfo`/`CertPathControls` o siempre como certificados en trusted lists. (verificar)

## Referencias
- Fuente oficial: RFC 5914 — "Trust Anchor Format" (junio 2010) — https://www.rfc-editor.org/rfc/rfc5914.html
- Relacionadas: [[x509-rfc5280]], [[modelo-confianza-eudi]], [[etsi-119-612-trusted-lists]], [[access-certificates-y-registros]]
- Personas que saben de esto: "(por asignar)"

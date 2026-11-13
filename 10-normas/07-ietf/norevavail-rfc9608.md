---
tema: NoRevAvail (RFC 9608) — certificados sin información de revocación
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 9608 (IETF)"
version_norma: RFC 9608 (Standards Track, junio 2024; actualiza RFC 5280)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [norevavail, rfc9608, x509, revocacion, short-lived, pki, rfc5280]
capa: curado             # interno | curado
id: norevavail-rfc9608
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 9608 (Standards Track, junio 2024; actualiza RFC 5280)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: x509-rfc5280 }
  - { tipo: referencia, destino: token-status-list }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
---

# NoRevAvail (RFC 9608) — certificados sin información de revocación

## En una frase
RFC 9608 define la extensión de certificado **`noRevAvail`**, que indica que la CA **no publicará información de revocación** para ese certificado, de modo que el verificador **omite la comprobación de revocación**; pensada para certificados de vida corta.

## Contexto / dónde encaja
- **Actualiza RFC 5280** ([[x509-rfc5280]]): modifica el algoritmo de validación de ruta para saltarse la comprobación de revocación cuando la extensión está presente.
- Relevante para certificados de emisor/verificador de vida corta en el ecosistema EUDI, donde CRL/OCSP no tienen sentido.

## Cómo funciona (lo real, no la teoría)
Verbatim (Abstract):
> "This specification defines the noRevAvail certificate extension so that a relying party can readily determine that the CA does not publish revocation information for the certificate, and it updates the certification path validation algorithm defined in RFC 5280 so that revocation checking is skipped when the noRevAvail certificate extension is present." (RFC 9608, Abstract)

- **Definición de la extensión (§2):**
  - `name: id-ce-noRevAvail`, `OID { id-ce 56 }`, `syntax NULL` (DER `0500`H), `criticality MUST be FALSE`.
  > "When present, conforming CAs MUST mark this extension as non-critical." (§2)
  > "This extension MUST NOT be present in CA public key certificates." (§2)
- **Restricciones si está presente (§3):** el certificado NO debe incluir `BasicConstraints` con cA=TRUE, ni `CRLDistributionPoints`, ni `Freshest CRL`, ni un `AuthorityInfoAccess` con accessMethod `id-ad-ocsp`.
  > "If any of the above are violated in a certificate, then the relying party MUST consider the certificate invalid." (§3)

## Qué dice la norma vs qué hacemos nosotros
- Permite emitir certificados de vida corta **sin montar CRL/OCSP** y que el verificador lo acepte sin intentar revocación. Encaja con perfiles de certificado de corta duración.
- (Confirmar si algún perfil de certificado de nuestro emisor/verificador usa `noRevAvail` y si el verificador respeta el salto de revocación.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Extensión **no crítica**: un verificador que no la entienda la ignora y podría buscar una CRL/OCSP que nunca tendrá entrada para ese cert.
- **Incompatible con CA certs**: `noRevAvail` nunca va en certificados de CA; y es excluyente con CRL DP / Freshest CRL / OCSP AIA.
- Es alternativa semántica a `ocsp-nocheck`, pero con efecto distinto en el algoritmo de validación.

## Preguntas abiertas / sin confirmar
- Uso real de `noRevAvail` en los perfiles de certificado del despliegue y soporte del verificador. (verificar)

## Referencias
- Fuente oficial: RFC 9608 — "No Revocation Available for X.509 Public Key Certificates" (junio 2024) — https://www.rfc-editor.org/rfc/rfc9608.html
- Actualiza: [[x509-rfc5280]] · Relacionada: [[token-status-list]] (otro mecanismo de estado), [[perfiles-certificado-etsi]]
- Personas que saben de esto: "(por asignar)"

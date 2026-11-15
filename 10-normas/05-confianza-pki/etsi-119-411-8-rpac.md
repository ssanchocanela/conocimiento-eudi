---
tema: ETSI TS 119 411-8 — Access Certificate Policy para relying parties del wallet EUDI (WRPAC)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 411-8 v1.1.1 (2025-10)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, rpac, relying-party, access-certificate, etsi, 119411-8, eudi, eidas2]
capa: curado
id: etsi-119-411-8-rpac
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 411-8 v1.1.1 (2025-10)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-411-1 }
  - { tipo: referencia, destino: etsi-319-411-2 }
  - { tipo: referencia, destino: etsi-319-401 }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: mandatado-por, destino: reg-2026-1730 }
---

# ETSI TS 119 411-8 — Políticas de certificado de acceso de relying parties EUDI (WRPAC)

## En una frase
Define las **políticas de certificado y los requisitos de contenido** para los
**certificados de acceso de wallet-relying parties** (WRPAC): los certificados que, emitidos
por un proveedor designado y supervisado por un Estado miembro, autentican a una relying
party ante el wallet EUDI cuando solicita atributos.

## Contexto / dónde encaja
Es la pieza EUDI-específica de la familia 319 411: **hereda** NCP de [[etsi-319-411-1]] y,
en variante cualificada, QCP de [[etsi-319-411-2]] (ambas sobre [[etsi-319-401]]). Los
atributos del certificado se derivan del **registro** de relying parties especificado en
[[etsi-119-475-rp-registration]]. Encaja con [[access-certificates-y-registros]] y
[[modelo-confianza-eudi]]; el perfil técnico del certificado sale de EN 319 412-1
([[perfiles-certificado-etsi]]).

## Alcance (clause 1)
> "The present document specifies requirements for qualified and non-qualified certificates
> for electronic seals/signatures for wallet-relying party access certificates to be used
> by wallet-relying parties aiming to meet the needs of eIDAS2 and implementing acts,
> especially CIR (EU) 2025/848 on the access certificates for wallet-relying parties."

No impone requisitos sobre el funcionamiento de las Autoridades Competentes que registran y
supervisan a las relying parties (eso es el acto de registro + TS 119 475).

## Estructura: las cuatro políticas (cláusula 5.5 y 5.3)
Un WRPAC puede emitirse bajo una de cuatro políticas, con OID bajo el arco nuevo
`...etsi(0) eudiwrp(194118) policy-identifiers(1) ...`:
- **NCP-n-eudiwrp** — no cualificado, persona física, para **firma** electrónica avanzada
  (OID `...ncp-natural(1)`). "based on NCP".
- **NCP-l-eudiwrp** — no cualificado, persona jurídica, para **sello** electrónico avanzado
  (OID `...ncp-legal(2)`). "based on NCP".
- **QCP-n-eudiwrp** — cualificado, persona física (OID `...qcp-natural(3)`).
- **QCP-l-eudiwrp** — cualificado, persona jurídica (OID `...qcp-legal(4)`).

## Requisitos normativos clave (lo que un validador comprueba)
- **Herencia de política** (5.1): `OVR-5.1-04 [NCP-n-eudiwrp][NCP-l-eudiwrp]`: "All policy
  requirements relevant to wallet-relying party access certificates [...] defined for NCP
  shall be applied as specified in ETSI EN 319 411-1"; `OVR-5.1-02 [QCP-n-eudiwrp]`: aplica
  QCP-n de EN 319 411-2.
- **Policy identifier en el certificado** (6.6.1): `GEN-6.6.1-03 [CHOICE]`: "The certificate
  shall include at least one of the following policy identifiers" (el OID eudiwrp
  correspondiente y/o un OID del TSP).
- **organizationIdentifier obligatorio** (6.6.1): `GEN-6.6.1-05`: "The organizationIdentifier
  field shall be present and be encoded as specified in ETSI EN 319 412-1 clause 5.1.4"
  (con el código de país, usando "EL" para Grecia).
- **cpsURI** (6.6.1): `GEN-6.6.1-06`: "The cpsURI under Certificate policies shall indicate
  a URL where the CPS of the provider of wallet-relying party access certificates is."
- **Información de contacto de la RP** (6.6.1): `GEN-6.6.1-07 [CHOICE]`: al menos uno de
  website / teléfono / email, **en el SAN** (Subject Alternative Name) codificado como
  `uniformResourceIdentifier`, `otherName` (id-at-telephoneNumber) o `rfc822Name`.
- **Trazabilidad al registro** (6.6.1): `GEN-6.6.1-10`: "The wallet relying party access
  certificates attributes shall be derived from the information held in the register as
  specified in clause 5.1.2 of ETSI TS 119 475" → los datos del WRPAC vienen del registro,
  no los inventa el emisor.
- **Identidad del suscriptor** (6.2.2): `REG-6.2.2-01` aplica los requisitos de 319 411-1
  cláusula 6.2.2 (o prácticas confirmadas como equivalentes) para verificar a la RP.

## Qué dice la norma vs qué hacemos nosotros
- Para un **verifier/wallet** es la norma que dice **cómo luce y qué garantiza** el
  certificado que presenta una relying party: policy OID eudiwrp, organizationIdentifier,
  contacto en SAN, cpsURI y atributos derivados del registro nacional.
- En nuestros despliegues (CEBSI/EUDIPLO) el WRPAC es el certificado de cliente/verifier que
  el wallet valida; los mocks de trust-chain deben respetar estos campos para que la
  validación no falle (ver gotchas CEBSI sobre trust_lists/chain).

## Qué acto/ARF la referencia
- Implementa **CIR (UE) 2025/848** (registro y certificados de acceso de wallet-relying
  parties), complementada por **CIR (UE) 2026/1730**. Es la norma ETSI de referencia para
  WRPAC en el ARF (modelo de confianza de relying parties). Depende de
  [[etsi-119-475-rp-registration]] (TS 119 475) para los atributos de registro y de EN 319
  412-1 para el perfil. Los trust anchors de los proveedores de WRPAC se publican vía
  Trusted Lists (TS 119 612, ver [[etsi-119-612-trusted-lists]]).

## Gotchas / cadáveres
- OID nuevo y poco difundido: el arco **`eudiwrp(194118)`** es específico de esta parte;
  si un parser no lo reconoce como policy OID válido, el WRPAC puede rechazarse por política.
- El **contacto va en el SAN**, no en el subject DN: buscarlo en el sitio equivocado es
  causa de falso negativo en validación/over-asking.
- `organizationIdentifier` es **obligatorio** (`GEN-6.6.1-05`): un WRPAC sin él no es
  conforme; cuidado con los mocks que lo omiten.
- Dos niveles de aseguramiento conviven (NCP vs QCP eudiwrp): no asumir que todo WRPAC es
  cualificado — la mayoría en piloto serán NCP-*-eudiwrp.

## Preguntas abiertas / sin confirmar
- Qué política eudiwrp usará el/los proveedor(es) de WRPAC de nuestro Estado miembro en
  producción (NCP vs QCP) y cómo se cablea su trust anchor en nuestros verifiers.
- Fecha efectiva del despliegue del AS de presentación / supervisión de RP (ver nota PDI
  POR: ~2026-10).

## Referencias
- Fuente oficial: ETSI TS 119 411-8 v1.1.1 (2025-10), "ESI; Policy and security
  requirements for Trust Service Providers issuing certificates; Part 8: Access Certificate
  Policy for EUDI Wallet Relying Parties".
  https://www.etsi.org/deliver/etsi_TS/119400_119499/11941108/
- CIR (UE) 2025/848 (registro de wallet-relying parties) + CIR (UE) 2026/1730.
- Fichas relacionadas: [[etsi-319-411-1]], [[etsi-319-411-2]], [[etsi-119-475-rp-registration]],
  [[access-certificates-y-registros]], [[etsi-119-612-trusted-lists]], [[modelo-confianza-eudi]].
- Material interno: notas CEBSI (mocks trust-chain; trust_lists shape en verifier-mdoc).
- Personas que saben de esto: "(por asignar)".

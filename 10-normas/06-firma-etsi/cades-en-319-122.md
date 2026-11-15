---
tema: CAdES — ETSI EN 319 122-1 (firmas CMS avanzadas)
estado: revisado
fuente: norma
version_norma: ETSI EN 319 122-1 V1.3.1 (2023-06)  # Part 1: "Building blocks and CAdES baseline signatures"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, cades, cms, qes, eudi]
capa: curado
id: cades-en-319-122
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 122-1 V1.3.1 (2023-06)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: asic-en-319-162 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: mandatado-por, destino: reg-2024-2979 }
---

# CAdES — ETSI EN 319 122-1 (CAdES, firmas CMS avanzadas)

## En una frase
CAdES es el perfil ETSI de firma electrónica avanzada construido sobre **CMS (Cryptographic Message Syntax, RFC 5652)**: la firma binaria clásica (PKCS#7/CMS) enriquecida con atributos firmados y no firmados que le dan validez a largo plazo y encaje eIDAS.

> Verbatim (cláusula 1 Scope): "CAdES signatures are built on CMS signatures [7], by incorporation of signed and unsigned attributes, which fulfil certain common requirements (such as the long term validity of digital signatures, for instance) in a number of use cases."
> Verbatim (4.1): "CAdES signatures shall build on Cryptographic Message Syntax (CMS), as defined in IETF RFC 5652 [7], by incorporation of signed and unsigned attributes as defined in clause 5.1."

## Contexto / dónde encaja
Miembro "binario/CMS" de la familia AdES, junto a [[xades-en-319-132]] (XML), [[pades-en-319-142]] (PDF) y [[jades-119-182-1]] (JSON). Es el formato que a menudo se empaqueta dentro de contenedores [[asic-en-319-162]] (ASiC) y el que subyace a bastantes firmas de documentos y sellos. Procedimientos de creación/augmentación/validación **fuera de alcance**, en [[creacion-validacion-en-319-102-1]].

> Verbatim (Scope): "Procedures for creation, augmentation and validation of CAdES digital signatures are out of scope and specified in ETSI EN 319 102-1 [i.5]."
> Verbatim (NOTE del Scope): CAdES "aim at supporting electronic signatures, advanced electronic signatures, qualified electronic signatures, electronic seals, advanced electronic seals, and qualified electronic seals as per Regulation (EU) No 910/2014."

**Uso en EUDI (Annex IV del Reg. de Ejecución (UE) 2024/2979):** para la firma/sello de la propia wallet, **PAdES es obligatorio**; XAdES, JAdES y **CAdES opcionales**. En el core EUDI el peso recae en JOSE/COSE y JAdES; CAdES aparece sobre todo para **interoperar con firmas/sellos legados** o con **contenedores ASiC** que lo usen.

## Estructura de la norma (multiparte)
- **EN 319 122-1** — *Building blocks and CAdES baseline signatures* (esta ficha). Define la sintaxis ASN.1 de los atributos y los niveles baseline.
- **EN 319 122-2** — *Extended CAdES signatures*. Perfiles extendidos más allá del baseline.

## Cómo funciona (lo real, no la teoría)
- **Objeto base**: la estructura `SignedData` de CMS.
  > Verbatim (4.4): "The SignedData type shall be as defined in CMS (IETF RFC 5652 [7], clause 5.1)." La versión de CMS se fija según la cláusula 5.1 de RFC 5652 (p. ej. 3 si hay `certificates` y ciertos atributos; si no, 1).
- **Atributos firmados básicos** (cláusula 5.1/5.2), heredados de CMS/ESS:
  - `content-type` — "shall be as defined in CMS (IETF RFC 5652 [7], clause 11.1)."
  - `message-digest` — "shall be as defined in CMS (IETF RFC 5652 [7], clause 11.2)."
  - `signing-time`, y la referencia al certificado firmante vía `signing-certificate` (ESS, RFC 2634) o `signing-certificate-v2` (RFC 5035).
  - `signature-policy-identifier`, `signer-attributes-v2`, `cms-algorithm-protection`.
- **Atributos no firmados clave** (longevidad):
  - `signature-time-stamp` — "shall be an unsigned attribute ... shall encapsulate one time-stamp token computed on the digital signature value for a specific signer." (base de B-T)
  - Atributos de validación (`complete-certificate-references`, respuestas OCSP/CRL) para B-LT.
  - `archive-time-stamp-v3` (ATSv3) para B-LTA.
- **Firma adjunta o detached**: CAdES puede encapsular los datos (`eContent` presente) o ser detached (eContent ausente).
- **Niveles baseline** — exactamente cuatro, incrementales (cada uno cubre lo de los inferiores):
  > Verbatim (6.1): "Clause 6 defines four levels of CAdES baseline signatures ... namely:"
  - **CAdES-B-B** — "B-B level provides requirements for the incorporation of signed and some unsigned attributes when the signature is actually generated."
  - **CAdES-B-T** — "B-T level provides requirement for the generation and inclusion, for an existing signature, of a trusted token proving that the signature itself actually existed at a certain date and time."
  - **CAdES-B-LT** — "B-LT level provides requirements for the incorporation of all the material required for validating the signature ... This level aims to tackle the long term availability of the validation material."
  - **CAdES-B-LTA** — "B-LTA level provides requirements for the incorporation of time-stamp tokens that allow validation of the signature long time after its generation."

## Qué dice la norma vs qué hacemos nosotros
- (Por completar con lo real del proyecto). En EUDI el peso recae en JOSE/COSE y JAdES; CAdES solo entraría al interoperar con firmas/sellos legados o con ASiC que lo use (sellado de tiempo, archivado).

## Gotchas / cadáveres
- La versión **vigente de la Part 1 es V1.3.1 (2023-06)**, no la vieja V1.2.1 (2021). Citar la correcta.
- "CAdES" ≠ un simple PKCS#7/CMS: sin los atributos AdES (al menos los de B-B: p. ej. `signing-certificate-v2`) no es CAdES.
- El `archive-time-stamp` **v3 (ATSv3)** es el del baseline actual; el `archive-time-stamp` (ATSv2) del Annex A es legado — no mezclar al generar B-LTA.
- La versión de la Part 2 en fuentes secundarias aparece como V1.1.1; confirmar en etsi.org si hay revisión posterior. Marcado "(sin confirmar)".

## Preguntas abiertas / sin confirmar
- Versión definitiva y vigente de EN 319 122-2 (Extended CAdES). "(sin confirmar)".
- ¿Se usa CAdES en algún punto de nuestra cadena (sellado de tiempo, ASiC)? Verificar.

## Referencias
- Fuente oficial: ETSI EN 319 122-1 V1.3.1 (2023-06) — Part 1: "Building blocks and CAdES baseline signatures"; y EN 319 122-2 (Extended). Portal ETSI (https://www.etsi.org/standards) búsqueda "319 122".
- Base técnica: IETF RFC 5652 (CMS); ESS RFC 2634 / RFC 5035; sellos RFC 3161.
- Marco EUDI: Reg. de Ejecución (UE) 2024/2979, Annex IV (formatos de firma de la wallet).
- Relacionadas: [[asic-en-319-162]], [[creacion-validacion-en-319-102-1]], [[jades-119-182-1]], [[xades-en-319-132]], [[pades-en-319-142]]

---
tema: CB-AdES — ETSI TS 119 152-1 (firmas avanzadas CBOR/COSE)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 152-1 V1.1.1 (2026-03)  # Part 1: "Building blocks and CB-AdES baseline signatures"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, cb-ades, cbor, cose, mdoc, pid, x5chain, eudi]
capa: curado
id: etsi-119-152-1-cb-ades
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 152-1 V1.1.1 (2026-03)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: cbor-rfc8949 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: arf-rulebook-pid }
  - { tipo: referencia, destino: etsi-119-312-crypto-suites }
  - { tipo: referencia, destino: eccg-agreed-crypto-mechanisms-v2 }
  - { tipo: usa, destino: cose-rfc9052-9053 }
---

# CB-AdES — ETSI TS 119 152-1 (CBOR Advanced Electronic Signatures)

## En una frase
CB-AdES es el perfil ETSI de firma electrónica avanzada construido sobre **COSE (CBOR Object Signing and Encryption, RFC 9052)**: extiende COSE con un conjunto de header parameters CBOR que aportan la semántica AdES (sello de tiempo, material de validación, archivo) para dar validez a largo plazo a firmas que viven en CBOR — exactamente el formato del PID en mdoc.

> Verbatim (cláusula 1 Scope): "Specifies a CBOR [1] format for AdES signatures (CB-AdES signatures hereinafter) built on CBOR Object Signing and Encryption (COSE hereinafter) as specified in IETF RFC 9052 [2]."
> Verbatim (Scope): "Extends the CBOR Object Signing and Encryption specified in IETF RFC 9052 [2] by defining an additional set of CBOR header parameters that can be incorporated in the COSE Headers ... Many of these new header parameters have the same semantics as the attributes/properties defined in CAdES [i.2], XAdES [8], and JAdES [9] digital signatures."

## Contexto / dónde encaja
Es el miembro "CBOR" de la familia AdES de ETSI, hermano de [[cades-en-319-122]] (CMS), [[xades-en-319-132]] (XML), [[jades-119-182-1]] (JSON) y [[pades-en-319-142]] (PDF). Su base técnica es [[cbor-cose-base]] (COSE / RFC 9052) sobre [[cbor-rfc8949]] (CBOR). Ofrece "the same features as CAdES, XAdES, and JAdES in CBOR syntax".

> Verbatim (Scope): "Specifies the mechanisms for incorporating the aforementioned CBOR components in COSE [2] to build CB-AdES signatures, offering the same features as CAdES, XAdES, and JAdES in CBOR syntax, and therefore fulfilling the same requirements (such as the long-term validity of digital signatures)."

Como en el resto de la familia, los procedimientos de creación/augmentación/validación quedan **fuera de alcance** (los cubre [[creacion-validacion-en-319-102-1]] / EN 319 102-1):

> Verbatim (Scope): "Procedures for creation, augmentation, and validation of CB-AdES digital signatures are out of scope."

## Relación con la firma del PID en mdoc (MUY relevante)
El acto de ejecución del PID (Reg. (UE) 2026/1731) menciona **CB-AdES** como el perfil de firma para el PID en formato **mdoc** (ISO/IEC 18013-5 — ver [[iso-18013-5-mdoc-mdl]]). El encaje es directo y mecánico:

- El **IssuerAuth** / MSO (Mobile Security Object) del mdoc es un **`COSE_Sign1`** (un único firmante). CB-AdES admite explícitamente esa estructura como contenedor:
  > Verbatim (4.2): "CB-AdES signatures specified in the present document may be built on both types of COSE signature structures specified in IETF RFC 9052 [2], namely: COSE_Sign for multiple signers of the same COSE Payload ..., and **COSE_Sign1 for one single signer** (specified in clause 4.2 of IETF RFC 9052 [2])."
- La **cadena de certificados del emisor** viaja en el header `x5chain` (lo que en mdoc "crudo" es el `x5chain`/COSE label 33 — ver [[firma-mdoc-certs-x5c]]). CB-AdES lo reutiliza con la sintaxis COSE_X509 de RFC 9360:
  > Verbatim (5.1.8): "The x5chain header parameter shall have the syntax of COSE_X509 type specified in IETF RFC 9360 [3], clause 2. `COSE_X509 = bstr / [ 2*certs: bstr ]`"
  > Verbatim (5.1.8): "If x5chain has not to be signed, it shall be included within the uHeaders CBOR array ... In CB-AdES signatures supported by a COSE_Sign structure, this header parameter shall be placed in the signer layer."
- La **referencia al certificado firmante** por digest usa `x5t` (COSE_CertHash), con el algoritmo de hash tomado del IANA COSE Algorithms registry:
  > Verbatim (5.1.7): "The x5t header parameter shall have the syntax of COSE_CertHash type ... `COSE_CertHash = [ hashAlg: (int / tstr), hashValue: bstr ]`"

Lectura práctica: un MSO mdoc ya es técnicamente un COSE_Sign1 con `x5chain`. "Subirlo" a CB-AdES-B-B es cuestión de incorporar los header parameters AdES firmados (p.ej. `iat`/tiempo de firma) y, para longevidad, los uHeaders con sellos y material de validación. **Un COSE_Sign1 válido NO es todavía una CB-AdES** hasta que incorpora esos componentes.

## Cómo funciona (lo real, no la teoría)
- **Base técnica**: COSE (RFC 9052) sobre CBOR (RFC 8949); los nuevos header parameters se definen en CDDL (RFC 8610) y pueden ir en el **protected headers map** (firmados) o en el **unprotected headers map** (no firmados).
- **Dónde van los atributos AdES no firmados**: se agrupan en un único array CBOR, `uHeaders` (el equivalente al `etsiU` de JAdES), para preservar el orden.
  > Verbatim (6.1 a): "B-B level provides requirements for the incorporation of signed header parameters and some unsigned components within the **uHeaders** unsigned header parameter when the signature is generated."
- **Componentes CBOR clave** (clause 5): `x5t`, `x5chain`, `iat` (issued at), `adoTst` (COSE payload time-stamp), `sigD` (identifica payload(s) detached), y los maps de longevidad `sigPSt`, `sigTst`, `valData`, `arcTst`.
- **Payload adjunto o detached, y multi-objeto**: "the present document allows for a CB-AdES signature to simultaneously sign a set of more than one binary data objects"; el COSE Payload "may be attached or detached" (header `sigD`).
- **Niveles baseline** — la norma define exactamente cuatro (cláusula 6.1), incrementales:
  > Verbatim (6.1): "Clause 6 defines four levels of CB-AdES baseline signatures ..."
  - **CB-AdES-B-B** — header parameters firmados + algunos componentes no firmados en `uHeaders` en el momento de firmar.
  - **CB-AdES-B-T** — "generation and inclusion, for an existing signature, of a trusted token proving that the signature itself actually existed at a certain date and time." (sello de tiempo sobre la firma)
  - **CB-AdES-B-LT** — "incorporation of all the material required for validating the signature in the signature document. This level aims to tackle the long-term availability of the validation material." (certificados + OCSP/CRL en `valData`)
  - **CB-AdES-B-LTA** — "incorporation of electronic time-stamps that allow validation of the signature long time after its generation." (archive timestamps en `arcTst`)
  > Verbatim (NOTE 3 de 6.1): "The use of B-LTA level is considered an appropriate preservation and transmission technique for signed data."
- **Correspondencia con JAdES**: el Annex D da la tabla de equivalencias entre tags JAdES y tags CB-AdES (misma semántica AdES, distinta sintaxis).

## Qué dice la norma vs qué hacemos nosotros
- Hoy el MSO del PID/mdoc se firma como COSE_Sign1 "a secas" con `x5chain` (ver [[firma-mdoc-certs-x5c]] y [[cebsi-despliegue-contenido-mdoc]]). El acto 2026/1731 empuja a encuadrar esa firma como **CB-AdES** (como mínimo B-B); verificar qué nivel exige/espera el rulebook del PID ([[arf-rulebook-pid]]).
- Los algoritmos y curvas de la firma (P-256/P-384, SHA-256/384) deben alinearse con [[etsi-119-312-crypto-suites]] y [[eccg-agreed-crypto-mechanisms-v2]].

## Gotchas / cadáveres
- **Un COSE_Sign1 válido no es CB-AdES**: sin los header parameters AdES (B-B) no hay perfil; para valor a largo plazo hacen falta `sigTst`/`valData`/`arcTst`.
- `uHeaders` es un **array CBOR** (no map) a propósito: preserva el orden, que importa para los timestamps de archivo (`arcTst`). Mismo patrón que `etsiU` en JAdES.
- `x5chain` puede ir **firmado o no firmado**; si no firmado, debe ir dentro de `uHeaders`. En mdoc suele ir en el unprotected header del COSE_Sign1 — encaja con el caso "unsigned → uHeaders".
- `x5t` toma el identificador de hash del **IANA COSE Algorithms registry** (int o tstr), no del registro de OIDs: ojo al mapear algoritmos entre el mundo X.509/ASN.1 y el mundo COSE.
- Versión correcta de la Part 1: **V1.1.1 (2026-03)** — norma muy reciente; verificar soporte en librerías (muchas firman COSE pero no "etiquetan" todavía como CB-AdES). Part 2 ("Extended CB-AdES") existe pero su estado/versión está sin confirmar.

## Preguntas abiertas / sin confirmar
- ¿Qué nivel de CB-AdES exige el acto 2026/1731 / el rulebook del PID para el MSO del mdoc: B-B basta, o se requiere B-T/B-LT para revocación y longevidad? (verificar en [[arf-rulebook-pid]] y el IA del PID).
- ¿Cómo se concilia el ciclo de vida corto del MSO (reemisión frecuente) con los niveles LT/LTA pensados para preservación a largo plazo? "(sin confirmar)".
- Estado y versión exacta de ETSI TS 119 152-2 (Extended CB-AdES). "(sin confirmar)".

## Referencias
- Fuente oficial: ETSI TS 119 152-1 V1.1.1 (2026-03) — Part 1: "Building blocks and CB-AdES baseline signatures".
- Base técnica: IETF RFC 9052 (COSE), RFC 9360 (COSE x5chain/x5t — COSE_X509/COSE_CertHash), RFC 8949 (CBOR), RFC 8610 (CDDL).
- Marco EUDI: Reg. de Ejecución (UE) 2026/1731 (PID) — menciona CB-AdES para la firma del PID en mdoc.
- Relacionadas: [[cbor-cose-base]], [[cbor-rfc8949]], [[iso-18013-5-mdoc-mdl]], [[firma-mdoc-certs-x5c]], [[cebsi-despliegue-contenido-mdoc]], [[jades-119-182-1]], [[cades-en-319-122]], [[creacion-validacion-en-319-102-1]], [[etsi-119-312-crypto-suites]], [[eccg-agreed-crypto-mechanisms-v2]], [[arf-rulebook-pid]]

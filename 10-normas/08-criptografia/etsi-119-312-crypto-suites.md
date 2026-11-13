---
tema: ETSI TS 119 312 — Cryptographic Suites (suites criptográficas para firmas y sellos)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 312 V2.1.1 (2026-06)  # "Cryptographic Suites"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [criptografia, etsi, hash, firma, ecdsa, rsa, pqc, curvas, eudi]
capa: curado
id: etsi-119-312-crypto-suites
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 312 V2.1.1 (2026-06)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: eccg-agreed-crypto-mechanisms-v2 }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: etsi-119-152-1-cb-ades }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-119-102-2-validation-report }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: arf-rulebook-pid }
  - { tipo: referencia, destino: arf-rulebook-mdl }
---

# ETSI TS 119 312 — Cryptographic Suites

## En una frase
Es la lista ETSI de **qué funciones hash, qué algoritmos de firma y qué curvas** se consideran aptos (y hasta cuándo) para firmas electrónicas, sellos, timestamps y sus certificados en el marco eIDAS. Construye sobre los mecanismos acordados por el ECCG ([[eccg-agreed-crypto-mechanisms-v2]]) y, en esta versión, añade el **calendario de transición a Post-Quantum (PQC)** con fechas de fin concretas.

> Verbatim (cláusula 1 Scope): "The present document lists cryptographic suites used for the creation and validation of digital signatures, electronic timestamps, electronic registered delivery services, electronic archiving, electronic ledgers and related certificates. The present document builds on the agreed cryptographic mechanisms from the European Cybersecurity Certification Group (ECCG) [14]."

## Contexto / dónde encaja
Es la capa de "parámetros concretos" que consumen todos los perfiles de firma AdES: [[cades-en-319-122]], [[xades-en-319-132]], [[jades-119-182-1]], [[pades-en-319-142]] y [[etsi-119-152-1-cb-ades]] remiten a esta norma para elegir hash y algoritmo. Toma sus clasificaciones de [[eccg-agreed-crypto-mechanisms-v2]] (ECCG ACM v2.0) y la validación de firma ([[creacion-validacion-en-319-102-1]], [[etsi-119-102-2-validation-report]]) la usa para decidir si un algoritmo sigue siendo aceptable. Para el PID/mdoc fija las curvas y hashes que deben usar las implementaciones (ver [[iso-18013-5-mdoc-mdl]], [[firma-mdoc-certs-x5c]]).

> Verbatim (Scope): "It incorporates requirements for the transition to Post-Quantum Cryptography (PQC), including hybrid cryptographic schemes and the phasing out of legacy mechanisms ..."

Aviso importante de la propia norma sobre su incompletitud para EUDI:
> Verbatim (NOTE 2 del Scope): "The present technical specification is known to be incomplete with respect to addressing the needs for the EUDI-Wallet according to Article 5a of the Regulation (EU) No. 910/2014 ... Therefore, an update of the present document is already in preparation."

## Cómo funciona (lo real, no la teoría)
Clasificación **R/L**: R = recommended (sin fecha de fin aún), L = legacy (con fecha, p.ej. `L[2028]`).

- **Hash functions (Tabla 1)**: SHA-256, SHA-384, SHA-512, SHA3-256/384/512 son **R**; SHA-224 es **L[2028]**.
  > Verbatim (5.2.2): "For digital signatures using classical algorithms (e.g. ECDSA, RSA): SHA-256, SHA-384, and SHA-512 should be used."
  > Verbatim (5.2.2): "For hybrid digital signatures and long-term archiving (> 20 years): SHA-384, SHA-512, SHA3-384, and SHA3-512 should be used in order to provide at least 192 bits of classical security."
- **Algoritmos de firma (Tabla 2)**: ECDSA **R**, RSA-PSS **R**, EdDSA **R**, DSA **R**, ML-DSA/SLH-DSA **R** (PQC), LMS/XMSS **R** condicionados a gestión de estado; RSA-PKCS#1v1.5 y EC-SDSA-opt son **L**.
  > Verbatim (6.2.2.1): "The RSA algorithm with the padding scheme RSASSA-PSS [3], section 8.1 shall be used ... RSA with the legacy padding scheme RSASSA-PKCS-v1_5 [3], section 8.2, may be used (ECCG legacy mechanism)."
  > Verbatim (6.2.2.3): "The ECDSA algorithm shall be used (ECCG recommended mechanism) ... ECDSA shall be used ... only if the elliptic curves are selected from the following Table 3."
- **Curvas elípticas (Tabla 3)**, todas **R**: NIST **P-256, P-384, P-521**; Brainpool **brainpoolP256r1/P384r1/P512r1**; FR **FRP256v1**. (P-256 y P-384 son las relevantes para PID/mdoc.)
- **Tamaños de clave / fechas de fin (clause 8, Tablas 6–7)**: RSA **≥ 3 000 bits = R**; RSA **≥ 1 900 y < 3 000 bits = L[2026]**.
  > Verbatim (8.4): "RSA keys with a length of at least 1 900 bits and less than 3 000 bits shall not be used to issue new certificates after 2026-12-31. Certificates based on such keys ... shall have a validity period ending no later than 2028-12-31."
  > Verbatim (NOTE 1 de 8.4): "The transition to Post-Quantum Cryptography and the recommendations in ECCG Agreed Mechanisms v2.0 [14] require expedited phasing out of RSA key sizes < 3 000 bits by the end of 2026, overriding previous guidance."
- **Firma suite** = combinación de método de codificación/hash + algoritmo de firma; para curvas se recomienda emparejar longitud de hash con tamaño de curva (p.ej. P-256↔SHA-256, P-384↔SHA-384).
- **Hybrid / PQC (clause 6.4, Tabla 3.3)**: una firma híbrida combina un algoritmo clásico y uno PQC y **ambas** firmas deben validar. Combinaciones recomendadas, p.ej.: `ECDSA (P-256/P-384) + ML-DSA-65` (CAdES/XAdES/PAdES), `RSA-PSS (≥3000) + ML-DSA-87` (alta seguridad/largo plazo).
  > Verbatim (6.4.1): "For hybrid signatures, implementations shall combine a classical signature and a post-quantum signature. Acceptance requires both signatures to be valid."
- **Identificación por OID/URI** (clause 10): tablas de OIDs y URIs para referenciar hash y algoritmos sin ambigüedad.

## Qué dice la norma vs qué hacemos nosotros
- Nuestras implementaciones de firma (MSO mdoc, certificados de emisor, SD-JWT VC) deben ceñirse a: **ECDSA con P-256 o P-384**, **hash SHA-256/SHA-384**, RSA sólo con **PSS y ≥ 3 000 bits**. Verificar que ningún certificado/clave en keystores caiga en el rango RSA L[2026].
- La parte PQC (ML-DSA/SLH-DSA, híbridos) es a futuro; el calendario concreto de migración se remite a un documento aparte "under development".

## Gotchas / cadáveres
- **Confusión de versión/fecha**: el nombre de fichero del PDF reza `v020101` (V2.1.1) pero la cabecera interna fecha la publicación en **2026-06**. Usar "ETSI TS 119 312 V2.1.1 (2026-06)".
- **RSA < 3 000 bits muere el 2026-12-31** para nuevos certificados (antes el umbral era ~1 900/2 048). Los 2 048 bits clásicos ya NO sirven para emitir nuevos certificados tras esa fecha. Revisar CAs y keystores.
- RSA sin PSS (PKCS#1 v1.5) es **legacy**: "may be used", no "shall". ECDSA/RSA-PSS son la vía recomendada.
- **EdDSA es R en esta norma pero NO es mecanismo acordado del ECCG**: "The 'R' status assigned to EdDSA ... reflects the recommendation of the present document independently of the ECCG ACM." Ojo en certificaciones que exijan estricta conformidad ECCG.
- Para archivo > 20 años **SHA-256 puede ser insuficiente** (margen clásico de 128 bits < 192 recomendados): usar SHA-384/512.
- La propia norma avisa de que está **incompleta para el EUDI Wallet** (Art. 5a) y hay actualización en preparación.

## Preguntas abiertas / sin confirmar
- Fecha y contenido del "post-quantum migration document" que fijará los plazos de migración PQC. "(sin confirmar)".
- ¿Qué subconjunto exacto de 119 312 fija el ARF / los rulebooks PID-mDL para la firma del mdoc (sólo P-256/P-384 + SHA-256/384)? (verificar en [[arf-rulebook-pid]] / [[arf-rulebook-mdl]]).

## Referencias
- Fuente oficial: ETSI TS 119 312 V2.1.1 (2026-06) — "Cryptographic Suites".
- Base: ECCG Agreed Cryptographic Mechanisms v2.0 (abril 2025) — ver [[eccg-agreed-crypto-mechanisms-v2]].
- Relacionadas: [[eccg-agreed-crypto-mechanisms-v2]], [[cades-en-319-122]], [[xades-en-319-132]], [[jades-119-182-1]], [[pades-en-319-142]], [[etsi-119-152-1-cb-ades]], [[creacion-validacion-en-319-102-1]], [[etsi-119-102-2-validation-report]], [[iso-18013-5-mdoc-mdl]], [[firma-mdoc-certs-x5c]]

---
tema: ECCG — Agreed Cryptographic Mechanisms v2.0 (mecanismos criptográficos acordados, ENISA/NCCAs)
estado: revisado
fuente: norma
version_norma: ECCG Agreed Cryptographic Mechanisms v2.0 (abril 2025)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [criptografia, eccg, enisa, hash, firma, ecdsa, rsa, pqc, curvas, eudi]
capa: curado
id: eccg-agreed-crypto-mechanisms-v2
node_type: Estandar
in_force: true
provenance: { instrumento: "ECCG Agreed Cryptographic Mechanisms v2.0 (abril 2025)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-312-crypto-suites }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: etsi-119-152-1-cb-ades }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
---

# ECCG — Agreed Cryptographic Mechanisms v2.0

## En una frase
Es el catálogo de referencia de la UE (elaborado por el sub-grupo de criptografía del **European Cybersecurity Certification Group**, ECCG) que dice **qué mecanismos criptográficos están "acordados"** —listos para ser aceptados por todas las autoridades nacionales de certificación (NCCAs)— y cómo clasificarlos en *recommended* / *legacy* por nivel de seguridad. Es la base técnica sobre la que se construye [[etsi-119-312-crypto-suites]].

> Verbatim (1.1 Objective): "Its purpose is to specify which cryptographic mechanisms are recognised agreed, i.e., ready to be accepted by all national cybersecurity certification authorities (NCCAs)."

## Contexto / dónde encaja
Es la **fuente aguas arriba** de la criptografía en el ecosistema eIDAS/EUDI: ETSI TS 119 312 ([[etsi-119-312-crypto-suites]]) toma de aquí sus clasificaciones y tablas (curvas, firmas, hashes) y las empaqueta en "suites" con OIDs/URIs. Lo que aquí es "agreed/recommended/legacy" es lo que luego condiciona las firmas AdES ([[cades-en-319-122]], [[jades-119-182-1]], [[etsi-119-152-1-cb-ades]]) y la firma del PID/mdoc ([[iso-18013-5-mdoc-mdl]], [[firma-mdoc-certs-x5c]]). Cubre no sólo firma: también cifrado, MAC, AEAD, KDF, establecimiento de clave, DRBG/TRNG y gestión de claves.

## Cómo funciona (lo real, no la teoría)
- **Dos categorías (1.2)** con umbrales de seguridad distintos:
  > Verbatim (1.2): "recommended mechanisms, that fully reflect the state of the art in cryptography, currently offer a security level of at least 125 bits ..."
  > Verbatim (1.2): "legacy mechanisms, that are deployed on a large scale, currently offer a security level of at least 100 bits and are considered to provide an acceptable short-term security, but should be phased out as soon as practical ..."
- **Vigencia de los legacy (notación)**:
  > Verbatim (1.2): "the notation L[2031] indicates that the acceptance of the mechanism expires on December 31, 2031."
  > Verbatim (1.2): "L[2031+] indicates that the acceptance of the legacy mechanism goes at least to 2031. The default validity period for legacy mechanisms is set to L[2031+]."
- **Nivel de seguridad (1.3)**: ≥ **125 bits** para recommended, ≥ **100 bits** aceptable para legacy.
  > Verbatim (1.3): "Recommended mechanisms should provide at least 125 bits of security against offline attacks. 100 bits of security are acceptable for legacy mechanisms, but provide a lower security margin."
- **Firmas digitales (5.2) — esquemas acordados (R salvo indicación)**: RSA-**PSS** (PKCS#1 v2.1) **R**; **EC-DSA** [FIPS186-4/ISO14888-3] **R**; EC-KCDSA, EC-GDSA, EC-Schnorr **R**; DSA, KCDSA, Schnorr (FF) **R**; **ML-DSA** [FIPS204] **R**, **SLH-DSA** [FIPS205] **R**, XMSS/LMS [SP800-208] **R**; **RSA PKCS#1 v1.5** es **L** (legacy).
  > Verbatim (nota 46-Hash): "The scheme is agreed provided the underlying hash function is."
  > Verbatim (nota 49-DSARandom): "In DSA and its elliptic curve variants, the signature generation procedure generates a random value. Leakage of the random per-signature values ... poses risks to the confidentiality of the associated long-term keys."
- **Curvas elípticas (4.3) — sólo sobre cuerpos primos**, todas acordadas como **R**: Brainpool **P256r1/P384r1/P512r1**; NIST **P-256/P-384/P-521**.
  > Verbatim (4.3): "Like in the case of finite fields, only elliptic curves defined over prime fields are agreed."
  > Verbatim (4.3, nota sobre cuántico): "where resistance against attacks leveraging quantum computers is required, the discrete logarithm on elliptic curves primitive shall not [be used] ..."
- **Hash**: SHA-2/SHA-3 como primitivas atómicas acordadas (SHA-256 es la referencia de 128 bits de margen de colisión).
- **Post-Quantum (1.4)**: ML-DSA, SLH-DSA (y los esquemas basados en hash con estado LMS/XMSS) entran como recommended; se contempla la **hibridación** (concatenar firmas de esquemas distintos) como vía de transición.

## Qué dice la norma vs qué hacemos nosotros
- Lo que usamos en producción (ECDSA P-256/P-384, SHA-256/384, RSA-PSS) es todo **recommended** aquí. Evitar **RSA PKCS#1 v1.5** (legacy) salvo interoperabilidad forzada.
- Para "a prueba de cuántico" la curva EC-DLOG deja de valer: el camino es ML-DSA/SLH-DSA (o híbridos), tal como recoge [[etsi-119-312-crypto-suites]] clause 6.4.

## Gotchas / cadáveres
- **Es el documento "fuente", no un estándar ETSI**: lo publica el ECCG (sub-grupo de criptografía, bajo el marco del Cybersecurity Act). ETSI 119 312 lo "traduce" a suites con OIDs. Si hay discrepancia de redacción, 119 312 es quien define la suite concreta, pero su autoridad viene de este catálogo.
- **EdDSA no figura como esquema acordado del ECCG** (la lista 5.2 recoge ECDSA/EC-Schnorr/EC-GDSA/EC-KCDSA pero no Ed25519/Ed448); por eso 119 312 marca su "R" como propio, independiente del ECCG. Relevante si una certificación exige estricta conformidad ECCG.
- Umbral de firma recommended = **125 bits**, no 128: P-256 (≈128) y Brainpool-256 entran holgados; cuidado con parámetros de borde en RSA/DL.
- **Factores de seguridad en firmas DSA/ECDSA**: la nota 49-DSARandom exige RNG fuerte y protección de los nonces per-firma (fuga de k = compromiso de la clave). Usar firmas deterministas o DRBG robusto.
- Versión: **v2.0 (abril 2025)**; las fechas de fin de legacy (L[2025], L[2026], L[2031+]) ya están disparando retiradas (p.ej. ciertos grupos FFDHE 2048 L[2025]).

## Preguntas abiertas / sin confirmar
- Calendario definitivo de migración PQC a nivel UE y cómo se reflejará en NCCAs/certificaciones. "(sin confirmar)".
- Encaje exacto ECCG ACM ↔ requisitos específicos del EUDI Wallet (Art. 5a eIDAS 2.0): la propia 119 312 reconoce que aún está incompleto. (verificar en el IA/ARF correspondiente).

## Referencias
- Fuente oficial: ECCG, Sub-group on Cryptography — "Agreed Cryptographic Mechanisms", Version 2.0, April 2025.
- Consumida por: ETSI TS 119 312 (crypto suites) — ver [[etsi-119-312-crypto-suites]].
- Relacionadas: [[etsi-119-312-crypto-suites]], [[cades-en-319-122]], [[jades-119-182-1]], [[etsi-119-152-1-cb-ades]], [[iso-18013-5-mdoc-mdl]], [[firma-mdoc-certs-x5c]]

---
tema: Certificados de acceso (WRPAC) y de registro (WRPRC) + registros nacionales
estado: borrador          # borrador | revisado | curado
fuente: "norma: CIR (UE) 2025/848 + ETSI TS 119 411-8 / TS 119 475"
version_norma: CIR (UE) 2025/848; ETSI TS 119 411-8 v1.1.1 (2025-10); TS 119 475 v1.x
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, relying-party, wrpac, wrprc, registro, access-certificate, eudi, etsi]
capa: curado
id: access-certificates-y-registros
node_type: Concepto
in_force: true
provenance: { instrumento: "CIR (UE) 2025/848; ETSI TS 119 411-8 v1.1.1 (2025-10); TS 119 475 v1.x", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
---

# Certificados de acceso (WRPAC) y de registro (WRPRC) + registros nacionales

## En una frase
Son los dos certificados/objetos que el **paquete de trust de los Implementing Acts** define
para los relying parties EUDI: el **WRPAC** autentica quién es el verificador y el **WRPRC**
declara qué datos tiene derecho a pedir; ambos cuelgan de un **registro nacional** de RPs.

## Contexto / dónde encaja
Cierra el lado "verificador" del modelo de confianza ([[modelo-confianza-eudi]]). Antes de
entregar PID/attestations, el wallet autentica al RP con el WRPAC y comprueba el uso
declarado con el WRPRC. Formatos ETSI: WRPAC → TS 119 411-8; WRPRC → TS 119 475 (ver
[[etsi-119-475-rp-registration]] y [[perfiles-certificado-etsi]]).

## Cómo funciona (lo real, no la teoría)
Marco legal: **Commission Implementing Regulation (UE) 2025/848** (adoptado 6-may-2025,
aplicable desde **24-dic-2026**, Art. 11).

**Registro nacional (Registrar)** — Arts. 3, 4, 6:
- Cada Estado miembro mantiene un registro público de RPs con una **API única** (Anexo II).
- El registro recoge (Anexo I): identidad del RP, identificadores (EORI/LEI/VAT...),
  dirección, contacto, descripción del servicio, estatus de sector público, intermediarios,
  y por cada **intended use** (puntos 9-10) los datos a solicitar (nombres técnicos y
  amigables, tipo de attestation, agrupación) en formato **machine-readable**, más las
  **entitlements** (punto 12): `Service_Provider`, `PID_Provider`, `QEAA_Provider`,
  `Non_Q_EAA_Provider`, `PUB_EAA_Provider`, etc.
- Las entitlements se verifican contra el Anexo III (que se apoya en trusted lists y listas
  de la Comisión).

**WRPAC — Certificado de acceso** — Art. 7 y Anexo IV:
- El Estado miembro autoriza **al menos una CA** (Art. 7(1)).
- Solo se emite **a RPs ya registrados** (Art. 7(2)); el emisor comprueba que el estado de
  registro es válido y que los datos del cert casan con el registro (Anexo IV 3(c)).
- Revocación publicada en **24 h** (Anexo IV 3(h)).
- Política: requisitos **NCP de ETSI EN 319 411-1 v1.4.1 (2023-10)**; formato/perfil de
  acceso en **ETSI TS 119 411-8 v1.1.1 (2025-10)**.
- Disponible vía el Registrar durante **10 años** (Art. 10).

**WRPRC — Certificado de registro** — Art. 8 y Anexo V:
- Emisión **opcional**: el Estado miembro **"may"** autorizar una CA (Art. 8(1)).
- Solo a RPs registrados; debe expresar **cada intended use** (Art. 8(2)(a)-(b)).
- Incluye **política de acceso general** (el RP solo puede pedir lo registrado) (8(2)(c),8(3))
  y **URL a la política de privacidad** del uso (8(2)(g)).
- Formato: **JWT (RFC 7519)** y **CWT (RFC 8392)** firmados (Anexo V 4).
- Revocación publicada en **24 h** (Anexo V 3(g)).

**Verificación por el wallet**: cadena del WRPAC hasta trust anchor de CA reconocida +
revocación + RP en Registrar; si hay WRPRC, subset check de atributos (over-asking) + mostrar
identidad y propósito antes del consentimiento. Si se usa un servicio de verificación
alojado, los certificados deben ser del RP (no del proveedor del servicio); los
intermediarios usan su propio WRPAC y el WRPRC identifica a ambas partes.

## Qué dice la norma vs qué hacemos nosotros
- La norma fija obligaciones del Registrar/CA y los formatos; nosotros como verifier
  **portamos** WRPAC/WRPRC y como wallet **los validamos**.
- (sin confirmar) si en nuestro entorno el WRPRC está disponible/exigido, dado que es
  opcional por Estado miembro en el acto base.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Versión de política fijada por ley**: EN 319 411-1 **v1.4.1 (2023-10)** aunque exista
  v1.5.1 — no usar "la última" por inercia.
- WRPAC puede llevar **varios certificados** para rotación de claves: no asumir 1:1 RP↔cert.
- WRPRC obligatorio vs opcional ha sido **objeto de debate**; un amendment (Reg. (UE)
  2026/1730) introduce **emisión automática y sin demora indebida** del WRPRC
  (confirmado vía EUR-Lex; fija WRPAC = ETSI TS 119 411-8 v1.1.1 y WRPRC = ETSI TS 119 475
  v1.2.1 — ver `../01-marco-legal/_tracker-eur-lex.md`).
- El WRPAC/WRPRC son del **RP**, no del proveedor del servicio de verificación alojado.

## Preguntas abiertas / sin confirmar
- Texto final y numeración de artículos del Reg. (UE) 2026/1730 (amendment del registro).
- Obligatoriedad efectiva del WRPRC en nuestro Estado miembro / entorno.
- Cómo consume nuestro verifier la API del Registrar nacional y qué trust anchors de CA de
  WRPAC carga.

## Referencias
- CIR (UE) 2025/848 (registro de relying parties): https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj
- Reg. (UE) 2026/1730 (amendment, emisión automática de WRPRC) — verificado vía EUR-Lex (ver `../01-marco-legal/_tracker-eur-lex.md`).
- ETSI TS 119 411-8 v1.1.1 (2025-10), "Access Certificate Policy for EUDI Wallet Relying
  Parties": https://www.etsi.org/deliver/etsi_TS/119400_119499/11941108/
- ETSI TS 119 475 (WRPRC / atributos de registro): ver [[etsi-119-475-rp-registration]].
- ETSI EN 319 411-1 v1.4.1 (2023-10) — política NCP exigida en Anexos IV/V.
- Resumen de los Implementing Acts: https://docs.igrant.io/regulations/implementing-acts-registration-relying-parties/
- BMI (arquitectura eIDAS 2.0), Wallet-Relying Party Authentication:
  https://bmi.usercontent.opencode.de/eudi-wallet/eidas-2.0-architekturkonzept/content/ecosystem-concepts/trust/wallet-relying-party-authentication/
- Personas que saben de esto: "(por asignar)".

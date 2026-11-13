---
tema: ARF Annex 2 — High-Level Requirements (HLRs), resumen por área
estado: borrador
fuente: norma
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: (por asignar)
tags: [arf, hlr, requisitos, emision, presentacion, confianza, cripto, privacidad, revocacion, logging]
capa: curado
id: arf-annex2-hlrs
node_type: Lista
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-annex1-glosario }
  - { tipo: referencia, destino: 00-indice-y-mapa-referencias }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: token-status-list }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: firma-remota-qes }
  - { tipo: referencia, destino: arf-referencias-normativas }
---

# ARF Annex 2 — High-Level Requirements, resumen por área

## En una frase
El Annex 2 reúne los centenares de requisitos técnicos obligatorios del ecosistema EUDI (los HLR); esta ficha los agrupa por tema y recoge los que imponen un estándar concreto o una obligación técnica dura, con su identificador.

## Contexto / dónde encaja
Los HLR son el "qué hay que cumplir" del ARF. Conectan la ley (Implementing Acts) con la técnica (ISO, SD-JWT VC, OpenID4VC, ETSI, IETF). Para el vocabulario ver [[arf-annex1-glosario]]; para el mapa IA→estándar ver el índice de [[00-indice-y-mapa-referencias]].

### Estructura de los subdocumentos de Annex 2
Desde ARF 2.7.0 **la fuente canónica de los HLR es un CSV** (ordenable/filtrable). Los subdocumentos Markdown son vistas **generadas** del CSV; si difieren, **manda el CSV**.

- **Annex 2.01 — High-Level Requirements**: documento índice. Explica el modelo y el **nuevo esquema de identificadores** `PART-CATEGORY-TOPIC-ID`:
  - **PART**: `AS` (actor-specific) o `EW` (ecosystem-wide).
  - **CATEGORY**: `WP` (Wallet Providers), `MS` (Member States & Registrars), `AP` (Attestation & PID Providers), `RP` (Relying Parties); ecosystem-wide: `PIO` (Protocols & Interoperability), `DM` (Data Models & Attestation Rules).
  - **TOPIC** = número del topic original; **ID** = secuencia de 3 dígitos.
  - URL: https://eudi.dev/3.0.0/annexes/annex-2/annex-2.01-high-level-requirements/
- **Annex 2.02 — HLRs by Topic**: vista ordenada por tema. **Conserva los prefijos legacy** por tema (OIA_, PID_, RPA_, VCR_, WUA_, ISSU_, PA_, ARB_, QES_, DASH_, ZKP_, CT_, Reg_, RPRC_...). Es la vista más legible y la base de esta ficha. (~374 KB).
  - URL: https://eudi.dev/3.0.0/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/
- **Annex 2.03 — HLRs by Category**: misma información ordenada por categoría de actor.
  - URL: https://eudi.dev/3.0.0/annexes/annex-2/annex-2.03-high-level-requirements-by-category/

> Nota: la introducción de cada topic se movió al documento principal del ARF (Main Document), no está en el Annex 2.

## HLRs por área (los que imponen estándar u obligación dura)

### Identificación / PID (Topic 3) y mDL (Topic 4)
- **PID_02**: el PID se emite en **ambos** formatos: ISO/IEC 18013-5 (mdoc) y SD-JWT VC. Ver [[iso-18013-5-mdoc-mdl]], [[sd-jwt-vc]].
- **PID_04**: PID ISO usa el doctype `eu.europa.ec.eudi.pid.1`.
- **PID_14**: PID SD-JWT VC lleva `vct` bajo el namespace `urn:eudi:pid:`.
- **PID_21**: casi todos los claims SD-JWT VC deben ser selectivamente divulgables individualmente.
- **mDL_01**: mDLs y sus proveedores cumplen el mDL Rulebook (Annex 3). Ver [[cebsi-mdoc-signing-per-credential]].

### Emisión (Topic 10) y presentación combinada (Topic 18)
- **ISSU_01**: las Wallet Solutions soportan **OpenID4VCI** perfilado por **HAIP** (secciones 4 y 6). Ver [[openid4vci]].
- **WUA_25**: los proveedores verifican la WIA según OpenID4VCI Appendix E.
- **WUA_11a**: verifican la Key Attestation según OpenID4VCI Appendix F.4 y que no esté revocada.
- **ACP_02** (Topic 18): el binding criptográfico usa solo algoritmos del **ECCG Agreed Cryptographic Mechanisms v2.0**.
- **ACP_05**: un Attestation Provider puede exigir prueba de que la nueva clave reside en el mismo WSCA/WSCD/keystore que la clave del PID.

### Presentación / acceso a servicios (Topic 1, "OIA") y proximidad (Topic 24)
- **OIA_01**: la presentación por proximidad soporta el mecanismo de transmisión de **ISO/IEC 18013-5**.
- **OIA_03c**: flujos OpenID4VP redirect-based para SD-JWT VC siguen **HAIP** secciones 5, 5.1, 5.3.2, 6, 7, 8. Ver [[openid4vp]].
- **OIA_03**: los algoritmos cripto vienen del **ECCG Agreed Cryptographic Mechanisms v2.0**.
- **ProxId_01 / ProxId_02** (Topic 24): soportar *device retrieval* de ISO/IEC 18013-5; **no** soportar *server retrieval*.

### Autenticación de la Relying Party (Topic 6) y registro (Topic 27, 44, 52, 55)
- **RPA_01**: Wallet y RP Instance autentican a la RP mediante access certificate, con protección anti-replay.
- **RPA_02**: los access certificates siguen **ETSI TS 119 475** y **ETSI TS 119 411-8**. Ver [[etsi-119-475-rp-registration]].
- **RPA_07**: la Wallet obtiene aprobación del usuario antes de presentar cualquier atributo (y el usuario puede negarse).
- **Reg_03 / Reg_11 / Reg_33** (Topic 27): publicar entradas de registro firmadas/selladas y legibles por máquina según Technical Specification 5; las Access CA siguen ETSI TS 119 411-8; el access cert incluye un identificador único de servicio de RP. Ver [[access-certificates-y-registros]].
- **RPRC_01 / RPRC_17** (Topic 44): los proveedores de registration certificates cumplen ETSI (TS 119 475); la wallet verifica formato, autenticidad y validez del WRPRC.
- **RPI_01 / RPI_10** (Topic 52): los intermediarios de RP se registran como tales y borran los PID/atestaciones recibidos tras reenviarlos o fallar la verificación.
- **CT_01 / CT_04** (Topic 55, Certificate Transparency): las Access CA registran los access cert en un log CT según **RFC 9162** (donde exista); cada cert incluye ≥1 Signed Certificate Timestamp.

### Confianza / PKI / Trusted Lists (Topic 1 trust-anchors, Topic 31)
- **OIA_15b**: las RP soportan **ETSI TS 119 612** (Trusted Lists) y **ETSI TS 119 602** (LoTEs) para los trust anchors. Ver [[etsi-119-612-trusted-lists]], [[modelo-confianza-eudi]].
- **TLPub_05 / PPNot_07 / WPNot_05** (Topic 31): publicación firmada/sellada, procesable por máquina y legible; formato LoTE según **ETSI TS 119 602**.

### Criptografía
- Regla transversal: todo algoritmo cripto debe venir del **ECCG Agreed Cryptographic Mechanisms v2.0** (aparece en OIA_03, ACP_02, ZKP_08...).
- **PAD_04** (Topic 51): destrucción segura de los activos cripto al borrar PID/atestación; borrar la clave exige autenticación del usuario.

### Privacidad / unlinkability / pseudónimos (Topic 11) y ZKP (Topic 53)
- **PA_01 / PA_15 / PA_21** (Topic 11): la wallet genera y registra pseudónimos ante una RP; "A Relying Party SHALL NOT be able to derive the User's true identity"; la Comisión definirá una spec que perfila/extiende **W3C WebAuthn** para pseudónimos.
- **VCR_17** (Topic 7): los índices de status list se asignan **aleatoriamente** para que no sirvan de correlador.
- **OIA_16**: las RP Instances descartan identificadores únicos y timestamps cuando ya no se necesitan y no los comparten.
- **ZKP_01 / ZKP_08** (Topic 53): los esquemas ZKP prueban valor de atributos, validez, no-revocación y key binding **sin** revelar atributos; usan solo algoritmos del ECCG v2.0.
- **EDP_02 / EDP_03** (Topic 43, Embedded disclosure policies): soportar las políticas "authorised relying parties only" y "specific root of trust"; perfil **ETSI TS 119 472-3**.

### Revocación / estado (Topic 7) y revocación de Wallet Unit (Topic 38)
- **VCR_01b**: PID/atestaciones SD-JWT VC usan credenciales de vida corta (≤ 24 h) **o** una Attestation Status List.
- **VCR_11a**: el estado SD-JWT VC usa **IETF Token Status List**. Ver [[token-status-list]].
- **WURevocation_03** (Topic 38): la política de emisión/gestión sigue **ETSI TS 119 471** cl. 6-7 y **ETSI EN 319 411-1** (NCP+ para WSCA/WSCD, NCP para keystores).
- **WURevocation_14**: informar al usuario en ≤ 24 h si su Wallet Unit es revocada.

### Key / Wallet Instance Attestation (Topic 9)
- **WUA_09**: las claves privadas de la Key Attestation se generan y guardan en el WSCA/WSCD (o keystore descrito).
- **WUA_16a**: un WSCA **no** permite exportar claves privadas.
- **WUA_33**: la WIA tiene validez técnica < 24 h.

### Logging / transparencia (Topic 19) y portabilidad/borrado (Topic 34, 48, 51)
- **DASH_02 / DASH_02c / DASH_03a**: registrar todas las transacciones (incluidas fallidas) en el formato de **Technical Specification 10**, con integridad/confidencialidad; el log **no** contiene los valores de atributos presentados.
- **DASH_06a / DASH_07**: el usuario puede borrar entradas (con aviso) y exportar el log (formato TS10).
- **Mig_01 / Mig_02 / Mig_05** (Topic 34): Migration Object con log + lista de atestaciones, según TS10, con confidencialidad/integridad (p.ej. cifrado por contraseña).
- **DATA_DLT_01 / DATA_DLT_08** (Topic 48): el usuario solicita borrado de atributos a la RP bajo **GDPR Art. 17**; seguir Technical Specification 7.
- **PAD_01** (Topic 51): el usuario puede borrar cualquier PID/atestación en cualquier momento.

### Firma / QES (Topic 16) y pagos (Topic 20)
- **QES_08**: la wallet crea firmas **PAdES** según **ETSI EN 319 142-1 v1.2.1**; XAdES (EN 319 132-1), JAdES (TS 119 182-1), CAdES (EN 319 122-1) y ASiC (EN 319 162-1/-2) recomendados. Ver [[jades-119-182-1]], [[pades-en-319-142]].
- **QES_23**: QES remota soporta **ETSI TS 119 431-1/-2** y **TS 119 432**, con SCAL2 según **CEN EN 419 241-1**. Ver [[firma-remota-qes]].
- **QES_19**: la signing application en la wallet soporta **ETSI TS 119 101**.
- **SUA_05** (Topic 20): los datos transaccionales van en la firma device-binding (SD-JWT VC key binding o mdoc authentication de ISO 18013-5); procesar según TS12.

### Otros topics con estándar
- **Topic 30 (Wallet-to-Wallet, W2W_08/09/10/21)**: solo proximidad con ISO/IEC 18013-5; sujeto a Technical Specification 9; el verifier no almacena persistentemente las atestaciones recibidas. Ver [[pdi-por-presentation-during-issuance]].
- **Topic 42 (QTSPAS_01/02)**: acceso de QTSP a fuentes auténticas; **ETSI TS 119 478** + TS11.
- **Topic 54 (Accessibility)**: Directivas 2016/2102 y (UE) 2019/882; ETSI EN 301 549 como conformidad presunta.

## Gotchas / cadáveres
- **El CSV manda, no el Markdown**: si 2.02/2.03 contradicen el CSV de Annex 2.01, vale el CSV.
- **Dos esquemas de ID conviviendo**: 2.01 describe el nuevo `AS/EW-CATEGORY-TOPIC-ID`, pero 2.02 (by topic) sigue mostrando los prefijos legacy por tema (OIA_, PID_, VCR_...). Al citar, indica de qué vista procede.
- Muchos HLR delegan el detalle a una **Technical Specification** (TS1-TS14): el "estándar concreto" a veces está en la TS, no en el HLR.
- Los límites de **24 h** se repiten (WIA, short-lived credentials, aviso de revocación) — patrón recurrente de minimización/unlinkability.
- Algunos topics están **vacíos** en v3.0.0 (p.ej. LP_01-03 personas jurídicas, buena parte de CAT_ catálogos): placeholders para futuras versiones.

## Preguntas abiertas / sin confirmar
- Topics no detallados individualmente en esta pasada (2, 5, 8, 13-15, 17, 21-23, 26, 32-33, 35-37, 39, 41, 45-47, 49): revisar en el CSV/2.02.
- Correspondencia exacta entre los prefijos legacy por topic y los nuevos códigos `CATEGORY` del 2.01 (sin confirmar topic-a-topic).
- Versión exacta de ECCG "Agreed Cryptographic Mechanisms" obligatoria (v2.0 citada en los HLR).

## Referencias
- Annex 2.01 (índice/IDs): https://eudi.dev/3.0.0/annexes/annex-2/annex-2.01-high-level-requirements/
- Annex 2.02 (by topic): https://eudi.dev/3.0.0/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/
- Annex 2.03 (by category): https://eudi.dev/3.0.0/annexes/annex-2/annex-2.03-high-level-requirements-by-category/
- Navegación ARF v3.0.0: https://eudi.dev/3.0.0/
- Material interno relacionado: [[arf-annex1-glosario]], [[00-indice-y-mapa-referencias]], [[arf-referencias-normativas]]

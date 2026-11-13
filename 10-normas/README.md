---
tema: Corpus de normas EUDI — índice y fuentes
estado: revisado
actualizado: 2026-11-12
tags: [normas, estandares, fuentes]
capa: curado
id: README
node_type: Lista
in_force: true
provenance: { instrumento: "(ver ficha)", fecha_consulta: 2026-11-13 }
---

# 10 · Corpus de normas EUDI

> 👉 **Empieza por el [índice maestro y mapa de referencias IA/ARF → estándares](00-indice-y-mapa-referencias.md)**:
> lista todas las fichas y conecta cada Implementing Act y el ARF con los estándares técnicos
> (ISO, ETSI, IETF, OpenID) que referencian, con versiones confirmadas y pendientes de verificar.

Estructura por familias: `01-marco-legal/`, `02-arf/`, `03-formatos/`, `04-protocolos/`,
`05-confianza-pki/`, `06-firma-etsi/`.


Cada norma → un fichero de **resumen** (qué es, qué nos obliga, versión que seguimos) +
**enlace a la fuente oficial**. No copiamos el PDF entero en markdown; en el modo RAG
standalone, los PDFs completos se indexan aparte (ver [`../AGENTE.md`](../AGENTE.md)) y
estos resúmenes sirven de "mapa" y de capa curada citable.

> Verifica siempre la versión vigente en la fuente oficial antes de citar: estas specs se
> mueven rápido. El resumen dice qué versión reflejamos y cuándo se revisó.

## Taxonomía y fuentes oficiales

### Marco legal (eIDAS 2 e implementing acts)
- **Reglamento (UE) 2024/1183** (eIDAS 2) — marco base de la EUDI Wallet.
- **Implementing Acts / RTS** — paquetes de actos de ejecución (integridad/core functions,
  certificación, protocolos y formatos, trust, registro de RP, notificación de wallets…).
  Fuente: EUR-Lex y la Comisión Europea (DG CONNECT).
- Fichas sugeridas: `eidas2-vision-general.md`, `implementing-acts-mapa.md` (cuál aplica a qué y fechas).

### ARF — Architecture Reference Framework
- Documento y anexos (High-Level Requirements). Repo oficial: `eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework`.
- Ficha sugerida: `arf-version-y-partes-que-nos-atan.md`.

### Formatos de credencial
- **ISO/IEC 18013-5** (mDL / mdoc) y **18013-7** (presentación online). Fuente: ISO.
- **SD-JWT VC** (IETF, borrador). Fuente: datatracker.ietf.org.
- **Status List** (IETF Token Status List). Fuente: datatracker.ietf.org.

### Protocolos de emisión y presentación
- **OpenID4VCI** (emisión) y **OpenID4VP** (presentación) — OpenID Foundation.
- **DCQL / Presentation Exchange**, **SIOPv2** según aplique.
- Fuente: openid.net / especificaciones OIDF.

### Confianza (trust) y PKI
- Trusted Lists / LOTL (ETSI TS 119 612 y relacionados), formatos de trust list de la CE.
- Certificados: perfiles ETSI (p.ej. TS 119 411, EN 319 411/412), `x5c`/`x5chain`.
- Fuente: ETSI y la Comisión.

### Criptografía y firma
- ETSI JAdES/CAdES/XAdES según formato; algoritmos y curvas (P-256/P-384), device binding, WUA.

### Interoperabilidad y conformidad
- EUDI Reference Implementation (`eu-digital-identity-wallet/*`), test suites de conformance,
  eventos de interoperabilidad, Large Scale Pilots (POTENTIAL, EWC, NOBID, DC4EU…).

## Plantilla de ficha de norma

Usa [`../00-extraccion-companero/plantilla-ficha-tema.md`](../00-extraccion-companero/plantilla-ficha-tema.md)
con `fuente: norma` y rellena `version_norma`. Lo clave en cada ficha de norma:
**qué nos obliga en la práctica** y **enlace exacto + versión**, no reproducir la norma.

---
tema: Referencias normativas — qué estándar técnico referencia cada Implementing Act
estado: borrador          # borrador | revisado | curado
fuente: "norma: anexos de los Implementing Regulations de eIDAS 2"
version_norma: Anexos de 2024/2977, 2024/2979, 2024/2981, 2024/2982, 2025/848 (texto enmendado por 2026/1731/1730)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [eidas2, implementing-acts, estandares, iso-18013, etsi, openid4vp, sd-jwt-vc, token-status-list, mapa-ley-tecnica]
capa: curado             # interno | curado
id: referencias-normativas-desde-ias
node_type: Lista
in_force: true
provenance: { instrumento: "Anexos de 2024/2977, 2024/2979, 2024/2981, 2024/2982, 2025/848 (texto enmendado por 2026/1731/1730)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: referencias-tecnicas-eidas-peppelinux }
---

# Referencias normativas — qué estándar técnico referencia cada Implementing Act

## En una frase
El **mapa que conecta ley↔técnica**: tabla de qué norma técnica (ISO, ETSI, IETF, OpenID, W3C, GlobalPlatform...) cita cada acto de ejecución de eIDAS 2, para poder trazar desde una obligación legal al estándar que hay que implementar (y al revés).

## Contexto / dónde encaja
Es el **entregable puente** entre [[implementing-acts-mapa]] (qué acto hace qué) y las fichas técnicas de `03-formatos`, `04-protocolos`, `05-confianza-pki`, `06-firma-etsi`. Si una ficha técnica dice "implementamos ISO 18013-5", aquí se ve **qué acto lo exige** y en qué anexo.

AVISO de fuente: los literales de anexo se han contrastado contra resúmenes estructurados por acto (tracker regulatorio) porque las páginas HTML de EUR-Lex no se dejaban extraer; **los números concretos de versión deben verificarse contra el PDF oficial** antes de citar en una entrega. Marcado "(sin confirmar)" lo no verificado de primera mano.

> **Corroboración externa:** [[referencias-tecnicas-eidas-peppelinux]] contiene la extracción automática (herramienta de peppelinux) de las citas acto→spec con versión y CELEX para 28 actos. Úsalo como segunda fuente para contrastar versiones aquí; ante discrepancia, **gana EUR-Lex**, no la extracción automática.

## Cómo funciona (lo real, no la teoría)

### Tabla maestra: estándar → acto que lo referencia → para qué
| Estándar / spec | Acto (Implementing Regulation) | Anexo / artículo | Para qué lo usa |
|---|---|---|---|
| **ISO/IEC 18013-5:2021** (mdoc / mDL) | 2024/2982; 2024/2979; 2024/2977 | 2982 Annex (Art. 5); 2979 Annex II; 2977 | Formato de credencial mdoc y esquema de presentación |
| **ISO/IEC TS 18013-7:2024** (mdoc online) | 2024/2982 | Annex | Presentación mdoc en línea (remote) |
| **SD-JWT VC** (IETF) | 2024/2979 (Annex II, cl. 5, añadido por 2026/1731); 2024/2977 | — | Formato de credencial SD-JWT VC con divulgación selectiva |
| **ISO/IEC mdoc** (perfil) | 2024/2979 (Annex II, cl. 6, añadido por 2026/1731) | — | Perfil mdoc de atributo |
| **OpenID4VP** (perfil **HAIP**) | 2024/2982 (vía enmienda 2026/1731) | Annex | Protocolo de presentación de credenciales *(sin confirmar cláusula exacta)* |
| **OpenID4VCI** (emisión) | 2024/2982 / 2024/2977 (stack vía 2026/1731) | — | Protocolo de emisión *(sin confirmar acto/cláusula exacta; aparece en guías del stack)* |
| **IETF Token Status List** | 2024/2982 / 2024/2979 (vía 2026/1731) | — | Revocación/estado de credenciales *(sin confirmar cláusula; confirmado como parte del stack fijado en 2026)* |
| **W3C Verifiable Credentials Data Model 1.1** (3-mar-2022) | 2024/2979 (Annex II); 2024/2977 | — | Modelo de datos original; **retirado del texto operativo por 2026/1731** |
| **ETSI TS 119 472-1 V1.2.1** | 2024/2977 | cl. 5 y 6 | Perfil de atestación electrónica de atributos (EAA) |
| **ETSI TS 119 182-1 V1.2.1 (2024-07)** — JAdES | 2024/2979 | Annex IV | Formato de firma JAdES (opcional) |
| **ETSI EN 319 142-1 V1.1.1** — PAdES | 2024/2979 | Annex IV | Formato de firma PAdES (**obligatorio**) |
| **ETSI EN 319 132-1 V1.2.1** — XAdES | 2024/2979 | Annex IV | Firma XAdES (opcional) |
| **ETSI EN 319 122-1 V1.3.1** — CAdES | 2024/2979 | Annex IV | Firma CAdES (opcional) |
| **ETSI EN 319 162-1/-2 V1.1.1** — ASiC | 2024/2979 | Annex IV | Contenedor ASiC (opcional) |
| **ETSI EN 319 411-1 v1.4.1 (2023-10)** — NCP | 2025/848 | Annexes IV y V | Política de certificados de acceso y de registro de RP |
| **ETSI TS 119 612** (Trusted Lists) | 2024/2980 / 2025/2164 | — | Formato de listas de confianza *(sin confirmar: citado vía ARF, no verificado en el texto del acto)* |
| **ETSI TS 119 602** (Trusted entity lists / LoTE) | (ARF / 2024/2980) | — | Listas de entidades de confianza *(sin confirmar en el texto del acto)* |
| **IETF RFC 7515** (JWS) | 2025/848 | Annex II | Firma de la información de registro |
| **IETF RFC 7519** (JWT) | 2025/848 | Annex V | Formato de certificado de registro |
| **IETF RFC 8392** (CWT, CBOR Web Token) | 2025/848 | Annex V | Formato de certificado de registro (CBOR) |
| **IETF RFC 9162** (Certificate Transparency v2.0) | 2025/848 | Annex IV | Logging de certificados de acceso emitidos |
| **IETF RFC 5322** | 2024/2977 | — | Formato de dirección de email (atributo) |
| **OpenAPI 3 / REST / JSON** | 2025/848 | Annex II | API común de registro de RP |
| **Cloud Signature Consortium (CSC) API v2.0 (2023-04-20)** | 2024/2979 | Annex IV | API de creación de firma |
| **W3C WebAuthn Level 2 (8-abr-2021)** | 2024/2979 | Annex V | Seudónimos |
| **ISO 3166-1 (alpha-2)** | 2025/848; 2024/2977 | 848 Annex I; 2977 | Prefijos de país en identificadores |
| **ISO 3166-2:2020** | 2024/2977 | cl. 8 | Códigos de subdivisión de país |
| **ISO/IEC 5218** | 2024/2977 | — | Codificación de sexo (0/1/2/9) |
| **ISO 19794-5 / ISO 39794** | 2024/2977 | — | Imagen facial (atributo retrato) |
| **GSMA SAM.01 v1.1 (2023)** | 2024/2979 | Annex I | Elemento seguro (Secured Applications for Mobile) |
| **GlobalPlatform** GPC_GUI_217 v1.0; GPC_SPE_034 v2.3.1; GPC_SPE_007 Amd A; GPC_SPE_013 Amd D (SCP03); GPC_SPE_093 Amd F (SCP11); GPD_SPE_075 OMAPI v3.3 | 2024/2979 | Annex I | Elemento seguro / canal seguro / OMAPI |
| **EN ISO/IEC 17065:2012, 17067:2013, 17025:2017, 17020:2012, 17021-1:2015, 17029:2019** | 2024/2981 | — | Evaluación de conformidad / certificación de wallets |
| **EN ISO/IEC 30111:2019** | 2024/2981 | — | Gestión de vulnerabilidades |
| **EUCC** (vía Reg. 2024/482) / Cyber Resilience Act | 2024/2981 | — | Esquema de ciberseguridad de referencia |

### Lectura por acto (resumen rápido)
- **2024/2977 (PID/EAA)**: ETSI TS 119 472-1; SD-JWT VC + mdoc ISO; ISO 3166-1/-2, ISO/IEC 5218, ISO 19794-5/39794; RFC 5322. W3C VC DM 1.1 retirado por 2026/1731.
- **2024/2979 (core functions)**: GlobalPlatform/GSMA (elemento seguro); ISO 18013-5 + W3C VC DM 1.1 (atributos); familia ETSI *AdES (PAdES oblig., resto opc.) + CSC API v2.0; WebAuthn L2 (seudónimos). SD-JWT VC y mdoc añadidos por 2026/1731.
- **2024/2980 (notificaciones/listas)**: no nombra TS concretas en el articulado accesible; "state-of-the-art TLS" + specs de estructura de lista (formato tipo Trusted List, sin confirmar el número ETSI).
- **2024/2981 (certificación)**: familia EN ISO/IEC 1702x + 30111; EUCC / Cyber Resilience Act. No cita Common Criteria (15408) explícitamente en la página consultada.
- **2024/2982 (protocolos/interfaces)**: original solo ISO 18013-5:2021 + ISO/IEC TS 18013-7:2024; **OpenID4VP/HAIP y Token Status List entran por 2026/1731**.
- **2025/848 (registro RP)**: ETSI EN 319 411-1; RFC 7515/7519/8392/9162; OpenAPI 3/REST/JSON; ISO 3166-1.

## Qué dice la norma vs qué hacemos nosotros
- **El "stack moderno" (SD-JWT VC + mdoc + OpenID4VP/HAIP + Token Status List) no está en el texto de noviembre-2024; lo fija la enmienda 2026/1731 (15-jul-2026).** Cuando el proyecto dice "cumplimos OpenID4VP", la base legal es el **2024/2982 enmendado**, no el original. Importante al citar fechas de obligación.
- Lo que **ya implementamos y casa directo**: ISO 18013-5 (mdoc), SD-JWT VC, JAdES (ETSI TS 119 182-1), Token Status List para revocación, y los certificados de acceso/registro de RP (WRPAC/WRPRC) alineados con 2025/848 + ETSI EN 319 411-1. Ver notas internas de trust y firma mdoc.
- **Trusted Lists**: en nuestro stack (CEBSI/AEAD) manejamos formatos LoTE/LoTL y ETSI TS 119 612 / 119 602; esa exigencia viene por la vía 2024/2980 + 2025/2164 y la ARF, pero **el número ETSI exacto no está verificado en el articulado del acto** (sí en la ARF). Ver [[../../30-interno/trust-trusted-lists-registros-rp]].

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **La versión del estándar importa y cambia con las enmiendas.** Los anexos fijan versión concreta (p.ej. JAdES TS 119 182-1 **V1.2.1**, EN 319 411-1 **v1.4.1**). 2026/1731 reescribió varias. No asumir "la última de ETSI": usar la versión del anexo vigente.
- **Mismo estándar, varios actos.** ISO 18013-5 aparece en 2982, 2979 y 2977 con roles distintos (presentación vs formato de atributo vs PID). Al trazar un requisito, identificar **cuál** acto lo pide para no mezclar obligaciones.
- **OpenID4VCI no aparece claramente nombrado en el articulado accesible**: en guías del stack sale como protocolo de emisión, pero su anclaje legal exacto (acto+cláusula) está **sin confirmar**. Verificar en el PDF de 2024/2982 enmendado antes de citarlo como obligación.
- **El W3C VC Data Model 1.1 fue "degradado"**: seguía en el anexo original pero 2026/1731 lo saca del texto operativo (los recitales dicen que se volverá a soportar cuando haya perfiles nuevos). Una ficha que diga "obligatorio W3C VC" está desactualizada.
- **EUR-Lex HTML no siempre es extraíble**; el **PDF oficial** (`/oj/eng/pdf`) es la fuente para verificar literales de anexo. Los números de esta tabla vienen de resúmenes estructurados y hay que contrastarlos.

## Preguntas abiertas / sin confirmar
- Cláusula/anexo exactos donde 2026/1731 ancla **OpenID4VP (HAIP)**, **OpenID4VCI** y **Token Status List** dentro de 2024/2982 (y/o 2024/2979). Verificar en el PDF del acto enmendado.
- ¿Nombra 2024/2980 / 2025/2164 **ETSI TS 119 612 / 119 602** por número, o solo "especificaciones de estructura de lista"? Confirmar; hoy la atadura al número ETSI la hereda la ARF, no (verificado) el acto.
- ¿Cita 2024/2981 algún perfil **Common Criteria / ISO 15408** (vía EUCC) de forma explícita, o solo por remisión al esquema EUCC? Confirmar.
- Versiones exactas tras 2026/1731 de los estándares que la enmienda tocó (pueden haber subido respecto a las de 2024).
- Anclaje legal de **HAIP** (OpenID High Assurance Interoperability Profile): ¿se cita como documento OIDF concreto con versión? Confirmar.

## Referencias
- Fuente oficial (verificar literales en PDF): EUR-Lex ELI de cada acto — `data.europa.eu/eli/reg_impl/2024/2977|2979|2980|2981|2982/oj`, `/2025/848/oj`, `/2026/1731/oj`, `/2026/1730/oj`.
- Resúmenes estructurados por acto (secundario, contrastar): `https://docs.igrant.io/regulations/` (páginas por acto: pid-and-eaass, integrity-and-core-functions, protocols-and-interfaces, certification, registration-relying-parties, wallet-standards-update).
- Material interno relacionado: [[implementing-acts-mapa]], [[eidas2-reglamento]], [[../../30-interno/trust-trusted-lists-registros-rp]], [[../../30-interno/firma-mdoc-certs-x5c]], [[../../30-interno/status-lists-revocacion]].
- Personas que saben de esto: (por asignar).

---
tema: ARF — Estándares técnicos referenciados como normativos
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specifications (eudi.dev)"
version_norma: ARF v3.0.0 (2026-07-23)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, iso18013, openid4vci, openid4vp, sd-jwt-vc, etsi, trusted-lists, status-list, estandares]
capa: curado             # interno | curado
id: arf-referencias-normativas
node_type: Lista
in_force: true
provenance: { instrumento: "ARF v3.0.0 (2026-07-23)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF — Estándares técnicos referenciados como normativos

## En una frase
Lista de referencia de los estándares técnicos (ISO, IETF, OpenID, ETSI, W3C, ENISA, CSC) que el ARF cita como normativos para construir una EUDI Wallet interoperable; es la tabla que hay que cruzar con el resto del corpus para saber "qué estándar cubre qué pieza".

## Contexto / dónde encaja
Este es el **entregable clave** para cruzar con las demás fichas: formato de credencial, emisión, presentación, confianza y firma. Deriva de la sección de referencias del Main Document y de la página de *Technical Specifications* del ARF v3.0.0. Ver visión general en [[arf-vision-general]].

## Cómo funciona (lo real, no la teoría) — Tabla de estándares normativos

### Formato de credencial / modelo de datos
| Estándar | Para qué lo usa el ARF |
|---|---|
| **ISO/IEC 18013-5** (mDL) | Formato de credencial **mdoc/CBOR** y app de permiso de conducir móvil; base técnica del mDL Rulebook. Usado en requisitos de wallet, issuer, relying party y protocolo. |
| **SD-JWT VC** (draft-ietf-oauth-sd-jwt-vc-13) | Formato de credencial verificable basado en JWT con *divulgación selectiva*; formato alternativo al mdoc (p.ej. PID en SD-JWT VC). |
| **SD-JWT** (RFC 9901) | Mecanismo de *selective disclosure* sobre JWT en el que se apoya SD-JWT VC. |

### Presentación y emisión (protocolos)
| Estándar | Para qué lo usa el ARF |
|---|---|
| **OpenID4VCI 1.0** (OpenID for Verifiable Credential Issuance) | Protocolo de **emisión** de credenciales a la wallet. |
| **OpenID4VP 1.0** (OpenID for Verifiable Presentations) | Protocolo de **presentación** de credenciales a relying parties. |
| **OpenID4VC High Assurance Interoperability Profile 1.0** (HAIP) | Perfil restringido de interoperabilidad sobre OpenID4VCI/VP para alta garantía. |
| **ISO/IEC 18013-7** | *Add-on* de presentación en remoto/online para mDL; usado en requisitos de relying party y protocolo. |

### Estado / revocación
| Estándar | Para qué lo usa el ARF |
|---|---|
| **IETF Token Status List** (draft-ietf-oauth-status-list-13) | Estado y **revocación** de credenciales. |

### Confianza (trusted lists y certificados)
| Estándar | Para qué lo usa el ARF |
|---|---|
| **ETSI TS 119 612** | **Trusted Lists** (listas de confianza). |
| **ETSI TS 119 602** | Modelo de datos para listas de entidades de confianza. |
| **ETSI TS 119 412-6** | Perfiles de certificado para proveedores de PID, wallet, EAA, QEAA y PSBEAA. |
| **ETSI TS 119 411-8** | Política de certificados de acceso para relying parties de la wallet. |
| **ETSI TS 119 475** | Atributos de relying party que sustentan las decisiones de autorización del usuario. |
| **ETSI TS 119 472-1/-2/-3** | Perfiles de atestación: general (-1), presentación a relying parties (-2), emisión (-3). |

### Firma electrónica (AdES / firma remota)
| Estándar | Para qué lo usa el ARF |
|---|---|
| **ETSI EN 319 142-1** (PAdES) | Firmas digitales de documentos PDF. |
| **ETSI TS 119 432** | Protocolos de creación de firma digital **remota**. |
| **ETSI TS 119 431-1** | Requisitos de política y seguridad para servicios remotos QSCD/SCDev. |
| **CSC API v2.2.0.0** + **CSC API Data Model v1.0.0** | Arquitectura, protocolo y modelo de datos de **firma remota** (Cloud Signature Consortium). |

### Autenticación y criptografía
| Estándar | Para qué lo usa el ARF |
|---|---|
| **W3C WebAuthn Level 2** | Autenticación con clave pública. |
| **ENISA CCG — Agreed Cryptographic Mechanisms v2** | Mecanismos criptográficos aprobados. |
| **ENISA EUCC — Guidelines Cryptography v2** | Guía criptográfica para la certificación EUCC. |

## Qué dice la norma vs qué hacemos nosotros
Cruzar cada fila con la implementación real:
- mdoc/ISO 18013-5 → firma por credencial en CEBSI, mDL (ver memoria interna).
- OpenID4VCI/VP → EUDIPLO / issuer.
- Trusted lists ETSI → modelo de confianza (pendiente; blocker conocido con `trust_lists` shape en verifier-mdoc).
Marcar desviaciones donde las haya.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Los estándares referenciados son **versiones concretas y a menudo drafts** (SD-JWT VC draft-13, Status List draft-13). Un cambio de draft puede romper interoperabilidad: anclar a la versión exacta del ARF.
- **DCQL** (Digital Credentials Query Language): no aparece como entrada propia en la página de Technical Specifications consultada, pero es parte de **OpenID4VP 1.0** (sustituye al antiguo Presentation Exchange). Tratarlo como incluido en OpenID4VP. (sin confirmar como entrada normativa independiente)
- **JAdES / ISO/IEC 23220 / RFC 8949 (CBOR) / RFC 7519 (JWT)** no aparecen listados explícitamente en la página de *Technical Specifications* consultada; CBOR/JWT entran implícitamente vía ISO 18013-5 (mdoc) y SD-JWT. Verificar en la sección 10 (References) del Main Document. (sin confirmar)
- La página distingue entre **estándares referenciados** y las **Technical Specifications (TS1–TS14)** propias del ecosistema (WUA, ZKP, registro de RP, portabilidad, wallet-to-wallet, SCA...), que no son estándares externos sino specs de la CE.

## Preguntas abiertas / sin confirmar
- Confirmar presencia/ausencia de ISO/IEC 23220 (series), W3C VCDM, JAdES y referencias CBOR/JWT explícitas en la sección 10 del Main Document v3.0.0. (sin confirmar)
- Confirmar el estatus normativo exacto de DCQL (dentro de OpenID4VP vs. referencia aparte).
- Verificar si alguna versión de los drafts IETF ha avanzado a RFC desde la foto de v3.0.0.

## Referencias
- Fuente oficial: https://eudi.dev/latest/technical-specifications/
- Repo ARF: https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework
- Material interno relacionado: [[arf-vision-general]]; memoria interna (firma mdoc por credencial CEBSI, trust_lists verifier-mdoc)
- Personas que saben de esto: "(por asignar)"

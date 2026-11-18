---
tema: Índice del corpus de normas EUDI y mapa de referencias IA/ARF → estándares
estado: borrador
fuente: norma
actualizado: 2026-11-12
responsable: (por asignar)
tags: [indice, mapa, referencias-normativas, eidas2, implementing-acts, arf, etsi, iso, ietf, openid]
capa: curado
id: 00-indice-y-mapa-referencias
node_type: Lista
in_force: true
provenance: { instrumento: "norma", fecha_consulta: 2026-11-13 }
---

# Corpus de normas EUDI — índice y mapa de referencias

Índice de las fichas de `10-normas/` y, sobre todo, el **mapa que conecta la ley con la técnica**:
qué estándar técnico referencia cada Implementing Act (IA) y el ARF. Construido por investigación
en fuentes oficiales (EUR-Lex, Comisión Europea, GitHub del ARF, ETSI, IETF, OpenID Foundation).

> ✅ **EUR-Lex verificado (2026-11-12)**: los 15 instrumentos (Reglamento base 2024/1183 + actos de
> ejecución 2977/2979/2980/2981/2982, paquete 2025 846/847/848/849/1569/2164 y enmiendas 2026
> 1730/1731/1735) se leyeron en su **texto oficial** en EUR-Lex y los anclajes de estándar están
> confirmados por acto/anexo. Detalle en [`01-marco-legal/_tracker-eur-lex.md`](01-marco-legal/_tracker-eur-lex.md).
> 910/2014 consolidado queda por referencia. Sigue siendo corpus técnico, no asesoría legal: para una
> obligación concreta, cita el artículo/anexo del acto. Vigilar nuevos actos y versiones consolidadas.

## Hallazgos clave (léelos antes de usar el mapa)

1. **La enmienda (UE) 2026/1731 (15-jul-2026) reescribió el stack técnico.** ✅ *Verificada en el
   texto oficial de EUR-Lex.* Fija SD-JWT VC (cl.5) y mdoc ISO (cl.6) para el PID, OpenID4VC-HAIP y
   ISO/IEC 18013-7:2025 para presentación, y Token Status List (**draft-20**) para revocación, sobre
   los 4 actos núcleo. **Corrección**: W3C VCDM **no se retira** — la wallet lo soportará "cuando
   estén disponibles los nuevos perfiles" (queda condicionado). Firma del PID: **CB-AdES** (mdoc) y
   JWS x5t#S256 (SD-JWT VC); WIA/Key Attestation con **JAdES baseline B**. Detalle completo en
   [`01-marco-legal/_tracker-eur-lex.md`](01-marco-legal/_tracker-eur-lex.md).
2. **ARF vigente = v3.0.0 (23-jul-2026)**; documento vivo en eudi.dev/latest. Sus Technical
   Specifications (TS1–TS14) son la fuente más operativa de "qué estándar y versión".
3. **OpenID4VP 1.0 Final eliminó Presentation Exchange**: DCQL es el único lenguaje de consulta.
4. **SD-JWT ya no es draft**: es RFC 9901 (nov-2025). SD-JWT VC sigue en draft (draft-26).
5. **Firma: ojo a la confusión** — JAdES/PAdES/etc. son para la **QES de documentos del usuario**;
   las **credenciales** (SD-JWT VC, mdoc) se firman con JOSE/COSE puro, no con JAdES.
7. **Firma del PID mdoc = CB-AdES** (ETSI TS 119 152-1): COSE_Sign1 (IssuerAuth/MSO) + x5chain (RFC 9360)
   + header params AdES. Un COSE_Sign1 mdoc válido **no es CB-AdES** hasta añadir esos params. Ver
   [`06-firma-etsi/etsi-119-152-1-cb-ades.md`](06-firma-etsi/etsi-119-152-1-cb-ades.md).
8. **Cripto (TS 119 312 / ECCG ACM v2)**: ECDSA P-256/P-384 y SHA-2 = recomendados; **RSA-2048 en
   sunset** (no emitir nuevos tras 2026-12-31); PQC (ML-DSA/SLH-DSA) emergente. EdDSA no está en el ECCG.
9. **SD-JWT VC draft-26**: el `typ`/media-type cambió de `vc+sd-jwt` a **`dc+sd-jwt`** — material
   antiguo rompe la validación de `typ`. Token Status List pinado a **draft-21** (IA) vs draft-14 (HAIP).
6. **Emisión: grant del PID/EAA Provider = al menos uno** (authz_code **o** pre-auth_code), verificado
   en el texto de **ETSI TS 119 472-3** (GEN-REQ-4.1-04, ISS-CRED-OFFER-4.3-01), incorporada por
   **2026/1731** a 2024/2982. La **Wallet** soporta ambos (GEN-REQ-4.1-03). 2026/1731 **anula** (Void)
   la restricción de presencia física / LoA HIGH sobre pre-auth (GEN-REQ-4.1-05). → pre-auth-only es
   conforme. (OJO: HAIP cl.4 por sí solo diría "issuer MUST authz_code", pero TS 119 472-3 lo
   sobrescribe para EUDI.) Ver [`04-protocolos/etsi-119-472-3-emision.md`](04-protocolos/etsi-119-472-3-emision.md).
   ⚠️ HAIP fija **Token Status List draft-14** mientras el CIR 2026/1731 fija **draft-20** — discrepancia a vigilar.

## Índice de fichas por familia

| Familia | Fichas |
|---|---|
| **01 Marco legal** | [eidas2-reglamento](01-marco-legal/eidas2-reglamento.md) · [implementing-acts-mapa](01-marco-legal/implementing-acts-mapa.md) · [referencias-normativas-desde-ias](01-marco-legal/referencias-normativas-desde-ias.md) · [permiso-conducción-móvil mDL](01-marco-legal/permiso-conduccion-movil-mdl.md) · [tracker EUR-Lex](01-marco-legal/_tracker-eur-lex.md) |
| **02 ARF** | [arf-vision-general](02-arf/arf-vision-general.md) · [arf-referencias-normativas](02-arf/arf-referencias-normativas.md) · **barrido completo v3.0.0** → [02-arf/eudi-dev-3.0.0/](02-arf/eudi-dev-3.0.0/README.md) (main doc, anexos, rulebooks PID/mDL, TS1–TS14) |
| **03 Formatos** | [iso-18013-5-mdoc-mdl](03-formatos/iso-18013-5-mdoc-mdl.md) · [iso-18013-7-presentacion-online](03-formatos/iso-18013-7-presentacion-online.md) · [sd-jwt-vc](03-formatos/sd-jwt-vc.md) · [cbor-cose-base](03-formatos/cbor-cose-base.md) |
| **04 Protocolos** | [openid4vci](04-protocolos/openid4vci.md) · [openid4vp](04-protocolos/openid4vp.md) · [dcql](04-protocolos/dcql.md) · [siopv2-y-client-auth](04-protocolos/siopv2-y-client-auth.md) · [token-status-list](04-protocolos/token-status-list.md) · [**haip**](04-protocolos/haip.md) |
| **05 Confianza / PKI** | [modelo-confianza-eudi](05-confianza-pki/modelo-confianza-eudi.md) · [access-certificates-y-registros](05-confianza-pki/access-certificates-y-registros.md) · **ETSI (texto real):** [119-612 trusted-lists](05-confianza-pki/etsi-119-612-trusted-lists.md) · [319-401](05-confianza-pki/etsi-319-401.md) · [319-411-1](05-confianza-pki/etsi-319-411-1.md) · [319-411-2](05-confianza-pki/etsi-319-411-2.md) · [119-411-8 WRPAC](05-confianza-pki/etsi-119-411-8-rpac.md) · [319-412-1](05-confianza-pki/etsi-319-412-1.md) · [319-412-2](05-confianza-pki/etsi-319-412-2.md) · [319-412-3](05-confianza-pki/etsi-319-412-3.md) · [perfiles-certificado (índice)](05-confianza-pki/perfiles-certificado-etsi.md) · [119-475 RP](05-confianza-pki/etsi-119-475-rp-registration.md) · [119-478 fuentes auténticas](05-confianza-pki/etsi-119-478-authentic-sources.md) · [119-471 EAASP](05-confianza-pki/etsi-119-471-eaasp.md) · [119-472-2 presentación](05-confianza-pki/etsi-119-472-2-presentacion.md) · **nuevas:** [119-472-1 general](05-confianza-pki/etsi-119-472-1-atestacion-general.md) · [119-461 identity-proofing](05-confianza-pki/etsi-119-461-identity-proofing.md) · [119-412-6 perfil-cert EUDI](05-confianza-pki/etsi-119-412-6-perfil-cert-eudi.md) · [319-412-5 QCStatements](05-confianza-pki/etsi-319-412-5-qcstatements.md) · [119-602 LoTE datamodel](05-confianza-pki/etsi-119-602-trusted-list-datamodel.md) · [119-615 TL procedures](05-confianza-pki/etsi-119-615-trusted-lists-procedures.md) |
| **06 Firma ETSI** (texto real) | [jades-119-182-1](06-firma-etsi/jades-119-182-1.md) · [cades-en-319-122](06-firma-etsi/cades-en-319-122.md) · [xades-en-319-132](06-firma-etsi/xades-en-319-132.md) · [pades-en-319-142](06-firma-etsi/pades-en-319-142.md) · [asic-en-319-162](06-firma-etsi/asic-en-319-162.md) · [creacion-validacion-en-319-102-1](06-firma-etsi/creacion-validacion-en-319-102-1.md) · [119-431-1 remota TSP](06-firma-etsi/etsi-119-431-1-firma-remota-tsp.md) · [119-432 remota protocolo](06-firma-etsi/etsi-119-432-firma-remota-protocolo.md) · [firma-remota-qes (índice)](06-firma-etsi/firma-remota-qes.md) · [TR 119-476 ZKP](06-firma-etsi/etsi-tr-119-476-seleccion-disclosure-zkp.md) · **nuevas:** [119-152-1 CB-AdES](06-firma-etsi/etsi-119-152-1-cb-ades.md) · [119-102-2 validation-report](06-firma-etsi/etsi-119-102-2-validation-report.md) · [119-101 sig-app](06-firma-etsi/etsi-119-101-sig-app-policy.md) · [119-172-1](06-firma-etsi/etsi-119-172-1-signature-policies.md) · [119-172-4](06-firma-etsi/etsi-119-172-4-validation-policy.md) |
| **07 IETF** (RFC/drafts, texto real) | JOSE/JWT: [jws](07-ietf/jose-jws-rfc7515.md) · [jwe](07-ietf/jose-jwe-rfc7516.md) · [jwk](07-ietf/jwk-rfc7517.md) · [jwa](07-ietf/jwa-rfc7518.md) · [jwt](07-ietf/jwt-rfc7519.md) · [thumbprint](07-ietf/jwk-thumbprint-rfc7638.md) · [cnf](07-ietf/cnf-rfc7800.md) · [sd-jwt rfc9901](07-ietf/sd-jwt-rfc9901.md). OAuth2: [familia](07-ietf/oauth2-familia.md) · [pkce](07-ietf/pkce-rfc7636.md) · [jar](07-ietf/jar-rfc9101.md) · [par](07-ietf/par-rfc9126.md) · [dpop](07-ietf/dpop-rfc9449.md) · [wallet-attestation](07-ietf/attestation-based-client-auth-draft.md). CBOR/COSE/X.509: [cbor](07-ietf/cbor-rfc8949.md) · [cose](07-ietf/cose-rfc9052-9053.md) · [cwt](07-ietf/cwt-rfc8392.md) · [x509](07-ietf/x509-rfc5280.md) · [trust-anchor](07-ietf/trust-anchor-rfc5914.md) · [norevavail](07-ietf/norevavail-rfc9608.md) |
| **08 Criptografía** | [ETSI 119 312 crypto-suites](08-criptografia/etsi-119-312-crypto-suites.md) · [ECCG ACM v2](08-criptografia/eccg-agreed-crypto-mechanisms-v2.md) |
| **09 Servicios de confianza** (adyacentes al wallet) | Validación [119 441](09-servicios-confianza/etsi-119-441-validacion-tsp.md) · Conservación [119 511](09-servicios-confianza/etsi-119-511-conservacion.md) · Timestamp [319 421](09-servicios-confianza/etsi-319-421-timestamp-tsp.md)/[319 422](09-servicios-confianza/etsi-319-422-timestamp-protocolo.md) · QERDS [serie 319 522](09-servicios-confianza/etsi-319-522-erds-serie.md) ([521 provider](09-servicios-confianza/etsi-319-521-erds-provider.md), [522-1](09-servicios-confianza/etsi-319-522-1-erds-framework.md)/[522-2](09-servicios-confianza/etsi-319-522-2-erds-semantica.md)/[522-3](09-servicios-confianza/etsi-319-522-3-erds-formatos.md)/[522-4 bindings](09-servicios-confianza/etsi-319-522-4-erds-bindings.md)) |
| **10 Casos de uso** (manuales oficiales CE, capa de aplicación) | [catálogo (20 casos)](10-casos-de-uso/catalogo-casos-de-uso.md) · publicados: [PID](10-casos-de-uso/caso-pid-identificacion.md) · [eSignature](10-casos-de-uso/caso-esignature.md) · [mDL](10-casos-de-uso/caso-mdl.md) · [proximidad](10-casos-de-uso/caso-identificacion-proximidad.md) · [pagos/SCA](10-casos-de-uso/caso-payment-authentication.md) · [edad](10-casos-de-uso/caso-age-verification.md) · [DTC viaje](10-casos-de-uso/caso-dtc-travel.md) · [ePrescription](10-casos-de-uso/caso-eprescription.md) · [EHIC](10-casos-de-uso/caso-ehic.md) |
| **11 Normativa satélite** (capa jurídica ES/UE adyacente) | [catálogo](11-normativa-satelite/catalogo-normativa-satelite.md) · Admin-e: [Ley 39/2015](11-normativa-satelite/ley-39-2015-procedimiento-administrativo.md) · [Ley 40/2015](11-normativa-satelite/ley-40-2015-regimen-juridico-sector-publico.md) · [RD 203/2021](11-normativa-satelite/rd-203-2021-administracion-electronica.md). Identidad: [RD 255/2025 DNI](11-normativa-satelite/rd-255-2025-dni.md) · [LO 4/2015](11-normativa-satelite/lo-4-2015-seguridad-ciudadana-dni.md) · [C.Civil repr.](11-normativa-satelite/codigo-civil-menores-representacion.md). Confianza: [Ley 6/2020](11-normativa-satelite/ley-6-2020-servicios-confianza.md). Seguridad/Interop: [ENS RD 311/2022](11-normativa-satelite/rd-311-2022-ens.md) · [ENI RD 4/2010](11-normativa-satelite/rd-4-2010-eni.md). Datos: [RGPD](11-normativa-satelite/rgpd-2016-679.md) · [LOPDGDD](11-normativa-satelite/lopdgdd-3-2018.md). Otras: [Accesibilidad](11-normativa-satelite/rd-1112-2018-accesibilidad.md) · [AI Act](11-normativa-satelite/reg-2024-1689-ia.md) · [LSSI](11-normativa-satelite/ley-34-2002-lssi.md) |

## Mapa 1 — Implementing/Delegated Acts → estándares que referencian

Actos (tras las enmiendas 2025–2026). Fechas y anclajes exactos **(sin confirmar)** donde se indica.

| Implementing Act | Tema | Estándares referenciados (según investigación) |
|---|---|---|
| **2024/2977** | PID y (Q)EAA — atributos | ISO/IEC 18013-5; VC Data Model 1.1 *(retirado por 2026/1731)*; SD-JWT VC; ISO 3166-1/-2, ISO/IEC 5218, ISO 19794-5 / ISO 39794 (facial); RFC 5322; ETSI TS 119 472-1 (perfil EAA) |
| **2024/2979** | Integridad y funciones núcleo | SD-JWT VC *(vía 2026/1731)*; Token Status List *(vía 2026/1731, sin confirmar)*; **ETSI firma Annex IV**: JAdES TS 119 182-1, PAdES EN 319 142-1 *(obligatorio)*, XAdES EN 319 132-1, CAdES EN 319 122-1, ASiC EN 319 162-1/-2, CSC API v2.0; W3C WebAuthn L2 (Annex V); GlobalPlatform/GSMA (Annex I) |
| **2024/2980** | Notificaciones y publicación de listas | ✅ Solo **IETF RFC 3647** (política de certificados de registradores/wallet/PID/WRPAC providers). **NO cita ETSI TS 119 612/602 por número**; el formato de las listas lo fija la Comisión aparte (**CID 2025/2164** → TS 119 612 v2.4.1). |
| **2024/2981** | Certificación | EN ISO/IEC 17065/17067/17025/17020/17021-1/17029, ISO/IEC 30111; EUCC (Reg. 2024/482); Cyber Resilience Act |
| **2024/2982** | Protocolos e interfaces | ✅ *Original*: solo **ISO/IEC 18013-5:2021** + **ISO/IEC TS 18013-7:2024** (Anexo, Art.5). **OpenID4VC-HAIP + ISO 18013-7:2025 añadidos por 2026/1731** (perfiles 'ISO mdocs'/'IETF SD-JWT VCs'; RP access cert = ETSI TS 119 475). El original NO citaba OpenID4VCI/VP. |
| **2025/846** | Identity matching | — (procedimental; sin estándar técnico destacado) |
| **2025/847** | Notificación de brechas | — |
| **2025/848** (+ enmienda **2026/1730**) | Registro de relying parties | RFC 7519 (JWT) + RFC 8392 (CWT) (WRPRC), OpenAPI v3, ISO 3166-1. Certs: original **ETSI EN 319 411-1 v1.4.1 NCP** (Annex IV/V) → **2026/1730** lo actualiza: **WRPAC = ETSI TS 119 411-8 v1.1.1 (2025-10)**, **WRPRC = ETSI TS 119 475 v1.2.1 (2026-03)**, y WRPRC **emitido automáticamente**. |
| **2025/849** | Lista de wallets certificadas | — |
| **2025/1569** | (Q)EAA | (completa 2024/2977) |
| **2025/2164** | Formato de Trusted List (modifica ID 2015/1505) | ✅ **ETSI TS 119 612 v2.1.1 → v2.4.1**; interpretación QC vía **ETSI EN 319 412-5** (QcStatements/QcType OIDs); firma XMLDSig; ISO 3166-1. Aplica desde 29-abr-2026. |
| **2026/1730** | Actualiza registro de RP | Introduce emisión automática del WRPRC; fija **WRPAC = ETSI TS 119 411-8 v1.1.1** y **WRPRC = ETSI TS 119 475 v1.2.1** (confirmado vía EUR-Lex, ver `_tracker-eur-lex.md`) |
| **2026/1731** | Actualiza estándares de los 4 actos núcleo (15-jul-2026) | Fija el stack moderno: SD-JWT VC, mdoc ISO, OpenID4VP/HAIP, Token Status List; **retira VC Data Model 1.1** |
| **2026/1735** (modifica 2025/1569) | Actualiza estándares de (Q)EAA | ✅ **ETSI TS 119 471 v1.1.1 (2025-05)** (EAASP), **EN 319 401 v3.2.1 (2026-01)**, ECCG crypto, FIPS 140-3, ISO/IEC 15408:2022, EUCC (2024/482+3144); verificación de fuentes auténticas = **ETSI TS 119 478 v1.1.1 (2026-01)**. |

## Mapa 2 — ARF v3.0.0 → estándares (Technical Specifications)

Fuente: eudi.dev/latest/technical-specifications. Es el listado más operativo y actual.

| Área | Estándares que referencia el ARF |
|---|---|
| Formato credencial | ISO/IEC 18013-5 (mDL/mdoc); SD-JWT VC (draft-ietf-oauth-sd-jwt-vc); SD-JWT = RFC 9901 |
| Presentación | OpenID4VP 1.0 (DCQL dentro); OpenID4VC HAIP 1.0; ISO/IEC 18013-7 (add-on mDL online) |
| Emisión | OpenID4VCI 1.0 |
| Estado / revocación | IETF Token Status List |
| Confianza | ETSI TS 119 612 (Trusted Lists); TS 119 602 (modelo de datos LoTE); TS 119 412-6 (perfiles cert PID/wallet/EAA/QEAA); TS 119 411-8 (access cert de RP); TS 119 475 (atributos de RP); TS 119 472-1/-2/-3 (perfiles de atestación) |
| Firma | ETSI EN 319 142-1 (PAdES); TS 119 432 (firma remota); TS 119 431-1 (servicios remotos QSCD); CSC API v2.2.0.0 + Data Model v1.0.0 |
| Cripto / auth | W3C WebAuthn L2; ENISA CCG Agreed Cryptographic Mechanisms v2; ENISA EUCC Guidelines Cryptography v2 |

### Referencias que SOLO aparecen en el ARF/HLRs/TS (no en los IAs por número)

El ARF v3.0.0 y sus High-Level Requirements citan por número estándares que los Implementing Acts
dejan implícitos. Verificado en el barrido de eudi.dev/3.0.0 (ver
[`02-arf/eudi-dev-3.0.0/`](02-arf/eudi-dev-3.0.0/README.md)):

- **Confianza/RP**: ETSI **TS 119 475** (atributos RP), **TS 119 411-8** (WRPAC), **TS 119 471**
  (revocación de Wallet Unit), **TS 119 472-1/-2/-3** (perfiles de atestación), **TS 119 478**
  (QTSP→fuentes auténticas), **TS 119 612 / TS 119 602** (trusted lists / LoTEs), **EN 319 412-x**
  (perfiles de certificado), **RFC 9162** (Certificate Transparency v2), RFC 5280/3647 (X.509/CP).
- **Firma/QES**: **PAdES EN 319 142-1 v1.2.1**, firma remota **TS 119 431-1/-2 + TS 119 432**,
  **CEN EN 419 241-1 (SCAL2)**, **TS 119 101** (políticas de firma para el usuario).
- **Cripto**: **ECCG Agreed Cryptographic Mechanisms v2** (transversal); ZKP exploratorio con
  **BBS/BBS+/BBS#** (TS14), **zkSNARK** (TS13), base en **ETSI TR 119 476** (TS4).
- **Catálogos (TS11)**: ISO/IEC 15000-3, ISO/IEC 23220, W3C DCAT, W3C SRI, OAuth 2.0 (RFC 7591).
- **Pagos (TS12)**: PSD2 (RTS SCA, Dynamic Linking), ISO 4217/20022.
- **Accesibilidad**: Dir. (UE) 2016/2102 y 2019/882, **EN 301 549**.
- **Revocación**: IETF Token Status List (transversal a WUA, PID y EAA).

> El detalle por TS/HLR está en las fichas de [`02-arf/eudi-dev-3.0.0/`](02-arf/eudi-dev-3.0.0/README.md)
> (documento principal, Annex 1/2, rulebooks PID/mDL, TS1–TS14, Annex 5).

## Versiones de referencia confirmadas (quick-reference)

| Estándar | Versión / draft confirmado | Fuente |
|---|---|---|
| ARF | **v3.0.0** (2026-07-23) | GitHub releases |
| ISO/IEC 18013-5 | :2021 | ISO |
| ISO/IEC TS 18013-7 | **:2025** (2ª ed.) — *el IA 2024/2982 cita :2024* | ISO |
| SD-JWT | **RFC 9901** (2025-11) | IETF |
| SD-JWT VC | draft-26 (2026-11-06) | IETF |
| CBOR / COSE | RFC 8949 / RFC 9052+9053; x5chain = RFC 9360 label 33 | IETF |
| OpenID4VCI | **1.0 Final** (2025-09-16) | OIDF |
| OpenID4VP | **1.0 Final** (2025-07-09) | OIDF |
| OpenID4VC HAIP | 1.0 Final (2025-12) | OIDF |
| Token Status List | draft-21 (en cola del RFC Editor) | IETF |
| Attestation-Based Client Auth | draft-11 (2026-09) | IETF |
| Resource Indicators / PAR | RFC 8707 / RFC 9126 | IETF |
| ETSI TS 119 612 (Trusted Lists) | **v2.4.1** (2025-08) | ETSI |
| ETSI EN 319 411-1 | v1.5.1 (2025-04) — *IA 2025/848 congela NCP de v1.4.1* | ETSI |
| ETSI EN 319 411-2 | v2.6.1 (2025-06) | ETSI |
| ETSI EN 319 411-8 (WRPAC) | v1.1.1 (2025-10) | ETSI |
| ETSI EN 319 412-1 / -2 | v1.6.1 / v2.3.1 | ETSI |
| ETSI TS 119 475 (RP attrs) | v1.2.1 (2026-03) | ETSI |
| ETSI TS 119 182-1 (JAdES) | v1.2.1 (2024-07) | ETSI |
| ETSI EN 319 122-1 (CAdES) | v1.3.1 (2023-06) | ETSI |
| ETSI EN 319 132-1 (XAdES) | **v1.2.1 (2022-02)** (texto ingerido; existe v1.3.1 posterior) | ETSI |
| ETSI EN 319 142-1 (PAdES) | v1.2.1 (2024-01) | ETSI |
| ETSI EN 319 162-1 (ASiC) | v1.1.1 (2016-04) | ETSI |
| ETSI EN 319 102-1 (creación/validación) | v1.4.0 (2024-03) vigente; **ficha ingerida de v1.3.1** (texto disponible) | ETSI |
| ETSI TS 119 431-1 / 432 (firma remota) | v1.3.1 (2024-12) / **v1.2.1 (2020-10)** | ETSI |
| ETSI EN 319 401 (política TSP) | **v3.2.1 (2026-01)** (integra NIS2) | ETSI |
| ETSI TS 119 471 (EAASP) / TS 119 478 (fuentes auténticas) | v1.1.1 (2025-05) / v1.1.1 (2026-01) | ETSI |
| ETSI TS 119 472-2 / -3 (presentación / emisión EAA) | v1.2.1 / V1.1.1 (2026-03) | ETSI |
| CSC API | v2.0.0.2 (IA) — *ARF cita v2.2.0.0* | CSC |

## Discrepancias y pendientes (a cerrar)

- **ISO TS 18013-7**: el IA 2024/2982 cita la ed. **2024**; ISO ya publicó la **2025**. ¿Qué exige
  exactamente el IA tras 2026/1731?
- **CSC API**: IA v2.0.0.2 vs ARF v2.2.0.0. Fijar la versión obligatoria.
- **EN 319 411-1**: discrepancia versión vigente (v1.5.1) vs la congelada por el IA (NCP v1.4.1).
- Anclajes exactos (cláusula/anexo) de SD-JWT VC, OpenID4VCI, Token Status List y TS 119 612/602
  dentro de los IAs núcleo → **extraer de los PDF de EUR-Lex** (no accesibles en esta pasada).
- **Verificación recomendada**: una pasada manual sobre EUR-Lex (PDF) para los puntos "(sin
  confirmar)" y sobre el buscador oficial de ETSI para las versiones de Parts 2 (CAdES/XAdES).

## Cómo mantener esto

- Cada ficha lleva `version_norma`; cuando una norma cambie, actualiza la ficha y esta tabla.
- Las fichas están en `estado: borrador`: requieren una revisión humana (y, para firma/legal,
  contraste con PDF oficial) antes de pasar a `estado: curado` y abrirlas a externos.

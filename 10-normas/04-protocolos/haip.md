---
tema: OpenID4VC High Assurance Interoperability Profile (HAIP) 1.0
estado: borrador
fuente: norma
version_norma: OpenID4VC-HAIP 1.0 Final (2025-12-24)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [haip, openid4vci, openid4vp, emision, presentacion, grants, authorization_code, pre-authorized_code, eudi, fapi2, dpop]
capa: curado
id: haip
node_type: Perfil
in_force: true
provenance: { instrumento: "OpenID4VC-HAIP", version: "1.0 Final (2025-12-24)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: perfila, destino: openid4vci }
  - { tipo: perfila, destino: openid4vp }
  - { tipo: usa, destino: dcql }
  - { tipo: usa, destino: token-status-list }
  - { tipo: usa, destino: sd-jwt-vc }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: ancla-en, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: etsi-119-472-3-emision }
  - { tipo: referencia, destino: referencias-normativas-desde-ias }
  - { tipo: mandatado-por, destino: reg-2026-1731 }
---

# OpenID4VC High Assurance Interoperability Profile (HAIP) 1.0

## En una frase
Perfil de OpenID4VCI + OpenID4VP + SD-JWT VC + ISO mdoc que **fija qué es obligatorio** (de entre
las opciones de esas specs) para interoperar con alta seguridad/privacidad; es el perfil que la
EUDI Wallet adopta para emisión y presentación. Final, 24-dic-2025 (OpenID Foundation).

## Por qué importa en EUDI (cadena vinculante)
HAIP por sí mismo es un estándar OIDF (no ley). Pero se vuelve **obligatorio** para los emisores
EUDI por esta cadena:
- **ETSI TS 119 472-3 V1.1.1 (2026-03), GEN-REQ-4.1-04**: *"When PID Providers and the EAA Providers
  are issuing PIDs and EAAs into the EUDI Wallet, they shall implement the protocol defined in
  OpenID4VCI, specified by the requirements defined for the Issuer in OpenID4VC-HAIP, clause 4 and
  its subclauses, unless specified otherwise in the present document."*
- **TS 119 472-3 está referenciada por el CIR (UE) 2026/1731** (ver [[referencias-normativas-desde-ias]]
  y `../01-marco-legal/_tracker-eur-lex.md`) → por esa vía, **HAIP clause 4 (requisitos del Issuer)
  es de obligado cumplimiento** para PID/EAA providers que emiten a la wallet.
- **ARF v3.0.0 ISSU_01a**: *"PID Providers are allowed to support other protocols for issuing PIDs
  to (national) Wallet Units..."* → HAIP es el **suelo** interoperable; se puede soportar más, no menos.

## Qué exige HAIP en emisión (clause 4) — lo esencial
- **Grant (según HAIP solo)**: *"both the Wallet and the Credential Issuer MUST support the
  authorization code flow"* (clause 4) y *"The Grant Type authorization_code MUST be supported"*
  (clause 4.2). HAIP no obliga pre-authorized_code.
  - ⚠️ **PERO en EUDI esto lo SOBRESCRIBE [[etsi-119-472-3-emision]]**: su GEN-REQ-4.1-04 permite al
    PID/EAA Provider implementar **al menos uno** de los dos grants (authz_code **o** pre-auth_code),
    y es la norma EUDI (vía 2026/1731) la que prevalece. → ver esa ficha para el requisito vinculante.
- **Seguridad FAPI 2.0**: cumplir [FAPI2_Security_Profile] aplicable → **PKCE con S256** (RFC 7636),
  **PAR** (RFC 9126) *cuando se usa el Authorization Endpoint*, e **`iss` en la respuesta** (RFC 9207).
- **Token sender-constrained**: **DPoP MUST** (RFC 9449), con manejo de DPoP-Nonce.
- **Autenticación de cliente del wallet**: **Wallet Attestation** (OID4VCI Appendix E) en PAR y Token
  Endpoint; `client_id` = `sub` de la Wallet Attestation; no reutilizar entre Issuers.
- **Key Attestation** (OID4VCI Appendix D): wallets MUST soportarla; proof types `jwt` (con
  key_attestation) y `attestation`; x5c sin incluir el trust anchor, leaf no auto-firmado.
- **Credential Offer**: obligatorio soportarlo en same-device y cross-device si hay flujo
  iniciado por el Issuer. Esquema de invocación `haip-vci://` MAY.
- **Issuer Metadata** (RFC 8414 + §12.2.2 OID4VCI); si hay key binding, `nonce_endpoint` obligatorio;
  si se exige autenticación del Issuer > TLS, Signed Issuer Metadata con x5c.

## Qué exige HAIP en presentación (clause 5) — resumen
OID4VP; `vp_token`; **Client Identifier Prefix `x509_hash`** para requests firmados; **DCQL** (único
lenguaje de consulta); **cifrado de respuesta** `ECDH-ES` sobre P-256 con `A128GCM`/`A256GCM`;
`direct_post.jwt` (redirects) y `dc_api.jwt` (W3C Digital Credentials API); `trusted_authorities`
(aki) obligatorio. Formatos: `mso_mdoc` y/o `dc+sd-jwt` (clause 6).

## Cripto mínima (clauses 7–8)
**ES256** (ECDSA P-256 + SHA-256; COSE -7/-9) obligatorio para todas las firmas/validaciones; hash
**SHA-256**. Ecosistemas pueden añadir más suites.

## Versiones que HAIP fija (ojo a discrepancias)
- OID4VCI **1.0** (16-sep-2025), OID4VP **1.0** (9-jul-2025).
- **SD-JWT VC draft-13** y **Token Status List draft-14** (clause 9.4 "Pre-Final"): HAIP dice usar
  **esas** versiones referenciadas aunque salgan las finales.
  ⚠️ **Discrepancia con el CIR 2026/1731**, que fija **Token Status List draft-20**. A vigilar: HAIP
  (draft-14) vs el acto (draft-20). Igual con SD-JWT VC. → ver `../04-protocolos/token-status-list.md`.
- Trusted Lists referenciadas como **ETSI TS 119 612 v2.4.1** (coherente con [[etsi-119-612-trusted-lists]]).

## Qué dice la norma vs qué hacemos nosotros
- **Norma EUDI (la que manda)**: el requisito de grant para el PID/EAA Provider NO es el de HAIP,
  sino el de **[[etsi-119-472-3-emision]]** (incorporada por **2026/1731** al CIR 2024/2982):
  GEN-REQ-4.1-04 → el provider soporta **al menos uno** de authz_code / pre-auth_code; la Wallet
  debe soportar **ambos** (GEN-REQ-4.1-03). 2026/1731 **anula** (Void) GEN-REQ-4.1-05 y su NOTE,
  es decir la restricción de presencia física y la de "LoA HIGH descartada para pre-auth".
- **Nosotros**: `MDOC_PID` por `pre-authorized_code` → **conforme** (basta un grant). **No es gap.**
  `authorization_code` + PAR se usa para presentation-during-issuance (POR/mDL).
- Lección de método: HAIP clause 4 dice "issuer MUST authorization_code", pero **TS 119 472-3 lo
  sobrescribe para EUDI**; no concluir solo desde HAIP sin la norma EUDI que lo perfila.

## Preguntas abiertas / a confirmar
- (Resuelto) El grant del PID/EAA Provider lo fija TS 119 472-3 (al menos uno), no HAIP.
- Resolver la discrepancia de versión de Token Status List (HAIP draft-14 vs CIR draft-20) para
  saber cuál implementar.
- Perfiles de certificado X.509 (quedan "out of scope" en HAIP; los fija el ecosistema/ETSI).

## Referencias
- Fuente oficial: OpenID4VC High Assurance Interoperability Profile 1.0 (OIDF, Final 2025-12-24),
  https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html — clause 4
  (emisión), clause 5 (presentación), clause 7–8 (cripto), clause 9.4 (pre-final versions).
- **ETSI TS 119 472-3 V1.1.1 (2026-03) GEN-REQ-4.1-04** (hace vinculante HAIP cl.4 para PID/EAA).
- ARF v3.0.0 ISSU_01a (`../02-arf/eudi-dev-3.0.0/arf-annex2-hlrs.md`).
- Relacionado: [[openid4vci]], [[openid4vp]], [[dcql]], [[sd-jwt-vc]], [[token-status-list]],
  [[iso-18013-5-mdoc-mdl]].

---
tema: OpenID4VCI — OpenID for Verifiable Credential Issuance
estado: borrador          # borrador | revisado | curado
fuente: "norma: OpenID for Verifiable Credential Issuance 1.0 (OIDF DCP WG)"
version_norma: OpenID4VCI 1.0 Final (16 sep 2025)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [openid4vci, emision, oauth2, credential-offer, pre-authorized-code, par]
capa: curado             # interno | curado
id: openid4vci
node_type: Estandar
in_force: true
provenance: { instrumento: "OpenID4VCI", version: "1.0 Final (2025-09-16)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: perfilado-por, destino: haip }
  - { tipo: perfilado-por, destino: etsi-119-472-3-emision }
  - { tipo: usa, destino: siopv2-y-client-auth }
  - { tipo: usa, destino: token-status-list }
  - { tipo: referencia, destino: openid4vp }
---

# OpenID4VCI — OpenID for Verifiable Credential Issuance

## En una frase
Protocolo (extensión de OAuth 2.0) con el que un emisor entrega credenciales verificables a una wallet; es el canal de **emisión** de la EUDI Wallet.

## Contexto / dónde encaja
- Es el protocolo de **emisión** en la EUDI Wallet: el emisor (PID Provider, QEAA/EAA Provider) emite el credential hacia la wallet. La presentación posterior va por [[openid4vp]].
- Se apoya en OAuth 2.0 y en extensiones IETF: PAR ([[siopv2-y-client-auth]], RFC 9126), Resource Indicators (RFC 8707), y autenticación de cliente por atestación.
- El ARF perfila OpenID4VCI 1.0 Final como protocolo de emisión; el perfil de interoperabilidad de alto aseguramiento es **HAIP 1.0** (OIDF, Final dic 2025), que fija opciones concretas sobre OpenID4VCI + OpenID4VP.
- El estado/revocación del credential emitido se gestiona aparte con [[token-status-list]].

## Cómo funciona (lo real, no la teoría)
Dos grandes flujos, ambos arrancan opcionalmente con un **Credential Offer**:

- **Credential Offer** (§4.1): el emisor invita a la wallet (QR / deep link) indicando `credential_issuer`, los `credential_configuration_ids` y qué grant usar.
- **Grant pre-authorized_code** (flujo §3.5, params §4.1.1, token §6.1): el usuario ya se autenticó/autorizó fuera de banda; el offer trae un `pre-authorized_code` que la wallet canjea directamente en el token endpoint (opcionalmente con `tx_code`/PIN). Es el flujo típico cuando el emisor ya conoce al sujeto.
- **Grant authorization_code** (flujo §3.4): flujo OAuth clásico (authorization endpoint → token endpoint), habitual con **PAR** (§5.1.4, RFC 9126) para enviar la petición de autorización por canal servidor-a-servidor.
- **Credential Endpoint** (§8): con el access token, la wallet pide el credential; aporta prueba de posesión de clave (proof `jwt`/attestation) para el binding. Soporta emisión diferida y por lotes.
- Metadata del emisor publicada en `.well-known` (issuer + credential configurations soportadas).

> Pendiente de rellenar con la config real del proyecto: endpoints, `credential_configuration_ids` usados, grant por defecto y uso de `tx_code`.

## Qué dice la norma vs qué hacemos nosotros
- **Grant en EUDI (verificado en texto ETSI)**: la regla vinculante NO es la de HAIP, sino la de
  **[[etsi-119-472-3-emision]]** (incorporada por el CIR **2026/1731** a 2024/2982): el PID/EAA
  Provider soporta **al menos uno** de authz_code / pre-auth_code (GEN-REQ-4.1-04, ISS-CRED-OFFER-4.3-01);
  la **Wallet** soporta **ambos** (GEN-REQ-4.1-03). 2026/1731 anula la restricción de presencia física
  y de LoA HIGH sobre pre-auth (GEN-REQ-4.1-05 Void).
- **Nuestro PID por `pre-authorized_code`** (`../../30-interno/emision-openid4vci-fnmt.md`) es
  **conforme** (basta un grant). No es gap. HAIP por sí solo diría "issuer MUST authz_code", pero
  TS 119 472-3 lo sobrescribe para EUDI — ver [[haip]].
- Punto de atención conocido: deriva de esquema del issuer al subir versión — ver nota interna
  "Issuer schema drift (ddl-validate)".

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El Credential Offer puede entregarse "by value" o "by reference" (`credential_offer_uri`); no todas las wallets resuelven bien el `_uri`.
- `pre-authorized_code` + `tx_code` (PIN) cambia la UX y el canje del token; conviene fijar si el PIN es numérico/longitud en el offer.
- La prueba de clave en el credential endpoint y la firma del credential (p.ej. mdoc por credencial, cert/x5c por `automatic_issuance_key`) son dos cosas distintas — ver nota interna "Firma mdoc por credencial en CEBSI".

## Preguntas abiertas / sin confirmar
- Confirmar que el proyecto está ya en **1.0 Final** y no en un Implementer's Draft previo (los números de sección citados son de 1.0 Final).
- ¿Se adopta HAIP 1.0 como perfil, o un perfil propio del ARF? (sin confirmar).

## Referencias
- Fuente oficial: https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html — **Status: Final**, 16 sep 2025.
- Perfil: HAIP 1.0 — https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0-final.html (Final, dic 2025).
- RFC 9126 (PAR), RFC 8707 (Resource Indicators) — ver [[siopv2-y-client-auth]].
- Material interno relacionado: nota memoria "EUDIPLO v7.6.0 gotchas", "Issuer schema drift (ddl-validate)".
- Personas que saben de esto: "(por asignar)".

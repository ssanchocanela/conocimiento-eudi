---
tema: TS3 - Wallet Unit Attestations (WUA) en emisión de PID y atestaciones
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS3)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts3, wua, wia, key-attestation, openid4vci, revocacion, status-list]
capa: curado
id: ts-03-wallet-unit-attestation
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS3)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: token-status-list }
  - { tipo: referencia, destino: ts-01-trust-mark }
requisitos:
  - { id: tr-ka-4, en_vigor: true, enunciado: "el emisor acepta prueba de posesion jwt Y attestation para la Key Attestation (2026/1731 anexo III, TR_KA-4)" }
---

# TS3 - Specification of Wallet Unit Attestations (WUA) used in issuance of PID and Attestations

## En una frase
Define las Wallet Unit Attestations (WUA) —Wallet Instance Attestation (WIA) y Key Attestation (KA)— que garantizan de forma interoperable la integridad de la app wallet y la seguridad de sus claves durante la emisión de PID y atestaciones.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0. Es central en el flujo de emisión [[openid4vci]]: la WIA viaja al Authorization Server y la KA al Credential Request. Revocación vía [[token-status-list]]. Aporta `wallet_solution_certification_information` que consume [[ts-01-trust-mark]].

## Cómo funciona (lo real, no la teoría)
Versión 1.5.2 (2026-05-26). Dos tipos de WUA:
- **WIA (Wallet Instance Attestation):** atesta la integridad de la instancia de wallet (la app).
- **KA (Key Attestation):** atesta la seguridad de claves en un WSCD/keystore.

En alcance: transferencia, formato, contenido, ciclo de vida y revocación de WIA y KA, usadas solo para emisión de PID y atestaciones. Fuera: cómo los Wallet Providers emiten WIA/KA a las Wallet Units.

**Formato y transporte:** WIA y KA son JWT firmados por el Wallet Provider; certificado de firma en header `x5c` encadenado a ancla de Trusted List; `iss` no se usa. La WIA se envía al AS (PAR y Token Request) con PoP. La KA va en el Credential Request como proof `jwt` o `attestation`. En proof `jwt`, la Wallet Unit firma con la clave en índice 0 de `attested_keys`. KA requerida solo para atestaciones device-bound; emisión no device-bound usa solo WIA.

**Ciclo de vida:** TTL de la WIA < 24 h; validez de KA la elige el Wallet Provider. `client_status.exp` y `key_storage_status.exp` fijan el mantenimiento del estado de revocación (separados del `exp` del token). El Wallet Provider mantiene WIA/KA usable ≥ 31 días al presentarse. Cada WIA/KA se usa como máximo una vez (anti-linkability); re-emisión exige nueva KA.

**Revocación:** WIA y KA usan Status Lists (comprimidas, chunkable; cobertura ≥ 10.000 atestaciones donde aplique). WIA: `client_status.status`. KA opción 1 (índice compartido por tipo de WSCD/keystore, revocación solo por vulnerabilidad de tipo) u opción 2 (índice por KA, revocación por petición de usuario revocando todas las KA de ese WSCD). PID Providers comprueban revocación de WIA y KA al menos cada 24 h; Attestation Providers comprueban revocación de KA antes de emitir device-bound.

**Contenido:** WIA incluye `wallet_name`, `wallet_version`, `wallet_solution_certification_information` (contenido aún sin definir), `client_status`, opcional `wallet_link`. KA incluye `attested_keys` (soporta batch), `key_storage`, `user_authentication`, `certification`, `key_storage_status`. Para WSCD, `key_storage` y `user_authentication` deben ser `iso_18045_high`. La emisión de PID vincula el PID a una clave de una KA respaldada por WSCD.

## Qué dice la norma vs qué hacemos nosotros
Relevante para EUDIPLO/CEBSI: encaje con la firma por credencial y key_reference. Pendiente de mapear a nuestra configuración de keystore/x5c. Ver memoria [[cebsi-mdoc-signing-per-credential]].

## Gotchas / cadáveres
- **Algoritmos:** solo ES256, ES384, ES512 (ECDSA P-256/P-384/P-521) para WIA, KA, PoP y Token Status Lists. Ninguna otra combinación curva-algoritmo permitida.
- La validez técnica del PID debe terminar antes que los vencimientos de mantenimiento de WIA y KA mostrados durante la emisión.
- Issuers pueden pedir periodos preferidos vía metadata (`preferred_client_status_period`, `preferred_key_storage_status_period`).

## Preguntas abiertas / sin confirmar
- Contenido final de `wallet_solution_certification_information` (sin definir).

## Estándares referenciados
- [[openid4vci]] OID4VCI v1.0 (Apéndices D, D.1, E, F.3, F.4; Secciones 12.2.2, 12.2.4 Credential Issuer Metadata).
- IETF: RFC 7519 (JWT); RFC 2119 y RFC 8174 (keywords); IETF Token Status List → [[token-status-list]].
- ETSI: TS 119 602 v1.1.1 (LoTE; Sección 3.2 y Anexo E); TS 119 472-3 (`credential_reuse_policy`, batch size).
- ISO: ISO/IEC 18045 (niveles de resistencia: `iso_18045_high`, `iso_18045_moderate`).
- Esquemas de certificación (ejemplos): Common Criteria, GlobalPlatform.
- OAuth client attestation (`OAuth-Client-Attestation` y PoP headers, sin nº RFC). Algoritmos de firma ES256/384/512. ARF como fuente de requisitos (sin versión). No cita artículos eIDAS.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts3-wallet-unit-attestation/
- Repositorio fuente: `docs/technical-specifications/ts3-wallet-unit-attestation.md`
- Material interno relacionado: [[openid4vci]], [[token-status-list]], [[ts-01-trust-mark]]

---
tema: ARF TS10 — Portabilidad y descarga de datos (Export)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 10"
version_norma: ARF 3.0.0 (TS10)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts10, portabilidad, export, transaction-log, backup, migration]
capa: curado             # interno | curado
id: ts-10-portabilidad-exportacion
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS10)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-08-reporte-wrp-a-dpa }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
---

# ARF TS10 — Portabilidad y descarga de datos (Export)

## Título oficial
*Data Portability and Download (Export)* (TS10).

## Objetivo / alcance
Especifica el **formato y conjunto de datos común del Transaction Log y del Migration Object**, y los protocolos para **exportar** dichos objetos de una Wallet Unit e **importarlos** a otra en escenarios de backup, recovery y migración. Exigido por el [Reglamento (UE) 2024/1183] y por la [CIR (UE) 2024/2979](https://eur-lex.europa.eu/eli/reg_impl/2024/2979/oj/eng).

## Cómo funciona (lo real)
- **Data Model** con un log de transacciones normalizado: clases por tipo de evento — `Transaction`, `Presentation`, `W2WPresentationRequest`/`W2WPresentation`, `CredentialIssuance`/`CredentialDeletion`, `PseudonymGeneration/Deletion/Authentication`, `CertificateIssuance/Deletion`, `SigningSealing`, `DataDeletionRequest`, `DPAReport`, `OtherTransaction`.
- Contenedores: `TransactionLog`, `ListOfCredentials`, `MigrationData` (Migration Object).
- El log normalizado es la base que usan TS7 (borrado) y [[ts-08-reporte-wrp-a-dpa]] (TS8, reporte a DPA) para substanciar solicitudes legibles por máquina.

## Requisitos técnicos clave
- Formato de serialización basado en SD-JWT VC / JSON para los objetos exportables, con firmas e integridad referencial.
- Transaction log machine-readable y portable entre wallets (dashboard de transparencia, DASH_*).
- Migration Object para transferir credenciales/estado entre Wallet Units.

## Estándares y versiones referenciadas
- [ISO/IEC 18013-5] (mdoc) — ver [[iso-18013-5-mdoc-mdl]].
- SD-JWT VC — ver [[sd-jwt-vc]].
- [W3C VCDM 1.x] — modelo de credenciales verificables.
- OpenID4VCI / OpenID for Verifiable Credential Issuance — ver [[openid4vci]]; OpenID4VP — ver [[openid4vp]].
- [RFC 5280] (X.509), [RFC 7516] (JWE), [RFC 7518] (JWA), [RFC 8018] (PBKDF2), [RFC 8259] (JSON), [RFC 2119]/[RFC 8174].
- [ISO 8601] (fechas/horas).
- Reglamentos: [(UE) 2024/1183], [CIR (UE) 2024/2979].

## Gotchas / cadáveres
- El formato del transaction log de TS10 es el "contrato" que varias TS (TS7, TS8) asumen; cambios aquí impactan esas interfaces.

## Preguntas abiertas
- Grado de normalización final del log frente a extensiones por Wallet Provider.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts10-data-portability-and-download-%28export%29/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts10-data-portability-and-download-(export).md`
- Fichas relacionadas: [[ts-08-reporte-wrp-a-dpa]], [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]], [[openid4vci]]

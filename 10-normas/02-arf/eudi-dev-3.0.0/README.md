---
tema: Índice del barrido ARF v3.0.0 (eudi.dev/3.0.0)
estado: borrador
fuente: norma
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: (por asignar)
tags: [arf, eudi-dev, technical-specifications, indice]
capa: curado
id: README
node_type: Lista
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
---

# ARF v3.0.0 — barrido de eudi.dev/3.0.0

Fichas extraídas del **Architecture and Reference Framework v3.0.0** (publicado 21-jul-2026,
documento vivo en eudi.dev/3.0.0). El ARF es **informativo/no vinculante** por sí mismo, pero es
la fuente técnica más operativa: donde los Implementing Acts no citan un estándar por número, el
ARF y sus High-Level Requirements (HLRs) sí lo hacen.

> Nota de fuente: las páginas de eudi.dev de rulebooks y Technical Specifications son **stubs de
> navegación**; el contenido real vive en repos GitHub oficiales
> (`eudi-doc-attestation-rulebooks-catalog`, `eudi-doc-standards-and-technical-specifications`,
> `eudi-doc-architecture-and-reference-framework`), de donde se extrajo. Cada ficha cita su URL.

## Documento principal (Main Document, 11 secciones)
- [`arf-main-document.md`](arf-main-document.md) — índice y resumen de las 11 secciones.
- [`arf-roles-ecosistema.md`](arf-roles-ecosistema.md) — Sección 3: ~20 roles y artefactos.
- [`arf-modelo-confianza.md`](arf-modelo-confianza.md) — Sección 6: trust anchors, trusted lists/
  LoTEs, access/registration certificates, WIA/KA, revocación, postura de seguridad.
- [`arf-flujos-emision-presentacion.md`](arf-flujos-emision-presentacion.md) — Secc. 4.4/5.7-5.8/
  6.6: emisión OID4VCI (HAIP) y presentación OID4VP / ISO 18013-5/-7, paso a paso.

## Anexos
- [`arf-annex1-glosario.md`](arf-annex1-glosario.md) — ~27 términos del ecosistema.
- [`arf-annex2-hlrs.md`](arf-annex2-hlrs.md) — High-Level Requirements por tema (56 topics).
  Fuente canónica = CSV desde ARF 2.7.0; IDs PART-CATEGORY-TOPIC-ID.
- [`arf-rulebook-pid.md`](arf-rulebook-pid.md) — Annex 3.01 PID Rulebook (ISO 18013-5 **y** SD-JWT VC).
- [`arf-rulebook-mdl.md`](arf-rulebook-mdl.md) — Annex 3.02 mDL Rulebook (solo mdoc; prohíbe SD-JWT VC).
- [`arf-annex5-design-guides.md`](arf-annex5-design-guides.md) — Annex 5.01/5.02 guías de diseño/UX
  (recomendaciones NO obligatorias) y escenarios de data sharing.

## Technical Specifications (TS1–TS14)
| TS | Tema | Ficha |
|---|---|---|
| TS1 | EUDI Wallet Trust Mark | [`ts-01-trust-mark.md`](ts-01-trust-mark.md) |
| TS2 | Notificación/publicación de info de proveedores | [`ts-02-notificacion-publicacion-proveedores.md`](ts-02-notificacion-publicacion-proveedores.md) |
| TS3 | **Wallet Unit Attestation (WUA)** — clave en emisión | [`ts-03-wallet-unit-attestation.md`](ts-03-wallet-unit-attestation.md) |
| TS4 | Zero-Knowledge Proof (base, exploratorio) | [`ts-04-zkp.md`](ts-04-zkp.md) |
| TS5 | Formatos + API de registro de RP | [`ts-05-formatos-api-registro-rp.md`](ts-05-formatos-api-registro-rp.md) |
| TS6 | Conjunto común de info de RP a registrar | [`ts-06-conjunto-comun-info-rp.md`](ts-06-conjunto-comun-info-rp.md) |
| TS7 | Interfaz de borrado de datos (GDPR Art.17) | [`ts-07-interfaz-borrado-datos.md`](ts-07-interfaz-borrado-datos.md) |
| TS8 | Reporte de RP a DPAs | [`ts-08-reporte-wrp-a-dpa.md`](ts-08-reporte-wrp-a-dpa.md) |
| TS9 | Wallet-to-Wallet (ISO 18013-5 proximidad) | [`ts-09-wallet-a-wallet.md`](ts-09-wallet-a-wallet.md) |
| TS10 | Portabilidad y exportación de datos | [`ts-10-portabilidad-exportacion.md`](ts-10-portabilidad-exportacion.md) |
| TS11 | Catálogos de atributos y de atestaciones | [`ts-11-catalogos-atributos-atestaciones.md`](ts-11-catalogos-atributos-atestaciones.md) |
| TS12 | SCA de pagos (PSD2) | [`ts-12-sca-pagos.md`](ts-12-sca-pagos.md) |
| TS13 | ZKP con circuitos aritméticos (zkSNARK, exploratorio) | [`ts-13-zkp-circuitos-aritmeticos.md`](ts-13-zkp-circuitos-aritmeticos.md) |
| TS14 | ZKP con firmas multi-mensaje (BBS/MMS, exploratorio) | [`ts-14-zkp-firmas-multimensaje.md`](ts-14-zkp-firmas-multimensaje.md) |

## Avisos clave (norma vs Implementing Acts)
- **WIA + KA = lo que antes era "Wallet Trust Evidence (WTE)"** (cambio de nomenclatura v3.0.0).
- Verificación del registration certificate por la Wallet Unit: exigible **24 meses tras** la
  entrada en vigor del CIR 2024/2982 modificado → no bloquear por su ausencia hoy.
- Device binding: **obligatorio** para PID e ISO 18013-5; **solo recomendado** para SD-JWT VC.
- Revocación por la RP: recomendada, no obligatoria para atestaciones no-PID.
- TS4/TS13/TS14 (ZKP) son **exploratorios**, no specs finales integrables (aún sin esquema maduro).
- Varias referencias ETSI de TS11/TS14 están en **borrador** (TS 119 478 V0.0.7, TS 119 602 V0.0.1,
  futura TS 119 476-2).

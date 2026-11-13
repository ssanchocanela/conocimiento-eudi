---
tema: ARF TS8 — Interfaz común para reportar Relying Parties a las Autoridades de Protección de Datos
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 8"
version_norma: ARF 3.0.0 (TS8)   # doc TS8 v1.0, 2026-08-12
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts8, dpa, reporting, wrp, gdpr, etsi]
capa: curado             # interno | curado
id: ts-08-reporte-wrp-a-dpa
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS8)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-07-interfaz-borrado-datos }
  - { tipo: referencia, destino: ts-10-portabilidad-exportacion }
  - { tipo: referencia, destino: arf-referencias-normativas }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF TS8 — Reporte de Relying Parties a la DPA

## Título oficial
*Specification of Common Interface for reporting of Relying Parties to Data Protection Authorities* (TS8, v1.0, 2026-08-12).

## Objetivo / alcance
Especifica los protocolos e interfaces comunes exigidos por el art. 5a(5)(a)(x) del Reglamento [(UE) 910/2014](http://data.europa.eu/eli/reg/2014/910/2024-10-18) para que una Wallet Unit permita al usuario **reportar a una Wallet-Relying Party (WRP) ante la Autoridad Nacional de Protección de Datos (DPA)** competente cuando recibe una solicitud de datos presuntamente ilícita o sospechosa.

Principio de diseño: **reutilizar las interfaces y procesos existentes de las DPA** (web, email, teléfono) en lugar de crear interfaces técnicas nuevas. La Wallet invoca una app externa de la plataforma (navegador, cliente de correo o app de teléfono) con los datos de contacto de la DPA.

## Cómo funciona (lo real)
- Los datos de contacto de la DPA se extraen del campo `supervisory_authority` del **wallet-relying party registration certificate (WRPRC)**, según [ETSI TS 119 475 V1.2.1 (2026-03)](https://www.etsi.org/deliver/etsi_ts/119400_119499/119475/01.02.01_60/ts_119475v010201p.pdf) (Tabla 7). Debe contener al menos uno de `infoURI`, `email` o `phone` (RPT_DPA_06).
- Interfaces: **I1** UI de la wallet; **I2/I3** navegador→web DPA (`infoURI`); **I4/I5** cliente de correo→`mailto:` (`email`); **I6/I7** app de teléfono (`phone`).
- El proceso es análogo al de solicitud de borrado de datos de [[ts-07-interfaz-borrado-datos]] / TS7, cambiando el origen del contacto (aquí la DPA).
- Plantillas RECOMENDADAS para `subject` y `body` del correo, parametrizadas con `commonName` del WRPAC (según [EN 319 412-3], cláusula 4.2.1).

## Requisitos técnicos clave (RPT_DPA_*)
- RPT_DPA_01/02: función accesible desde el log/registro de transacciones de la wallet.
- RPT_DPA_04/05: el usuario puede adjuntar información legible por máquina (extracto del log de transacciones de [[ts-10-portabilidad-exportacion]]/TS10); se registra el inicio del reporte.
- RPT_DPA_07a/b/c: según el canal disponible, invocar cliente de correo (`mailto:`), navegador o app de teléfono.
- RPT_DPA_08/09: el `subject`/`body` deben identificar a la WRP (y al intermediario si lo hay).

## Estándares y versiones referenciadas
- [ETSI TS 119 475 V1.2.1 (2026-03)] — WRP registration certificates (campo `supervisory_authority`, Tabla 7 y Tabla 1).
- [ETSI TS 119 411-8 V1.1.1 (2025-10)] — políticas de WRP access certificates.
- [ETSI EN 319 412-3 V1.4.1] — `commonName`.
- [RFC 2119](https://datatracker.ietf.org/doc/html/rfc2119) — niveles de requisito.
- Reglamentos UE: [(UE) 910/2014] (art. 5a), [(UE) 2024/2982] (art. 7), [(UE) 2025/848] (arts. 3, 7, 8, Anexos IV/V), [(UE) 2026/1730] (enmiendas).
- Normas relacionadas en el corpus: [[arf-referencias-normativas]].

## Gotchas / cadáveres
- Depende de que el WRPRC esté presente; la amenaza práctica es que `supervisory_authority` venga incompleto. El formato legible por máquina del adjunto deriva del log de transacciones normalizado (aún en discusión, H-Discussion-Paper).

## Preguntas abiertas
- Formato exacto del adjunto machine-readable (ligado a la normalización del transaction log, ver TS10).

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts8-common-interface-for-reporting-of-wrp-to-dpa/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts8-common-interface-for-reporting-of-wrp-to-dpa.md`
- Fichas relacionadas: [[ts-07-borrado-datos]], [[ts-10-portabilidad-exportacion]], [[arf-vision-general]]

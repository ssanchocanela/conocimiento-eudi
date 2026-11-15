---
tema: ETSI TS 119 412-6 — Perfil de certificado para proveedores PID, Wallet, EAA, QEAA y PSBEAA
estado: revisado
fuente: norma
version_norma: ETSI TS 119 412-6 V1.2.1 (2026-04)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [pki, certificados, etsi, 119412-6, pid, wallet, eaa, qeaa, psbeaa, qcstatement, eudi]
capa: curado
id: etsi-119-412-6-perfil-cert-eudi
node_type: Perfil
in_force: true
provenance: { instrumento: "ETSI TS 119 412-6 V1.2.1 (2026-04)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-412-2 }
  - { tipo: referencia, destino: etsi-319-412-3 }
  - { tipo: referencia, destino: etsi-319-412-5-qcstatements }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-602-trusted-list-datamodel }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: mandatado-por, destino: permiso-conduccion-movil-mdl }
---

# ETSI TS 119 412-6 V1.2.1 — Perfil de certificado para proveedores EUDI

## En una frase
Es el perfil de certificado X.509 **de entidad final específico de EUDI**: define los
certificados de **firma/sello** de los proveedores de **PID**, **Wallet**, **EAA**, **QEAA** y
**PSBEAA**, como *delta* sobre los perfiles genéricos de persona física/jurídica, y añade los
**QcType** propios de eIDAS2 (`id-etsi-qct-pid`, `id-etsi-qct-wal`, `QcPSB`).

## Contexto / dónde encaja
Es la **Parte 6** de la serie EN/TS 319 412. Se apoya en [[etsi-319-412-2]] (persona física) y
[[etsi-319-412-3]] (persona jurídica), que a su vez perfilan RFC 5280; para certificados de
emisor de atributos usa RFC 5755. Los QcStatements que inserta se definen en
[[etsi-319-412-5-qcstatements]]. Es la norma que **conecta los perfiles ETSI clásicos con los
roles del ecosistema EUDI** y encaja en el modelo de confianza ([[modelo-confianza-eudi]]) y las
trusted lists ([[etsi-119-602-trusted-list-datamodel]]). Verbatim (cláusula 1): *"This profile
aims at supporting the requirements of the Regulation (EU) No 910/2014 as amended by Regulation
(EU) 2024/1183."*

## Qué define (alcance, estructura por rol)
Cinco perfiles, uno por rol, todos **delta** sobre 412-2 (natural) o 412-3 (legal):
- **PID Provider (cláusula 4)**: subject según 412-2/412-3 según sea natural/legal; `keyUsage`
  con **uno solo** de Type A/B/C/F de la tabla 1 de 412-2 (Type C por ISO/IEC 18013-5 para mDL);
  **SKI** obligatorio; AIA si no es autofirmado; e indicador obligatorio **`id-etsi-qct-pid`**.
- **Wallet Provider (cláusula 5)**: aplica 4.1–4.4 y añade indicador **`id-etsi-qct-wal`**.
- **EAA Provider (cláusula 6)**: 412-2 si natural / 412-3 si legal; reglas de firma de
  OCSP/CRL de la atestación (derivadas de RFC 5755 §4.5).
- **QEAA Provider (cláusula 7)**: como EAA + **el emisor debe ser un QTSP** conforme al
  Reglamento 910/2014, y AIA obligatorio.
- **PSBEAA Provider (cláusula 8)**: como anterior + **QcPSB qcStatement** con la ley bajo la que
  se establece el organismo público y la identificación inequívoca de la *authentic source*.
- **Anexo A** declara los OID nuevos bajo `id-etsi-eidas2-qct-extensions`:
  `id-etsi-qct-pid = {...1}`, `id-etsi-qct-wal = {...2}`, `id-etsi-qcs-QcPSB = {...3}`.

## Requisitos clave (cita verbatim corta)
- Herencia — PID-4.1-01: *"All certificate fields and extensions shall comply with ETSI
  EN 319 412-2 with the amendments specified in the present document."*
- Key usage único — PID-4.4.1-01: *"The key usage extension shall be present and shall contain
  one (and only one) of the key usage settings Type A, Type B, Type C, or Type F defined in
  table 1 of ETSI EN 319 412-2."* (NOTE: *"Type C option is due to the requirements of
  ISO/IEC 18013-5."*)
- Indicador PID — PID-4.5-01: *"The certificate shall contain at least the QcType qcStatement
  [...] with the value id-etsi-qct-pid..."*
- Indicador Wallet — WAL-5.2-01: *"...the values shall be set to id-etsi-qct-wal..."*
- QEAA emitido por QTSP — QEA-7.1-03: *"The issuer of this certificate shall be a QTSP meeting
  the relevant regulatory requirements specified in Regulation (EU) No 910/2014."*
- PSBEAA / fuente autoritativa — PSB-8.3-01/-04: *"The certificate shall contain the QcPSB
  qcStatement..."* y *"The QcPSB qcStatement shall contain an unambiguous identification for the
  authentic source."*

## Qué dice la norma vs qué hacemos nosotros
- Los certificados de emisor/wallet de nuestro stack deben llevar el **QcType específico** de
  su rol (`id-etsi-qct-pid` / `id-etsi-qct-wal`) además de los QcStatements eIDAS clásicos.
  Verificar que las cadenas emitidas (CEBSI, mocks de trust-chain) incluyen estos OID — es
  requisito para que un verificador identifique el rol.
- `keyUsage` Type C sólo tiene sentido en el camino mdoc/mDL (18013-5). Para PID sd-jwt bastan
  A/B/F.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Un solo** bit-set de keyUsage: incluir varios tipos a la vez incumple PID-4.4.1-01.
- Los OID nuevos cuelgan de `id-etsi-eidas2-qct-extensions`, **no** del árbol `id-etsi-qcs`
  clásico de 412-5: no confundir `id-etsi-qct-pid` con los QcType de firma/sello/web.
- Para EAA/QEAA, el **certificado de sign/seal debe firmar su propio OCSP responder / CRL**
  (PSB-6.2 y remisiones): un responder firmado por otra cadena rompe la validación de revocación
  de la atestación.
- Es TS V1.2.1 de 2026-04: perfil **muy nuevo**, puede divergir de lo que implementan hoy los
  emisores de pruebas.

## Preguntas abiertas / sin confirmar
- ¿Las cadenas emitidas en CEBSI y los mocks de trust-chain ya incluyen `id-etsi-qct-pid` /
  `id-etsi-qct-wal`? (ver [[cebsi-mdoc-signing-per-credential]])
- ¿Qué QcType usan hoy los emisores PID sd-jwt del proyecto?

## Referencias
- Fuente oficial: ETSI TS 119 412-6 V1.2.1 (2026-04) — *Certificate Profiles; Part 6:
  Certificate profile requirements for PID, Wallet, EAA, QEAA, and PSBEAA providers*.
- Normas relacionadas: [[etsi-319-412-2]], [[etsi-319-412-3]], [[etsi-319-412-5-qcstatements]],
  [[etsi-119-602-trusted-list-datamodel]], [[perfiles-certificado-etsi]].
- Personas que saben de esto: (por asignar)

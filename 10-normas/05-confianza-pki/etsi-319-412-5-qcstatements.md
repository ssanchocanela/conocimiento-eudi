---
tema: ETSI EN 319 412-5 — QCStatements (declaraciones de certificado cualificado)
estado: revisado
fuente: norma
version_norma: ETSI EN 319 412-5 V2.6.1 (2026-05)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [pki, certificados, etsi, 319412-5, qcstatements, qctype, qcsscd, eidas2, art24, eudi]
capa: curado
id: etsi-319-412-5-qcstatements
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 412-5 V2.6.1 (2026-05)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-412-6-perfil-cert-eudi }
  - { tipo: referencia, destino: etsi-319-412-2 }
  - { tipo: referencia, destino: etsi-319-412-3 }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
---

# ETSI EN 319 412-5 V2.6.1 — QCStatements

## En una frase
Define la extensión **`qcStatements`** del certificado X.509: las declaraciones que convierten
un certificado en **cualificado eIDAS** y precisan su tipo (firma / sello / web), si la clave
reside en **QSCD**, bajo qué legislación se emite y — novedad eIDAS2 — **qué método de
identificación del Art. 24** se usó.

## Contexto / dónde encaja
Es la **Parte 5** de la serie 319 412. No es un perfil de subject sino el catálogo de
QcStatements que se **insertan en cualquier perfil** (412-2, 412-3, 412-4 o ajeno). Es la base
de los indicadores de rol EUDI de [[etsi-119-412-6-perfil-cert-eudi]] (que define sus propios
QcType `id-etsi-qct-pid`/`id-etsi-qct-wal` reutilizando esta extensión) y la que un verificador
lee para decidir si un certificado es cualificado y para qué. Verbatim (cláusula 1): *"The
present document defines specific QCStatement for the qcStatements extension as defined in IETF
RFC 3739, clause 3.2.6, including requirements for their use in EU qualified certificates."*

## Qué define (QcStatements principales)
- **General (4.1)**: `qcStatements` **no crítica**; **no** más de una instancia del mismo
  QcStatement; sintaxis ASN.1 y el Anexo B prevalece sobre el cuerpo.
- **QcCompliance (4.2.1, `esi4-qcStatement-1`, `id-etsi-qcs 1`)**: declara que el certificado es
  **EU qualified** (Anexo I/III/IV del 910/2014) o cualificado en otro marco legal identificado.
  Su significado se afina con QcType (4.2.3) y QcCClegislation (4.2.4).
- **QcSSCD (4.2.2, `esi4-qcStatement-4`, `id-etsi-qcs 4`)**: la clave privada reside en un
  **QSCD**.
- **QcType (4.2.3, `esi4-qcStatement-6`, `id-etsi-qcs 6`)**: el certificado es **uno y sólo uno**
  de: `id-etsi-qct-esign` (firma), `id-etsi-qct-eseal` (sello), `id-etsi-qct-web` (autenticación
  de sitio web).
- **QcCClegislation (4.2.4, `esi4-qcStatement-7`, `id-etsi-qcs 7`)**: país/países (ISO 3166-1
  alpha-2) bajo cuya legislación se emite como cualificado; **ausente** si es Directiva/910.
- **QcQSCDlegislation (4.2.5, `esi4-qcStatement-9`)**: país no-UE/no-EEA donde se reconoce el
  QSCD.
- **Genéricos (4.3)**: `QcLimitValue` (límite de transacción), `QcRetentionPeriod` (retención),
  `QcPDS` (ubicación de PKI Disclosure Statements).
- **QcIdentMethod — eIDAS2 Art. 24 (4.3.5, `esi4-qcStatement-8`, `id-etsi-qcs 8`)**: **nuevo**;
  declara el método de verificación de identidad del Art. 24.1a:
  `id-etsi-qct-eIDAS2-acd` (puntos a/c/d) e `id-etsi-qct-eIDAS2-b` (punto b).

## Requisitos clave (cita verbatim corta)
- No crítica / instancia única — QCS-4.1-02 y -02A: *"The qcStatements extension shall not be
  marked as critical."* / *"...shall not include more than one instance of a particular
  qcStatement defined in the present document."*
- Tipo único — QcType (4.2.3): *"...declares that a certificate is issued as one and only one of
  the purposes of electronic signature, electronic seal or web site authentication."*
- Precedencia ASN.1 — QCS-4.1-04: *"...Annex B takes precedence over the ASN.1 definitions
  provided in the body of the present document, in case of discrepancy."*
- Legislación UE sin país — QCS-4.2.4-01: *"If the certificate is issued according to Directive
  1999/93/EC or Regulation (EU) No 910/2014, this QCStatement shall not be present."*
- Art. 24 identificación — QCS-4.3.5-02 [CONDITIONAL]: *"If this qcStatement is included in the
  certificate, it shall contain the OID value corresponding to the identification used for
  identity verification of the certificate."*

## Qué dice la norma vs qué hacemos nosotros
- Los certificados cualificados de nuestros emisores deben portar **QcCompliance + QcType** (y
  QcSSCD si aplica). El verificador usa QcType para distinguir firma/sello.
- El nuevo **QcIdentMethod** permite marcar un cert de firma/sello cualificado emitido bajo
  Art. 24.1a (a/c/d) como apto para **emitir después** QC o QEAA — relevante para la cadena de
  emisión. NOTE 2 avisa: el método del punto (b) **no** habilita esa emisión subsiguiente.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **QcType es SIZE(1)**: un solo OID. No mezclar esign+eseal en el mismo certificado.
- **QcCClegislation ausente = UE/910**: incluirlo con un código UE es incorrecto; sólo se usa
  para marcos legales identificados distintos del genérico eIDAS.
- Esta extensión **no se procesa en la path validation de RFC 5280**: un verificador que no la
  parsee no debe rechazar el certificado por ello (NOTE en 4.1).
- Los **QcType de rol EUDI** (`id-etsi-qct-pid`, `id-etsi-qct-wal`) **no** están aquí: viven en
  [[etsi-119-412-6-perfil-cert-eudi]] bajo otro árbol OID.

## Preguntas abiertas / sin confirmar
- ¿Usamos ya `QcIdentMethod` para marcar los certs de emisor bajo Art. 24.1a en la cadena de
  emisión?
- Transición: la V2.6.1 lleva fecha DoW 28-feb-2027 en portada; confirmar versión vigente exigida
  por el acto de ejecución EUDI.

## Referencias
- Fuente oficial: ETSI EN 319 412-5 V2.6.1 (2026-05) — *Certificate Profiles; Part 5:
  QCStatements*.
- Normas relacionadas: [[etsi-119-412-6-perfil-cert-eudi]], [[etsi-319-412-2]],
  [[etsi-319-412-3]], [[perfiles-certificado-etsi]].
- Personas que saben de esto: (por asignar)

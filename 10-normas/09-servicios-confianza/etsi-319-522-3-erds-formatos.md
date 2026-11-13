---
tema: "ERDS — ETSI EN 319 522-3 (formatos: XML/AS4, evidencia, identidad SAML, CSI/SMP)"
estado: revisado
fuente: norma
version_norma: ETSI EN 319 522-3 V1.2.1 (2024-01)  # Part 3: Formats
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, erds, formatos, xml, as4, xades, saml, smp, servicios-confianza]
capa: curado
id: etsi-319-522-3-erds-formatos
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 522-3 V1.2.1 (2024-01)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-522-2-erds-semantica }
  - { tipo: referencia, destino: etsi-319-522-1-erds-framework }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: etsi-319-522-erds-serie }
  - { tipo: referencia, destino: etsi-319-522-4-erds-bindings }
  - { tipo: referencia, destino: etsi-319-521-erds-provider }
---

# ERDS — ETSI EN 319 522-3 (formatos)

## En una frase
EN 319 522-3 **serializa** el contenido semántico de 522-2: define el **XML** (namespace `http://uri.etsi.org/19522/v1#`) para metadatos de relay, evidencias e identidad, su firma **XAdES**, y el uso de **SMP/TSL** para la información del Common Service Interface.

> Verbatim (cláusula 1 Scope): "The present document specifies the format for the semantic content (metadata, evidence, identification, and Common Service Infrastructure) that flows across the different interfaces of an Electronic Registered Delivery Service (ERDS) as defined in ETSI EN 319 522-2 [1]."

## Contexto / dónde encaja
**Parte 3** de la serie 319 522. Da forma concreta a lo que [[etsi-319-522-2-erds-semantica]] dejó en semántica, y a los eventos de [[etsi-319-522-1-erds-framework]]. La firma de la evidencia se alinea con [[xades-en-319-132]] (XAdES baseline). El mapeo a correo (RFC 5322) se **delega** en la serie REM (EN 319 532-3), no se redefine aquí.

Adyacente al wallet: formatos XML/SMP propios del plano de servicios de confianza; comparten con el wallet la base SAML de atributos eIDAS y la noción de TSL para confianza.

## Cómo funciona (lo real, no la teoría)
**Dos formatos de metadatos (cl. 4):**
- **RFC 5322** (REM/correo): "shall be as specified in ETSI EN 319 532-3" — se delega.
- **XML para binding AS4 (cl. 4.3):** raíz `RelayMetadata` (type `RelayMetadataType`) con elementos que mapean 1:1 a los MD de 522-2: `MessageIdentifier` (MD11), `ERDMessageType` (MD13, enum dispatch/receipt/serviceInfo/payload), `InReplyTo`, `RelayTime`, `ExpirationTime`, `ScheduledDeliveryTime`, `SenderId`/`RecipientId` (`EntityIdentifierType` con `IdentifierSchemeName`), `UserContentInfo` (con `PartInfo`: Identifier, ContentType, ds:DigestMethod/Value), `RequiredAssuranceLevel`, `ApplicablePolicy`, `RequestedConsignmentMode`, `Extensions`, `ds:Signature`.
> Verbatim (4.3.5 root): atributo `version` con valor **"EN319522v1.1.1"** (`Metadata documents shall have "EN319522v1.1.1" as value for version attribute`).

**Namespaces (Table 1):** `erds`=`http://uri.etsi.org/19522/v1#` · `ds`=xmldsig · `saml`=SAML 2.0 assertion · `xs`=XMLSchema.

**Evidencia (cl. 5.2):** raíz `Evidence` (`EvidenceType`): `EvidenceIdentifier` (G01) + `ERDSEventId` (G03, URI del evento según Table 2) + grupo `Components`, con atributo `version="EN319522v1.1.1"` e `Id`. 
> Verbatim (5.2.2.28): "The ds:Signature shall be present enveloped within the ERDS Evidence." y "This digital signature should be a XAdES baseline signature as specified in ETSI EN 319 132-1 [i.7]."
Recomienda augmentar de XAdES-B-B a **XAdES-B-T** (añadiendo `xades:SignatureTimeStamp`). Admite también evidencia en **PDF** para consumo humano, pero su formato queda **fuera de alcance** (XML es el preferente para interoperabilidad/automatización).

**Identidad:** los atributos de persona física/jurídica se expresan con `saml:Attribute` del **eIDAS SAML Attribute profile**; soporta `saml:Assertion` y tokens OAuth2 para detalles de autenticación.

**CSI / capacidades (cl. 6):** routing y trust vía **SMP (OASIS Service Metadata Publishing v1.0)** y **TSL (TS 119 612)**; cada ServiceEndpoint (ERDS RI) lleva el certificado X.509 de firma. El elemento `ERDSMetadata` (capacidades) se publica como **extensión SMP** con `ExtensionID/Name="ERDSMetadata"`, `ExtensionAgencyID="ETSI"`, `ExtensionURI="http://uri.etsi.org/19522/v1#ERDSMetadata"`.

**Esquema XSD (Annex A, normativo):** fichero `1952203xmlSchema.xsd` (archivo `en_31952203v010201p0.zip`), también en:
`https://forge.etsi.org/rep/esi/x19_52203_ERDS/raw/v1.2.1/1952203xmlSchema.xsd`.
> Verbatim (4.3 y 5.2): "In case of conflict with the XML Schema file ..., the Schema file shall take precedence." (los fragmentos XML del documento son "for information only").

## Qué dice la norma vs qué hacemos nosotros
- (Por confirmar) Si integramos AS4/eDelivery, este XML (`RelayMetadata`, `Evidence`) y el XSD de forge.etsi.org son la referencia de implementación. El **XSD manda** sobre los ejemplos del PDF.
- Para evidencia legible por humanos se puede usar PDF, pero sin formato normalizado aquí: la interoperabilidad va por XML.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El atributo `version` lleva literalmente **"EN319522v1.1.1"** aun en la V1.2.1 del documento — es el identificador del formato, no la versión del EN. No "corregirlo" a 1.2.1.
- **El XSD tiene prioridad** sobre el XML impreso en la norma, que además contiene **erratas** evidentes (p. ej. `maxOccurs="ubounded"` y una comilla mal puesta en `NonEmptyMultiLangURIListType`; `version` sin tipo en `ERDSMetadataType`). No copiar los snippets a ciegas: bajar el `.xsd`.
- Firma de evidencia: **XAdES** (no CAdES) es la recomendación en 522-3 pese a que 522-2 admite los tres baselines; la nota de 522-2 ya apuntaba XAdES como mejor opción para servicios SOAP y CAdES para REM.
- El mapeo a **correo (RFC 5322)** no está aquí: vive en la familia REM (EN 319 532-3). Si el caso es REM, esta parte solo cubre el XML/AS4.
- `ds:DigestMethod/Value` en `PartInfo` puede omitirse bajo AS4 (el header AS4 ya lleva digest) — NOTE en 4.3.13.

## Preguntas abiertas / sin confirmar
- ¿El proyecto implementa/consume el binding AS4 (eDelivery) o solo necesitamos entender el formato? Si implementamos, descargar y fijar el XSD v1.2.1.
- Confirmar versión REM aplicable (EN 319 532-3) si aparece un flujo de correo registrado.

## Referencias
- Fuente oficial: ETSI EN 319 522-3 V1.2.1 (2024-01) — "ERDS; Part 3: Formats". https://www.etsi.org/deliver/etsi_en/319500_319599/31952203/
- XSD: https://forge.etsi.org/rep/esi/x19_52203_ERDS/raw/v1.2.1/1952203xmlSchema.xsd
- Base: OASIS SMP v1.0; SAML 2.0; eIDAS SAML Attribute profile; ETSI TS 119 612 (Trusted Lists).
- Fichas relacionadas: [[etsi-319-522-erds-serie]], [[etsi-319-522-2-erds-semantica]], [[etsi-319-522-1-erds-framework]], [[etsi-319-522-4-erds-bindings]], [[etsi-319-521-erds-provider]], [[xades-en-319-132]]
- Personas que saben de esto: (por asignar)

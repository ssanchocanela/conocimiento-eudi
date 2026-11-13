---
tema: ETSI EN 319 522-4 — Bindings de interoperabilidad ERDS (AS4 / BDXL / SMP / Trusted List)
estado: revisado
fuente: norma
version_norma: "EN 319 522-4-1 v1.2.1 (2019-01); EN 319 522-4-2 v1.1.1 (2018-09); EN 319 522-4-3 v1.1.1 (2018-09)"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [erds, qerds, as4, ebms, bdxl, smp, trusted-list, eidas, servicios-confianza, bindings]
capa: curado
id: etsi-319-522-4-erds-bindings
node_type: Estandar
in_force: true
provenance: { instrumento: "EN 319 522-4-1 v1.2.1 (2019-01); EN 319 522-4-2 v1.1.1 (2018-09); EN 319 522-4-3 v1.1.1 (2018-09)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-522-erds-serie }
  - { tipo: referencia, destino: etsi-319-522-1-erds-framework }
  - { tipo: referencia, destino: etsi-319-522-2-erds-semantica }
  - { tipo: referencia, destino: etsi-319-522-3-erds-formatos }
---

# ETSI EN 319 522-4 — Bindings de interoperabilidad ERDS

## En una frase
La Parte 4 de la serie EN 319 522 define *cómo* se materializan sobre protocolos concretos los mensajes y metadatos abstractos del servicio de entrega electrónica certificada (ERDS): el transporte de mensajes y evidencias sobre **AS4/ebMS 3.0**, y el descubrimiento y la confianza entre ERDS sobre **BDXL + SMP + Trusted List / PKI**.

## Contexto / dónde encaja
- Un **ERDS** (Electronic Registered Delivery Service) es un servicio de confianza eIDAS; su variante cualificada es el **QERDS**. Esta serie es la base normativa de los QERDS bajo **Reglamento (UE) 910/2014** y su desarrollo técnico (**CIR 2025/1944** en la actualización del régimen de servicios cualificados).
- **Posición respecto del wallet: ADYACENTE.** El ERDS/QERDS no es un componente del EUDI Wallet; es un servicio de confianza que puede interoperar con flujos de wallet (p. ej. entrega certificada de documentos a un ciudadano identificado) pero vive en su propia pila (TC ESI de ETSI).
- Esta ficha consolida las tres sub-partes de bindings (4-1, 4-2, 4-3) porque son documentos cortos y muy técnicos. Para el marco y la semántica ver la ficha de serie [[etsi-319-522-erds-serie]] y las de detalle [[etsi-319-522-1-erds-framework]], [[etsi-319-522-2-erds-semantica]], [[etsi-319-522-3-erds-formatos]].

## Modelo de interfaces (lo que bindean estas partes)
La serie distingue dos tipos de interfaz entre ERDS:
- **ERDS-RI** (Relay Interface): transporte de los mensajes ERD entre ERDS. La bindan **4-1** (mensajes con contenido) y **4-2** (evidencias/identificación desacopladas) sobre **AS4**.
- **CSI** (Common Service Interface): descubrimiento de destinatario, descubrimiento de capacidades y evaluación de confianza. La binda **4-3** sobre **BDXL / SMP / Trusted List / PKI**.

---

## Parte 4-1 — Message delivery bindings (v1.2.1, 2019-01)

**Título oficial:** *Electronic Signatures and Infrastructures (ESI); Electronic Registered Delivery Services; Part 4: Bindings; Sub-part 1: Message delivery bindings.*

### Alcance
Enlaza los mensajes ERD —cuya semántica define 319 522-2 y cuyo formato define 319 522-3— al protocolo de transmisión **AS4**: *"the present document defines the binding of the ERD messages [...] to the specific transmission protocol AS4"* (cl. 1).

### Bindings / mecanismos clave
- **Perfil ERDS de AS4 vía P-Modes.** La configuración del intercambio ebMS v3/AS4 se hace con P-Modes (parámetros de processing mode); este documento fija restricciones y valores por defecto creando un "ERDS profile" de AS4 (cl. 5.1).
- **Solo push + conformance ebHandler.** *"ERDS shall only use the push message exchange pattern"* y *"ERDS shall conform to the AS4 ebHandler Conformance Clause"* (cl. 5.2).
- **Mensajes empaquetados como User Messages con payloads SOAP attachments.** *"ERD messages shall be packaged in User Messages [...] packaged as SOAP attachments, i.e. the SOAP Body shall not be used"* (cl. 5.2).
- **Part property de tipo de objeto.** Cada payload lleva `//PartInfo/Property` con nombre `http://uri.etsi.org/19522/v1#as4binding/PayloadType` y valor `UserContent` / `ERDSRelayMetadata` / `ERDSEvidence` (cl. 5.2, tabla 1). Siempre viaja al menos el payload de ERDS Relay metadata (XML de 319 522-3).
- **Roles y Service fijos.** `PMode.Initiator.Role`/`Responder.Role` = `.../as4binding/Roles/ERDS`; `PMode[1].BusinessInfo.Service` = `.../as4binding/Relay` (cl. 5.2).
- **Recibos firmados obligatorios.** *"both PMode[1].Security.SendReceipt [and] SendReceipt.NonRepudiation have value true"*; Receipt y Error síncronos (`ReplyPattern`/`AsResponse` = true) (cl. 5.2). Nota: el recibo indica éxito del intercambio ERD, no la entrega final al destinatario.
- **Firma y cifrado obligatorios.** *"All AS4 messages exchanged between the ERDS shall be signed and encrypted by the sending ERDS"* (cl. 5.3). Cifrado: **AES-GCM128** (`xmlenc11#aes128-gcm`); transporte de clave **RSA-OAEP**; máscara **MGF1-SHA256**; hash y algoritmo de firma según **ETSI TS 119 312** (tabla 2).
- **Action por tipo de mensaje** (`PMode[1].Action`): `.../Actions/ERDdispatch` (ERD dispatch, cl. 5.4), `.../Actions/ERDserviceInfo` (serviceInfo, cl. 5.6), `.../Actions/ERDpayload` (ERD payload, cl. 5.7). Las piezas de user content se correlacionan con la metadata vía part property `.../as4binding/UserContentPartId` = `//UserContentInfo//PartInfo/Identifier`.
- **ERDS receipt desacoplado** → se delega en 4-2, cl. 5.3 (cl. 5.5).
- **Binding IETF RFC 5322** (correo) → *"shall be implemented as defined in ETSI EN 319 532-3"* (cl. 6) — es decir, REM.

---

## Parte 4-2 — Evidence and identification bindings (v1.1.1, 2018-09)

**Título oficial:** *Electronic Signatures and Infrastructures (ESI); Electronic Registered Delivery Services; Part 4: Bindings; Sub-part 2: Evidence and identification bindings.*

### Alcance
Enlaza la **evidencia e identificación** ERD a AS4 **cuando viajan desacopladas** del contenido de usuario al que se refieren: *"the binding of the [...] evidence and identification [...] to the specific transmission protocol AS4"* (cl. 1). Cuando no van asociadas al user content, evidencia + identificación forman un **ERD receipt** (cl. 4).

### Bindings / mecanismos clave
- **Reutiliza íntegramente el perfil AS4 de 4-1.** *"The generic requirements defined in ETSI EN 319 522-4-1, clause 5.2, shall apply to ERDS receipt"* (cl. 5.2). No redefine firma/cifrado/roles: hereda.
- **Action propio para el receipt.** *"the sending ERDS shall use http://uri.etsi.org/19522/v1#/as4binding/Actions/ERDSreceipt as value for PMode[1].Action"* (cl. 5.3).
- **Payloads del receipt.** *"In addition to the payload containing the ERDS Relay metadata the message shall include one or more payloads containing the ERDS evidence(s)"* (cl. 5.3).
- **Binding RFC 5322** → *"as provided by ETSI EN 319 532-3"* (cl. 6).

> Esta es la parte más corta de la serie: en la práctica es "ERD receipt = perfil AS4 de 4-1 + Action `ERDSreceipt` + payload(s) de evidencia".

---

## Parte 4-3 — Capability/requirements bindings (v1.1.1, 2018-09)

**Título oficial:** *Electronic Signatures and Infrastructures (ESI); Electronic Registered Delivery Services; Part 4: Bindings; Sub-part 3: Capability/requirements bindings.*

### Alcance
Binda la **Common Service Interface (CSI)**: localización/publicación de metadatos y, sobre todo, **el establecimiento de confianza entre ERDS**, incluido el sistema de **EU Trusted List** para servicios cualificados bajo 910/2014 y el formato de **CID (UE) 2015/1505** (cl. 1). Mapeo de servicios comunes (cl. 4):
- identificación de destinatario → **OASIS BDXL**;
- descubrimiento de capacidades → **OASIS SMP**;
- evaluación de confianza ERDS → **Trusted List** o **PKI de dominio**.

### Bindings / mecanismos clave
- **Localización de metadatos (BDXL, cl. 5).** BDXL se apoya en DNS: del participant identifier de un actor (destinatario o ERDS) se construye una query DNS que devuelve la URI del SMP. *"BDXL [...] requires a participant identifier to be registered in BDXL with one and only one URI to an SMP, i.e. one identity shall resolve to one SMP"* (cl. 5). Multi-ERDS se resuelve con redirección SMP o con participant identifiers acoplados a dominio.
- **Publicación de capacidades (SMP, cl. 6).** El repositorio apuntado por BDXL debe cumplir OASIS SMP v1.0: XML schema, firmas (XML DSIG enveloped de la cl. 3.6.2 de SMP), REST binding (cl. 3.2–3.5 de SMP). Las capacidades del ERDS se definen como **extensión a SMP** en 319 522-3, sin cambiar el ServiceMetadata existente. Un "service" en el modelo SMP es una URL = la **ERDS RI** a la que enrutar el mensaje.
- **Confianza — principio general (cl. 7.1).** Trust = existencia de un trust domain con governance. Para los bindings de TL (7.2–7.3) se verifica que *"the certificate is the service digital identity of an ERDS included in a relevant TSL"* o que tiene un path a una CA que lo sea; para PKI de dominio (7.4), path a la root-CA del dominio.
- **EU Trusted List / QERDS (cl. 7.2).** *"An ERDS that has been granted status as a qualified trust service according to Regulation (EU) No 910/2014, i.e. the service is a QERDS, shall be listed in the EU Trusted List system established in accordance with article 22"*. Formato de TL según **CID 2015/1505** y **ETSI TS 119 612**. Service type identifiers (`tsl:ServiceTypeIdentifier`):
  - `http://uri.etsi.org/TrstSvc/Svctype/EDS/Q` — QERDS cualificado;
  - `http://uri.etsi.org/TrstSvc/Svctype/EDS/REM/Q` — REM cualificado;
  - `http://uri.etsi.org/TrstSvc/Svctype/EDS` — ERDS no cualificado;
  - `http://uri.etsi.org/TrstSvc/Svctype/EDS/REM` — REM no cualificado.
- **Service digital identity (cl. 7.2).** Puede ser un único certificado de firma o una CA dedicada a emitir certificados a componentes del ERDS; una firma con subject cert que tenga path a esa CA *"shall be regarded as being digitally signed by the ERDS"*. Validación de confianza vía TL: validar la firma sobre el mensaje/evidencia, enlazar el signing cert con la service digital identity, verificar status `"granted"` y el service type correcto; para evaluación histórica, usar la información válida en ese momento.
- **Domain Trusted List (cl. 7.3).** TL fuera del régimen 910/2014: mismas reglas que 7.2 salvo enmiendas; formato TS 119 612, scheme y Scheme Operator publicados; puede restringir el subconjunto de service type identifiers.
- **Domain PKI (cl. 7.4).** Todos los ERDS reciben certificados X.509 de una PKI del dominio; confianza = certificado válido emitido en esa PKI + posesión de la clave privada. Sin más provisiones.
- **Confianza bilateral (cl. 7.5).** Fuera de estandarización: intercambio manual de certificados X.509 entre ERDS (habilita también cifrado entre ellos).

## Qué dice la norma vs qué hacemos nosotros
- Serie **adyacente al wallet**: no es un binding del EUDI Wallet. Se cura aquí como referencia de servicios de confianza eIDAS (QERDS) por su relevancia para flujos de entrega certificada e interoperabilidad de Trusted Lists.
- Pendiente de rellenar con nuestra implementación/decisiones de proyecto si en algún momento se integra un (Q)ERDS.

## Gotchas / cadáveres
- **4-1 es la única parte "gorda"**: 4-2 y 4-3 heredan masivamente de 4-1 (cl. 5.2). Si buscas firma/cifrado/roles AS4, están en 4-1, no en 4-2.
- **Versiones desalineadas**: 4-1 va por **v1.2.1 (2019)** mientras 4-2 y 4-3 siguen en **v1.1.1 (2018)**. Cítalas por separado.
- **Un identity ⇒ un SMP** en BDXL: el caso multi-ERDS obliga a redirección SMP o a participant identifiers compuestos con dominio (cl. 5).
- **"granted" es condición de confianza**, no basta estar listado: hay que comprobar el status actual del servicio en la TL (cl. 7.2).
- El binding de **correo (RFC 5322)** siempre se delega a **EN 319 532-3 (REM)**, tanto en 4-1 como en 4-2.
- `AES-GCM128` y `RSA-OAEP` están **hardcodeados** en 4-1 (tabla 2); el hash y el algoritmo de firma sí son "según TS 119 312".

## Preguntas abiertas / sin confirmar
- Encaje concreto de QERDS con flujos EUDI Wallet (¿entrega de attestations/documentos al wallet vía ERDS?) — no cubierto por estas normas.
- Estado de actualización de la serie 522-4 frente a **CIR 2025/1944** (actos de ejecución del nuevo régimen): verificar si hay revisiones ETSI posteriores alineadas.

## Referencias
- Fuente oficial: ETSI EN 319 522-4-1 v1.2.1; EN 319 522-4-2 v1.1.1; EN 319 522-4-3 v1.1.1 (TC ESI, descarga en www.etsi.org/standards-search).
- Normas relacionadas: ETSI EN 319 522-1/-2/-3 (framework, semántica, formatos); EN 319 532-3 (REM formats); TS 119 612 (Trusted Lists); TS 119 312 (Cryptographic Suites); OASIS AS4 / ebMS 3.0 / BDXL / SMP.
- Marco legal: Reglamento (UE) 910/2014 (eIDAS), art. 22; CID (UE) 2015/1505; CIR (UE) 2025/1944.
- Fichas internas: [[etsi-319-522-erds-serie]], [[etsi-319-522-1-erds-framework]], [[etsi-319-522-2-erds-semantica]], [[etsi-319-522-3-erds-formatos]].

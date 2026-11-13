---
tema: ETSI TS 119 478 — Interfaces con fuentes auténticas (Authentic Sources)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 478 V1.1.1 (2026-01)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, authentic-sources, eaa, qtsp, oauth, oots, etsi, 119478, eudi]
capa: curado
id: etsi-119-478-authentic-sources
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 478 V1.1.1 (2026-01)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-471-eaasp }
---

# ETSI TS 119 478 — Interfaces con fuentes auténticas (Authentic Sources)

## En una frase
Especifica las **interfaces técnicas para que un (Q)TSP verifique o recupere atributos contra una
fuente auténtica** del sector público (las del Anexo VI de eIDAS2), cumpliendo el Art. 45e: una
interfaz de descubrimiento (I1), una de verificación (I2), otra opcional de recuperación (I3) y la
autorización del usuario (I4), en dos variantes de binding (HTTP/OAuth e ISO 15000).

> Alcance (cl.1): el Art. 45e de eIDAS2 obliga a los EM a garantizar, hasta el 24-dic-2026, que los
> QTSP *"are able to verify at least the attributes listed Annex VI of the Regulation, wherever those
> attributes rely on authentic sources within the public sector, at the request of the user"*. El
> Art. 9 de CIR (UE) 2025/1569 detalla el mecanismo de verificación.

## Contexto / dónde encaja
Es la "fontanería" que permite que un proveedor de EAA ([[etsi-119-471-eaasp]]) valide los
atributos que va a atestiguar contra la fuente de verdad. Encaja con:

- **ETSI TS 119 471 (EAASP)**: `REQ-QEAASP-4.2.2.2-01` obliga al QEAASP a verificar la autenticidad
  de los atributos *"against the relevant authentic source at national level or via designated
  intermediaries"* — esta norma define **cómo** es esa interfaz.
- **OOTS / Reg. (UE) 2018/1724** (Single Digital Gateway): la interfaz I1 (Discover) reutiliza el
  _semantic repository_ y el _data services directory_ de los servicios comunes del OOTS.
- El resultado de I2 (Verify) es binario: *"exclusively states whether the attribute under
  consideration has been verified or not"* más el organismo responsable de la fuente auténtica
  (Art. 9(4) de CIR 2025/1569).

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Specification of interfaces related to Authentic Sources". Versión
  analizada **V1.1.1 (2026-01)**. Requisitos nombrados por rol: `REQ-DIP-*` (Discover Interface
  Provider), `REQ-ASIP-*` (Authentic Source Interface Provider), `REQ-AZP-*` (Authorization Server).
- **Arquitectura (cl.4)** — cinco interfaces lógicas:
  - **I1 (Discover)** la sirve el **DIP**: busca el identificador único de un atributo y recupera
    sus especificaciones semánticas y los _data services_ para verificarlo/recuperarlo. HTTP según
    ISO 15000-3 perfilado por la CE (OpenAPI en Annex A).
  - **I2 (Verify)** y **I3 (Retrieve)** las sirve el **ASIP** (la fuente auténtica o un intermediario
    en su nombre). `REQ-ASIP-4.3-01`: *"The ASIP shall provide the I2 (Verify) interface"*;
    `REQ-ASIP-4.3-02`: *"The ASIP may provide the I3 (Retrieve) interface"*.
  - **I4 (Authorize)** la sirve el **AZSP** (servidor OAuth 2.0) solo en el binding HTTP.
  - **I5 (User)**: entorno del usuario, aporta los datos de identificación del sujeto del atributo.
- **Dos variantes de binding** (`REQ-ASIP-4.3-04`), el ASIP elige una o ambas:
  - **HTTP / OAuth** (cl.6.1): `POST /verify` con objeto `verifyRequest`
    (`REQ-ASIP-6.1.1.1-01/02`); autorización por **OAuth 2.0 authorization code flow** (RFC 6749),
    donde la autenticación/consentimiento del usuario y la recogida de los datos de identificación
    ocurren en el paso de autorización (cl.6.1.3).
  - **ISO 15000** (cl.6.2): mensajería ebXML/AS4 (ISO 15000-2); la autorización se gestiona fuera de
    banda, bajo responsabilidad del QTSP auditado.
- **Verificación con fragmentos y fuzzy matching**: el ASIP debe soportar verificar atributos
  completos (`REQ-ASIP-6.1.1.1-08`) y puede soportar fragmentos (`attributeFragments` vía JSONPath)
  y _fuzzy matching_ de variaciones ortográficas (`REQ-ASIP-6.1.1.1-10`).
- **Identificación del ASIP** (`REQ-DIP-5.3.3-03-04`): `legalName` + `identifiers` con tipos URI
  normalizados (EORI, LEI, EUID, VATIN, TIN, Excise) según CIR (UE) 2024/2977.

## Qué dice la norma vs qué hacemos nosotros
- Es una norma de **interfaces/protocolo**, no de política. Define arquitectura, componentes,
  interfaces, protocolos y estructuras de datos; *"policy and security requirements for the involved
  resource service endpoints are beyond the scope"* (cl.1).
- El control de acceso es **potestad del EM** (`REQ-ASIP-4.3-03`, de `Art. 9(5)`): el ASIP *"should
  impose access controls... to determine that the requester is a trust service provider and is
  acting at the request of a legitimate user"*. El binding HTTP ofrece una realización concreta
  (OAuth); el ISO 15000 la deja fuera de alcance (pre-registro + auditoría).
- En nuestro despliegue (emisión EAA/PID) somos consumidores de I2/I3 como (Q)EAASP; aún no
  tenemos integración real contra fuentes auténticas (ver preguntas abiertas).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **I2 nunca devuelve el valor del atributo, solo verifica**: el QTSP envía atributo + datos de
  identificación del sujeto y recibe un booleano + responsable de la fuente. Para obtener el valor
  hace falta I3 (Retrieve), que es **opcional** y se apoya legalmente en el Art. 15(3) GDPR
  (derecho de acceso del interesado).
- **El usuario autoriza SIEMPRE antes de la petición** (cl.4.5): la autenticación/identificación/
  autorización *"always takes place before the verification or retrieval request is sent"*. En HTTP
  eso lo garantiza técnicamente el authorization code flow; en ISO 15000 es responsabilidad
  organizativa del QTSP (auditado).
- **El EUDIW es solo una opción** para obtener los datos de identificación del sujeto (cl.4.5,
  NOTE): también valen eID notificado o identity proofing según ETSI TS 119 461.
- **Reutilización del OOTS**: la interfaz Discover se apoya en los servicios comunes del
  Reg. 2018/1724; no es un directorio nuevo creado por esta norma.
- **Tres clases de TSP con acceso distinto** (cl.4.6): QTSP (acceso a I2 por Art. 45e), PUB-EAA
  Provider (Art. 45f) y TSP no cualificado — estos dos últimos solo si el ASIP lo concede.

## Preguntas abiertas / sin confirmar
- Qué binding usan las fuentes auténticas españolas (HTTP/OAuth vs ISO 15000/AS4) para los atributos
  del Anexo VI que nos interesen.
- Si en nuestro flujo de emisión llegamos a usar I2 (Verify) real o seguimos con fuentes no
  auténticas / mocks.
- Estado del "single point of verification" nacional (Art. 9 CIR 2025/1569).

## Referencias
- ETSI TS 119 478 V1.1.1 (2026-01) — "ESI; Specification of interfaces related to Authentic
  Sources": https://www.etsi.org/deliver/etsi_TS/119400_119499/119478/
- Reglamento (UE) 910/2014 modificado (eIDAS2), Art. 45e y Anexo VI.
- CIR (UE) 2025/1569 (mecanismo de verificación, Art. 9 y 10), **enmendado por Reg. (UE) 2026/1735**
  — (verificar número/estado en EUR-Lex).
- CIR (UE) 2024/2977 (PID y EAA; identificadores de persona/organismo).
- Reg. (UE) 2018/1724 (SDG / OOTS, servicios comunes reutilizados por la interfaz Discover).
- Normas ligadas: [[etsi-119-471-eaasp]], ETSI TS 119 461 (identity proofing).
- Texto fuente: `scratchpad/etsi-pdfs/ts119478-v1.1.1.txt`.
- Personas que saben de esto: "(por asignar)".

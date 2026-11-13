---
tema: Serie ETSI EN 319 522 — Electronic Registered Delivery Services (ERDS/QERDS)
estado: revisado
fuente: norma
version_norma: "EN 319 522-1 v1.1.1; -2 v1.2.1; -3 v1.2.1; -4-1 v1.2.1; -4-2 v1.1.1; -4-3 v1.1.1"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [erds, qerds, eidas, servicios-confianza, indice, etsi, as4, trusted-list]
capa: curado
id: etsi-319-522-erds-serie
node_type: Lista
in_force: true
provenance: { instrumento: "EN 319 522-1 v1.1.1; -2 v1.2.1; -3 v1.2.1; -4-1 v1.2.1; -4-2 v1.1.1; -4-3 v1.1.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-522-1-erds-framework }
  - { tipo: referencia, destino: etsi-319-522-2-erds-semantica }
  - { tipo: referencia, destino: etsi-319-522-3-erds-formatos }
  - { tipo: referencia, destino: etsi-319-522-4-erds-bindings }
---

# Serie ETSI EN 319 522 — ERDS / QERDS (índice)

## En una frase
La serie EN 319 522 es la especificación técnica ETSI del **servicio de entrega electrónica certificada (ERDS)** eIDAS —y su variante cualificada **QERDS**—: arquitectura, semántica, formatos y bindings de interoperabilidad para que distintos proveedores de entrega certificada se relacionen de forma segura e interoperable.

## Contexto / dónde encaja
- Desarrolla técnicamente los requisitos de ERDS/QERDS del **Reglamento (UE) 910/2014 (eIDAS)** (arts. 43–44 para ERDS, art. 22 para Trusted Lists) y del régimen de ejecución asociado (**CIR (UE) 2025/1944**). Formato de Trusted Lists según **CID (UE) 2015/1505**.
- **Relación con el EUDI Wallet: ADYACENTE.** El ERDS es un servicio de confianza por sí mismo; no es un bloque del wallet. Se cura en la base de conocimiento como referencia de servicios de confianza y por su interoperabilidad potencial con flujos de wallet (entrega certificada, evidencias, Trusted Lists compartidas).
- Relación con **REM** (Registered Electronic Mail, serie EN 319 532): REM es un perfil de ERDS sobre correo; el binding RFC 5322 de la Parte 4 se delega a EN 319 532-3.

## Estructura de la serie (partes 1–4)

| Parte | Título | Objeto | Ficha de detalle |
|-------|--------|--------|------------------|
| **1** | Framework and Architecture | Marco, arquitectura, roles (S-ERDS/R-ERDS/intermedios), interfaces ERDS-RI y CSI, modelo de confianza | [[etsi-319-522-1-erds-framework]] |
| **2** | Semantic Contents | Semántica de los mensajes ERD (dispatch, payload, receipt, serviceInfo), evidencias e identificación, metadatos | [[etsi-319-522-2-erds-semantica]] |
| **3** | Formats | Formatos concretos (XML) de mensajes, metadatos de relay y evidencias; extensión de capacidades sobre SMP | [[etsi-319-522-3-erds-formatos]] |
| **4** | Bindings | Materialización sobre protocolos concretos — ver desglose abajo | [[etsi-319-522-4-erds-bindings]] |

### Parte 4 — sub-partes (bindings)
Consolidadas en una sola ficha: **[[etsi-319-522-4-erds-bindings]]**.
- **4-1 Message delivery bindings** (v1.2.1): mensajes ERD sobre **AS4/ebMS 3.0** (perfil ERDS vía P-Modes, push only, firma+cifrado obligatorios, Actions por tipo de mensaje). Correo → EN 319 532-3.
- **4-2 Evidence and identification bindings** (v1.1.1): **ERD receipt** (evidencia+identificación desacoplada) sobre AS4; hereda el perfil de 4-1 y añade Action `ERDSreceipt`.
- **4-3 Capability/requirements bindings** (v1.1.1): CSI sobre **BDXL** (localización vía DNS), **SMP** (publicación de capacidades) y confianza vía **EU Trusted List / Domain TL / Domain PKI / bilateral**.

## Cómo encajan las piezas (flujo de alto nivel)
1. **Descubrir** al destinatario y al ERDS destino → BDXL (DNS) devuelve URI de SMP (4-3, cl. 5).
2. **Leer capacidades** del ERDS destino → SMP + extensión ERDS (4-3, cl. 6; formatos en Parte 3).
3. **Establecer confianza** → EU Trusted List (QERDS con status `granted` y service type `EDS/Q`) o PKI de dominio (4-3, cl. 7).
4. **Relevar el mensaje** ERD entre ERDS → AS4 firmado y cifrado, con recibos firmados (4-1); si la evidencia viaja sola, ERD receipt (4-2).

## Qué dice la norma vs qué hacemos nosotros
- Serie adyacente; sin implementación propia documentada todavía. Esta ficha-índice sirve de mapa para localizar la parte correcta.

## Gotchas / cadáveres
- **Versiones no uniformes** en la serie: las partes 1/4-2/4-3 van por ramas distintas que 2/3/4-1. Indica siempre la versión de la parte citada (ver front-matter de cada ficha).
- **QERDS ≠ ERDS**: lo "cualificado" lo da la EU Trusted List (status `granted` + service type `EDS/Q` o `EDS/REM/Q`), no la norma técnica por sí sola.
- **No confundir con REM** (EN 319 532): REM es el perfil correo; la serie 522 es el ERDS genérico (AS4 como transporte de referencia).

## Preguntas abiertas / sin confirmar
- Alineación de la serie con **CIR (UE) 2025/1944** y posibles revisiones ETSI posteriores.
- Integración práctica QERDS ↔ EUDI Wallet (no cubierta por estas normas).
- Confirmar versiones exactas de las partes 1/2/3 al crear sus fichas de detalle (aquí indicadas de forma provisional).

## Referencias
- Fuente oficial: ETSI EN 319 522 partes 1–4 (TC ESI, www.etsi.org/standards-search).
- Marco legal: Reglamento (UE) 910/2014 (eIDAS) arts. 22, 43–44; CID (UE) 2015/1505; CIR (UE) 2025/1944.
- Fichas de detalle: [[etsi-319-522-1-erds-framework]], [[etsi-319-522-2-erds-semantica]], [[etsi-319-522-3-erds-formatos]], [[etsi-319-522-4-erds-bindings]].
- Relacionadas: serie EN 319 532 (REM); TS 119 612 (Trusted Lists); TS 119 312 (Cryptographic Suites).

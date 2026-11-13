---
tema: ETSI TS 119 431-1 — Requisitos del TSP que opera un QSCD/SCDev remoto (lado servidor)
estado: revisado
fuente: "norma: ETSI TS 119 431-1"
version_norma: ETSI TS 119 431-1 V1.3.1 (2024-12)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, qes, firma-remota, ssas, qscd, qtsp, sole-control, eudi]
capa: curado
id: etsi-119-431-1-firma-remota-tsp
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 431-1 V1.3.1 (2024-12)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-432-firma-remota-protocolo }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: firma-remota-qes }
---

# ETSI TS 119 431-1 — Requisitos del TSP que opera un QSCD/SCDev remoto

## En una frase
Define los **requisitos de política y seguridad** que debe cumplir el proveedor de servicios de confianza (TSP) que **custodia y opera el dispositivo de firma remoto** (QSCD/SCDev) por cuenta del firmante: es la base de conformidad del lado servidor de la firma en la nube. Es una de las tres piezas que cita el ARF (QES_23) junto con TS 119 431-2 y [[etsi-119-432-firma-remota-protocolo]].

## Contexto / dónde encaja
Es el "lado servidor" de la QES remota. Mientras [[etsi-119-432-firma-remota-protocolo]] define el **protocolo** de comunicación cliente→servidor, esta norma define **qué debe cumplir el TSP** que presta el servicio (política, seguridad, ciclo de vida de las claves, control exclusivo). El término que usa la norma para el servicio es **SSAS** (Server Signing Application Service), prestado por un **SSASP** (Server Signing Application Service Provider).

Se apoya normativamente en CEN **EN 419241-1/-2** (Trustworthy Systems Supporting Server Signing) y **EN 419221-5** (módulo criptográfico), y en ETSI **EN 319 401** (requisitos generales de TSP). Formato de salida AdES: [[pades-en-319-142]], [[jades-119-182-1]]; validación en [[creacion-validacion-en-319-102-1]].

## Alcance (verbatim)
> "The present document specifies generally applicable policy and security requirements for Trust Service Providers (TSPs) operating a remote Signature Creation Device (SCDev)." (cl. 1, Scope)

> "Specific requirements apply when the device is a remote QSCD as defined in Regulation (EU) 2024/1183 ... amending Regulation (EU) No 910/2014." (cl. 1)

El servicio = aplicación de firma servidor + QSCD/SCDev: *"The service consists of a server signing application and a QSCD / SCDev. The term used in the present document is Server Signing Application Service (SSAS)."* (cl. 1).

Importante — **no** define el protocolo de acceso, que queda en 119 432:
> "The present document does not specify protocols used to access the SSAS." (cl. 1, NOTE 5 remite a ETSI TS 119 432)

eIDASv2 convierte esto en servicio de confianza (incluso cualificado): *"Regulation (EU) 2024/1183 (eIDASv2) defines the management of remote electronic signature/seal creation devices as a trust service ... introduces the qualified trust service for the management of remote qualified electronic signature/seal creation devices."* (cl. 1, NOTE 1).

## Requisitos clave (con cita corta)
- **Control exclusivo (sole control)** incorporando EN 419241-1 por referencia: *"The present document incorporates EN 419241-1 requirements by reference. EN 419241-1 defines levels of assurance for sole control."* (cl. 4.1). Nota: *"Any applicable and referenced requirements on the Trustworthy System Supporting Server Signing (TW4S) in EN 419241-1 is a requirement on the SSAS."* (cl. 4.1, NOTE 1).
- **Componentes del servicio SSAS** (cl. 4.4), de los que cuelgan los identificadores de requisito (`OVR/GEN/LNK/SIG/DEL/EID`):
  - *Signing key generation*, *Certificate linking*, **eID means / identity linking** — *"links either an eID means references or an identity with the corresponding signing keys in order to provide sole control"*,
  - **Signature activation service** — *"verifies the signature activation data and activates the corresponding signing key in order to create a digital signature"*,
  - *Signing key deletion*, *eID means provision* (opcional).
- **Tres políticas** seleccionables (cl. 4.3.2): **LSP** (Lightweight), **NSP** (Normalized, best practice) y **EUSPv2** (EU SSAS v2, *"same quality as ... NSP but with specific requirements from the Regulation (EU) 2024/1183 ... related to remote QSCD management"*). Los requisitos EUSPv2 van en el **Annex A (normative)**.
- **Activación de firma / SAD** (cl. 6.3.1): *"Signing keys shall be usable in only those cases for which the signer's consent has been obtained."* (SIG-6.3.1-09). Autenticación, seguridad de protocolo, control de acceso y control de clave de firma aplican por referencia a EN 419241-1 (SIG-6.3.1-01…07).
- **Vínculo sesión↔documentos vía SAD** (SIG-6.3.1-13): la sesión de firma se liga *"either exactly to one SAD which contains the references of all documents that shall be signed within this session"* o a múltiples SAD solo para firmas consecutivas sobre el mismo documento (ej. PAdES, donde cada firma cubre las anteriores).
- **Ventana temporal** cuando la autenticación se liga directamente a la identidad: *"the signature session shall end at most 2 hours after the end of the identity verification process."* (SIG-6.3.1-14).
- **Acción explícita del firmante** (NSP): *"the SAP shall include an explicit action (not just a checkbox) of the signer to approve the authorization to sign the content of the specific documents referenced in the SAD."* (SIG-6.3.1-15).
- Propósito de conformidad: *"aimed to be used by independent bodies as the basis for a conformity assessment that a TSP can be trusted for operating a remote QSCD / SCDev."* (cl. 1). La norma **no** define cómo se evalúa (remite a EN 319 403).

## Uso en EUDI
El ARF (requisito **QES_23**) remite a **TS 119 431-1** (y -2) + **TS 119 432** para la QES remota del usuario: la EUDI Wallet permite al ciudadano crear una firma cualificada cuya clave reside en un **QSCD remoto operado por un QTSP** (este SSAS), activada con **control exclusivo** del firmante. La wallet aporta la autenticación fuerte / consentimiento que alimenta el SAD; el servidor (SSAS) es quien debe estar certificado contra esta norma. La política relevante para eIDAS 2.0 es **EUSPv2** (Annex A).

Ver índice y relación con CSC en [[firma-remota-qes]]. Protocolo en [[etsi-119-432-firma-remota-protocolo]].

## Gotchas / cadáveres
- **No confundir 431 con 432**: 431-1 = *requisitos del TSP/servidor* (política y seguridad); 432 = *protocolo de comunicación*. Son complementarias, no alternativas.
- Esta norma **hereda** medio stack por referencia: EN 419241-1/-2, EN 419221-5, EN 319 401. Una auditoría de 119 431-1 implica cumplir esos documentos CEN/ETSI, no solo este PDF.
- "Sole control" aquí es un término de EN 419241-1; para sellos puede leerse como "control" (cl. 4.1). El **SAM** (Signature Activation Module) y el **SAD** (Signature Activation Data) son el núcleo del cumplimiento del control exclusivo.
- Los requisitos EUSPv2 (los que importan para eIDAS 2.0) **no están en el cuerpo** sino en el **Annex A (normative)**; es fácil pasarlos por alto.
- Estructura de IDs: `SIG-6.3.1-15 [NSP] [CONDITIONAL]` — las etiquetas `[LSP]/[NSP]/[EUSPv2]` indican a qué política aplica cada requisito. Un requisito sin etiqueta aplica a todas.

## Preguntas abiertas / sin confirmar
- Versión vigente de **TS 119 431-2** (lado SCA / server signing application que compone el AdES). "(sin confirmar)".
- Si el proyecto integra un QTSP de firma remota concreto para la QES de usuario y bajo qué política (¿EUSPv2?). "(por completar)".
- Mapa exacto de qué certificación exige el Implementing Act de firma de eIDAS 2.0 sobre este SSAS.

## Referencias
- Fuente oficial: **ETSI TS 119 431-1 V1.3.1 (2024-12)** — ESI; Policy and security requirements for TSPs; Part 1: TSP services operating a remote QSCD / SCDev. Portal ETSI (búsqueda "119 431-1").
- Normas incorporadas por referencia: CEN EN 419241-1, EN 419241-2, EN 419221-5; ETSI EN 319 401, TS 119 461.
- Relacionadas: [[firma-remota-qes]], [[etsi-119-432-firma-remota-protocolo]], [[creacion-validacion-en-319-102-1]], [[pades-en-319-142]], [[jades-119-182-1]]
- Personas que saben de esto: "(por asignar)"

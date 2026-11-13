---
tema: ETSI TS 119 432 — Protocolo para la creación de firma digital remota
estado: revisado
fuente: "norma: ETSI TS 119 432"
version_norma: ETSI TS 119 432 V1.2.1 (2020-10)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, qes, firma-remota, protocolo, csc, dss-x, ssasc, scasc, eudi]
capa: curado
id: etsi-119-432-firma-remota-protocolo
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 432 V1.2.1 (2020-10)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-431-1-firma-remota-tsp }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: xades-en-319-132 }
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: firma-remota-qes }
---

# ETSI TS 119 432 — Protocolo para la creación de firma digital remota

## En una frase
Especifica el **protocolo y las interfaces** (mensajes request/response) que un cliente —p. ej. la EUDI Wallet— usa para pedir a un servidor remoto que **cree una firma digital / AdES** con una clave custodiada en la nube. Es el "cable" de la firma remota; se apoya en la **Cloud Signature Consortium (CSC) API** y en OASIS DSS-X. Es la tercera pieza que cita el ARF (QES_23) junto con TS 119 431-1/-2.

## Contexto / dónde encaja
Es el **protocolo de acceso** al servicio que [[etsi-119-431-1-firma-remota-tsp]] regula por el lado servidor. 119 431-1 dice *qué requisitos de seguridad/política* cumple el TSP; 119 432 dice *cómo se le habla*. La norma descompone el proceso en dos componentes:
- **SSASC** (Server Signing Application Service Component) — crea el **valor de firma digital (DSV)** interactuando con el SCDev que tiene la clave privada del firmante.
- **SCASC** (Signature Creation Application Service Component) — compone el **AdES** final (añade atributos, construye PAdES/JAdES/etc.).

Formatos de salida AdES: [[pades-en-319-142]], [[jades-119-182-1]], [[xades-en-319-132]], [[cades-en-319-122]]; proceso de creación en [[creacion-validacion-en-319-102-1]].

## Alcance (verbatim)
> "The present document specifies protocols and interfaces applicable when the process of creating AdES digital signatures as defined by ETSI TS 119 102-1 ... and/or digital signature values ... is carried out by a distributed solution comprised of two or more systems/services/components." (cl. 1, Scope)

Limitado a **server signing** (clave en servicio compartido remoto), no a firma local:
> "The present document is limited to remote server signing, i.e. the signing key is held in a remote shared service." (cl. 1)

La autenticación del firmante queda **fuera de alcance**:
> "The way in which the user identity verification process is carried out by the service provider or any suggestion concerning the usage of multi-factor authentication mechanisms is out of the scope of the present document." (cl. 1)

## Requisitos clave (con cita corta)
- **Dos bindings / sintaxis** por cada protocolo: *"the present document specifies two bindings, each one in a different syntax (XML and JSON), for each of the protocols mentioned above."* (cl. 1).
- **Reutiliza CSC y OASIS DSS-X**: *"As far as it has been possible and suitable, the protocols have re-used constructs of CSC JSON and OASIS DSS-X XML specifications."* (cl. 1). El binding JSON se apoya en la **CSC API**; el XML en **OASIS DSS-v2.0** (namespace `http://uri.etsi.org/19432/v1.1.1#`, prefijo `etsisig`).
- **SSASC — interfaz de valor de firma**: *"The SSASC interface has the Data To Be Signed Representation (DTBSR) and other parameters as main input and the digital signature value as main output."* (cl. 4.2).
- **SCASC — interfaz de documento/AdES**: *"The SCASC interface has the document(s) to be signed (SD) or its (their) representation (SDR) and other parameters as main input and the signed document(s) or the digital signature(s) as main output."* (cl. 4.2).
- **Hash en cliente o servidor** (cl. 4.3.1): el SDR (hash) puede calcularse donde está el documento o en el SCASC; enviar solo el SDR *"limits threats to confidentiality"* (no se expone el contenido del documento al servicio).
- **Modo síncrono/asíncrono** seleccionable por el cliente (cl. 7.2): en asíncrono el SCS acepta la petición y devuelve un identificador de respuesta para recoger el resultado más tarde.
- **Mensajes principales** (cl. 8): creación de firmas AdES (A/B) y creación de **DSV** (C/D). La creación de DSV en JSON se realiza *"by means of the signatures/signHash method as specified in CSC standard [1]"* (cl. 8.3.1.2) — es decir, el binding JSON delega directamente en el método CSC `signatures/signHash`.

## Apoyo en la CSC API (gotcha de versiones)
La referencia **normativa [1]** de esta edición es:
> "Cloud Signature Consortium Standard (Version 1.0.3.0): 'Architectures and protocols for remote signature applications'." (cl. 2.1, ref [1] — `CSC_API_V1_1.0.3.0.pdf`)

Es decir, **TS 119 432 V1.2.1 referencia CSC v1.0.3.0**, mientras la industria ya despliega **CSC API v2.x** (2.0.0.2 de 2023 y posteriores). Es una desalineación real de versiones a vigilar al integrar un proveedor CSC moderno. Ver [[firma-remota-qes]] para el detalle CSC.

## Uso en EUDI
El ARF (**QES_23**) remite a **TS 119 432** como el protocolo por el que la EUDI Wallet pide la creación de la firma cualificada remota del usuario. El flujo típico:
1. La wallet (como SCA/cliente) se autentica ante el QTSP (OAuth2, fuera de alcance de esta norma) y accede a la *credential* (clave en el QSCD remoto regulado por [[etsi-119-431-1-firma-remota-tsp]]).
2. La wallet calcula el **hash/DTBSR** del documento (o lo envía) y llama al SSASC (binding JSON → método CSC `signatures/signHash`) con el consentimiento/activación del firmante.
3. El servidor firma con la clave en el QSCD y devuelve el **DSV**.
4. El SCASC (en servidor o en la wallet) compone el **AdES** final (PAdES/JAdES...).

Esta norma es el contrato de mensajes; la seguridad del servidor la fija 119 431-1/-2. Índice en [[firma-remota-qes]].

## Gotchas / cadáveres
- **431 vs 432**: 431 = requisitos del TSP (política/seguridad); 432 = el protocolo. No son alternativas.
- **CSC desalineado**: V1.2.1 ancla CSC **v1.0.3.0**; los proveedores reales usan CSC **v2.x**. Al integrar, confirmar qué versión CSC habla el QTSP y no asumir que "119 432" implica CSC v2.
- **Dos bindings** (XML/JSON) para la misma semántica: muchos proveedores solo implementan el **JSON/CSC**. El XML va sobre OASIS DSS-v2.0.
- La **autenticación del firmante no la define 119 432** (out of scope); el "cómo demuestra el usuario que es él" vive en el QTSP + en los requisitos de activación de 119 431-1 (SAD/SAM) y en la wallet.
- Enviar **SDR (hash)** en lugar del documento completo es la opción recomendada por confidencialidad; condiciona qué formatos LT/atributos se pueden construir en servidor vs cliente.

## Preguntas abiertas / sin confirmar
- ¿Existe edición posterior de TS 119 432 que referencie CSC v2.x? "(sin confirmar)".
- Qué binding (JSON/CSC vs XML/DSS) y qué método concreto usa el proveedor integrado en el proyecto. "(por completar)".
- Formato(s) AdES de salida que la wallet debe producir para la QES de usuario. "(por confirmar en ARF/Implementing Act)".

## Referencias
- Fuente oficial: **ETSI TS 119 432 V1.2.1 (2020-10)** — ESI; Protocols for remote digital signature creation. Portal ETSI (búsqueda "119 432").
- Referencias normativas: CSC Standard v1.0.3.0 (ref [1]); OASIS DSS-v2.0 y perfiles AdES para DSS-v2.0.
- Relacionadas: [[firma-remota-qes]], [[etsi-119-431-1-firma-remota-tsp]], [[creacion-validacion-en-319-102-1]], [[pades-en-319-142]], [[jades-119-182-1]]
- Personas que saben de esto: "(por asignar)"

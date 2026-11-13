---
tema: Firma remota / QES — índice (ETSI TS 119 431-1/-2, TS 119 432 y CSC API)
estado: revisado
fuente: "norma: ETSI TS 119 431-1 / -2, TS 119 432 + CSC API"
version_norma: TS 119 431-1 V1.3.1 (2024-12) · TS 119 431-2 "(sin confirmar)" · TS 119 432 V1.2.1 (2020-10) · CSC API v2.0.0.2 (2023) "(2.1/2.2 posteriores)"
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, qes, firma-remota, csc, qscd, qtsp, indice, eudi]
capa: curado
id: firma-remota-qes
node_type: Concepto
in_force: true
provenance: { instrumento: "TS 119 431-1 V1.3.1 (2024-12) · TS 119 431-2 '(sin confirmar)' · TS 119 432 V1.2.1 (2020-10) · CSC API v2.0.0.2 (2023) '(2.1/2.2 posteriores)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-431-1-firma-remota-tsp }
  - { tipo: referencia, destino: etsi-119-432-firma-remota-protocolo }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
---

# Firma remota / QES — índice

## En una frase
Conjunto de normas que permiten crear una **firma cualificada (QES) en la nube**: la clave vive en un QSCD remoto gestionado por un QTSP, y el usuario (o su wallet) la activa de forma remota con **control exclusivo**, en vez de necesitar una tarjeta/token local. Esta ficha es el **índice**; el detalle está en las fichas por norma.

## Mapa de fichas
- **[[etsi-119-431-1-firma-remota-tsp]]** — ETSI **TS 119 431-1 V1.3.1 (2024-12)**: requisitos de **política y seguridad del TSP** que opera el QSCD/SCDev remoto (lado servidor, "SSAS"). El *qué debe cumplir* el servidor.
- **[[etsi-119-432-firma-remota-protocolo]]** — ETSI **TS 119 432 V1.2.1 (2020-10)**: el **protocolo** cliente→servidor para pedir la creación de la firma. El *cómo se le habla*. Se apoya en la **CSC API** (binding JSON) y OASIS DSS-X (binding XML).
- **ETSI TS 119 431-2** — requisitos del TSP que opera la **Signature Creation Application** (compone el AdES). Versión "(sin confirmar)". Ficha propia pendiente.
- **Cloud Signature Consortium (CSC) API** — spec de industria (REST/OAuth2) que es la base técnica del binding JSON de 119 432. Sin ficha propia aún; resumen abajo.

## Cómo encajan (vista de conjunto)
1. La wallet (como SCA/cliente) se autentica ante el QTSP y accede a una *credential* (clave en el QSCD remoto) — regulado por **119 431-1**.
2. El firmante autoriza con control exclusivo (SAD / Signature Activation Data; autenticación fuerte por operación) — requisitos en **119 431-1** (SAM/SAD).
3. La wallet envía el **hash/DTBSR** (o el documento) por el protocolo de **119 432** → el servidor firma con la clave en el QSCD → devuelve el valor de firma (DSV).
4. Se compone el formato **AdES** final (PAdES, JAdES...) — [[pades-en-319-142]], [[jades-119-182-1]].

Regla mnemotécnica: **431 = requisitos del servidor (seguridad/política)**; **432 = protocolo de comunicación**; **CSC = relleno técnico del binding JSON de 432**.

## CSC API (resumen, sin ficha propia)
- Especificación del **Cloud Signature Consortium** (industria, no ETSI/ISO): REST + OAuth2 para firma remota.
- **119 432 V1.2.1 referencia normativamente CSC v1.0.3.0** (ref [1] de la norma), mientras la industria usa **CSC v2.x** (doc v2.0.0.2 de 2023; existen v2.1/v2.2 "(fechas sin confirmar)"). → desalineación de versiones a vigilar al integrar.
- Métodos clave que reutiliza 119 432: `signatures/signHash` (creación de DSV) y la gestión de *credentials*.
- Citar ETSI 119 431/432 como **norma** y CSC como **spec de referencia**.

## Uso en EUDI
El ARF prevé que la wallet permita crear firmas/sellos cualificados mediante un QSCD **local o remoto** operado por un QTSP. Para la **QES remota del usuario desde la wallet**, el requisito **ARF QES_23** remite a **TS 119 431-1 / -2 + TS 119 432**. La wallet actúa de SCA y aporta la autenticación fuerte / consentimiento que alimenta el SAD.

## Preguntas abiertas / sin confirmar
- Versión vigente de **TS 119 431-2** y ficha propia.
- Versión CSC API vigente y cuál exige el Implementing Act de firma de eIDAS 2.0. "(sin confirmar)".
- Si el proyecto integra un QTSP de firma remota concreto y bajo qué política (¿EUSPv2 del Annex A de 431-1?).
- Formato(s) AdES de salida que fija la normativa para la wallet.

## Referencias
- [[etsi-119-431-1-firma-remota-tsp]] · [[etsi-119-432-firma-remota-protocolo]]
- CSC API: https://cloudsignatureconsortium.org/ (doc v2.0.0.2, 2023) + white paper CSC "EU Digital Identity Wallet / remote signing" (2024).
- Relacionadas: [[creacion-validacion-en-319-102-1]], [[pades-en-319-142]], [[jades-119-182-1]]

---
tema: ETSI TS 119 471 — Política y seguridad para proveedores de EAA (EAASP)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 471 V1.1.1 (2025-05)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, eaa, eaasp, qeaasp, politica, wallet-binding, wua, etsi, 119471, eudi]
capa: curado
id: etsi-119-471-eaasp
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 471 V1.1.1 (2025-05)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-478-authentic-sources }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: etsi-119-472-2-presentacion }
  - { tipo: referencia, destino: etsi-119-472-3-emision }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: access-certificates-y-registros }
---

# ETSI TS 119 471 — Política y seguridad para proveedores de EAA (EAASP)

## En una frase
Es la **norma de política y seguridad del proveedor de atestaciones electrónicas de atributos
(EAASP)**: qué debe verificar y controlar un TSP que emite/valida EAA — desde el identity proofing
del sujeto y la verificación contra fuentes auténticas hasta el _wallet binding_, la minimización de
datos y la gestión del ciclo de vida de la atestación.

> Alcance (cl.1): *"specifies policy and security requirements for electronic attestation of
> attributes trust service providers and the attestation of attributes services they provide...
> on attributes issuance and validation of EAA by the trust service provider"*.

## Contexto / dónde encaja
Es la capa de **política** sobre la emisión de EAA; se apoya en ETSI EN 319 401 (requisitos
generales de TSP) como única referencia normativa. Complementa:

- **ETSI TS 119 478 (fuentes auténticas)**: `REQ-QEAASP-4.2.2.2-01` exige verificar los atributos
  *"against the relevant authentic source at national level or via designated intermediaries"* —
  la interfaz la define [[etsi-119-478-authentic-sources]].
- **Formato de la EAA**: la norma es agnóstica de formato (SD-JWT VC, mdoc...), ver
  [[sd-jwt-vc]] / [[iso-18013-5-mdoc-mdl]]; la presentación la perfila
  [[etsi-119-472-2-presentacion]] y la emisión [[etsi-119-472-3-emision]] / [[openid4vci]].
- **Modelo de confianza**: WUA, Wallet Provider Trusted List, access certificate — ver
  [[modelo-confianza-eudi]] y [[access-certificates-y-registros]].

Distingue **EAASP** (no cualificado) de **QEAASP** (cualificado): las verificaciones contra fuente
auténtica a nivel nacional (`REQ-QEAASP-*`) son obligación del cualificado.

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Policy and Security requirements for Providers of Electronic Attestation
  of Attributes Services". Versión analizada **V1.1.1 (2025-05)**. Requisitos: `REQ-EAASP-*` (no
  cualificado), `REQ-QEAASP-*` (cualificado), `REQ-EAAS-*` (el servicio). Muchas cláusulas tienen
  sub-apartado **"EUDIW specific"** con los requisitos extra cuando la EAA se emite a un wallet.
- **Minimización de datos** (`REQ-EAASP-4.2.2.1-01`): *"The EAASP shall request only the minimum
  data necessary for the issuance of the EAA, in line with the principle of data minimization"*;
  y `-05`: *"shall not verify identity attributes that are not necessary for the EAA issuance"*.
- **Verificación contra fuente auténtica** (`REQ-QEAASP-4.2.2.2-01..03`): el QEAASP verifica la
  autenticidad del atributo contra la fuente auténtica nacional o intermediarios designados; *"should,
  if possible, be carried out electronically"*.
- **EUDIW específico — autenticación mutua y validación del wallet** (cl.4.2.2.3):
  - `REQ-EAASP-4.2.2.3-01`: validar el **PID/LPID** recibido del Wallet Unit antes de emitir.
  - `REQ-EAASP-4.2.2.3-02`: autenticarse con **access certificate** emitido por una CA cualificada,
    con autenticación mutua.
  - `REQ-EAASP-4.2.2.3-07`: verificar la **WUA** (firma, trust anchor en la Wallet Provider Trusted
    List, no revocada) y que el EUDIW Provider está en dicha lista.
  - `REQ-EAASP-4.2.2.3-04`: con _wallet binding_, probar la posesión de la clave privada del WSCD y
    de la clave privada de atestación.
- **Anti-linkability** (`REQ-EAASP-4.2.2.3-11`): mitigar el riesgo con al menos uno de: atestaciones
  de validez limitada, _once-only_, lotes rotatorios o atestaciones por-RP.
- **Selective disclosure** (`REQ-EAASP-4.2.2.3-10`): soportar divulgación selectiva para que el
  usuario comparta solo los atributos pedidos por el RP.
- **OpenID4VCI** (`REQ-EAASP-4.2.1.2-01`, `-4.2.2.3-08`): si soporta OpenID4VCI, debe incluir su
  access certificate en el _client metadata_.
- **Ciclo de vida**: cubre iniciación, emisión, uso, renovación y revocación (cl.4.2.x), gestión y
  operación del EAASP (cl.7: organización, cripto, continuidad, terminación, compliance, supply
  chain) sobre la base de EN 319 401.

## Qué dice la norma vs qué hacemos nosotros
- Es **política pura**: no fija el formato de la EAA ni el protocolo de emisión concretos (eso está
  en 119 472-x y OpenID4VCI); fija **qué controles** debe tener el proveedor.
- Nuestro issuer (p.ej. emisión PID/EAA) debe mapear estos requisitos: autenticación mutua con
  access cert, validación de WUA contra trusted list, minimización, selective disclosure y
  anti-linkability. Revisar hasta qué punto nuestra implementación valida la WUA y revocación del
  Wallet Unit (`REQ-EAASP-4.2.2.3-03/07`).
- La verificación contra fuente auténtica (`REQ-QEAASP-4.2.2.2-01`) es el punto que conecta con
  TS 119 478 y que hoy resolvemos con fuentes no auténticas/mocks.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **"EUDIW specific" es lo que de verdad aplica**: la mitad de los requisitos generales se
  endurecen en el sub-apartado EUDIW (autenticación del wallet, WUA, wallet binding). Leer siempre
  ambos.
- **Status service opcional para EAA de corta duración** (`REQ-EAASP-4.2.2.1-10`, EXAMPLE): *"short-
  term EAA does not require a status service to be supported"* — encaja con la estrategia de
  atestaciones de validez limitada para anti-linkability (no hace falta status list si expiran).
- **WSCD / WSCA / WUA**: el binding se hace a un **WSCA** del Wallet Unit (`REQ-EAASP-4.2.2.3-06`),
  y hay que validar el nivel de seguridad del **WSCD** (`REQ-EAASP-4.2.1.2-03`) usando la info de
  certificación del Wallet Provider.
- **Sujeto ≠ suscriptor** (`REQ-EAASP-4.2.1.1-03`): si el sujeto de la EAA no es quien la solicita,
  hay que obtener y verificar evidencia del derecho a actuar en su nombre (caso mandatos/representación).
- **Versión 2025-05**: es anterior a los últimos actos de 2026; cruzar con el acto CIR (UE) 2025/1569
  (enmendado por 2026/1735) para los atributos verificables y su calendario.

## Preguntas abiertas / sin confirmar
- Grado de conformidad real de nuestro issuer con los `REQ-EAASP-4.2.2.3-*` (validación WUA,
  revocación del Wallet Unit, wallet binding).
- Si vamos a cualificarnos como **QEAASP** (dispara las obligaciones de verificación contra fuente
  auténtica del Art. 45e) o quedarnos como EAASP no cualificado.
- Estrategia anti-linkability elegida (limitada / once-only / lotes rotatorios / por-RP).

## Referencias
- ETSI TS 119 471 V1.1.1 (2025-05) — "ESI; Policy and Security requirements for Providers of
  Electronic Attestation of Attributes Services":
  https://www.etsi.org/deliver/etsi_TS/119400_119499/119471/
- Reglamento (UE) 910/2014 modificado (eIDAS2), Art. 45d–45f (EAA / QEAA / PUB-EAA).
- CIR (UE) 2025/1569 (verificación de atributos vía fuentes auténticas), **enmendado por
  Reg. (UE) 2026/1735** — (verificar en EUR-Lex).
- CIR (UE) 2024/2977 (PID y EAA emitidas a EUDIW).
- Base normativa ETSI: EN 319 401 (requisitos generales de TSP).
- Normas ligadas: [[etsi-119-478-authentic-sources]], [[etsi-119-472-2-presentacion]],
  [[etsi-119-472-3-emision]].
- Texto fuente: `scratchpad/etsi-pdfs/ts119471-v1.1.1.txt`.
- Personas que saben de esto: "(por asignar)".

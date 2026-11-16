---
tema: Caso de uso — Firma electrónica (eSignature / QES) con la EUDI Wallet
estado: borrador
fuente: "CE Use case manual: e-signature"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, esignature, qes, ades, pades, xades, cades, asic, qscd, qtsp]
capa: curado
id: caso-esignature
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — e-signature Manual (digital-building-blocks, pág. 930452287)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: usa, destino: jades-119-182-1 }
  - { tipo: usa, destino: pades-en-319-142 }
  - { tipo: usa, destino: xades-en-319-132 }
  - { tipo: usa, destino: cades-en-319-122 }
  - { tipo: usa, destino: asic-en-319-162 }
  - { tipo: usa, destino: firma-remota-qes }
  - { tipo: ancla-en, destino: reg-2024-1183 }
  - { tipo: ancla-en, destino: reg-2024-2979 }
---

# Caso de uso — Firma electrónica (eSignature / QES)

## En una frase
La EUDI Wallet permite crear una **firma electrónica cualificada (QES)** —misma validez legal que una
manuscrita— bien **firmando la propia wallet** (certificada como QSCD), bien a través de un **dispositivo
remoto gestionado por un QTSP** (rQSCD).

## User journey (según el manual)
- **Wallet driven**: el usuario sube un contrato a la wallet; la wallet lo muestra y pide firma con PIN o
  biometría; conecta con un *trust provider* que verifica identidad y **sella** el documento → firmado.
- **QTSP driven**: el usuario se da de alta en un portal que exige firma; el portal muestra el contrato y
  ofrece su QTSP; el usuario escanea un QR y firma con PIN/biometría; la wallet envía la **prueba
  criptográfica** al QTSP, que firma y sella; el portal confirma.

## Atestación y formato
- No es una credencial PID: es una **firma**. Tipos: **AdES** o **QES**.
- Perfiles de firma: **PAdES, XAdES, CAdES** o contenedores **ASiC** (ver [[pades-en-319-142]],
  [[xades-en-319-132]], [[cades-en-319-122]], [[asic-en-319-162]]; para firma sobre atestaciones EUDI,
  [[jades-119-182-1]]). La wallet puede estar certificada como **QSCD**, o interactuar con un **rQSCD** de
  un QTSP (ver [[firma-remota-qes]], [[etsi-119-431-1-firma-remota-tsp]], [[etsi-119-432-firma-remota-protocolo]]).

> El manual cita los perfiles por nombre ("PAdES, XAdES, CAdES, ASiC") **sin números ETSI TS**; los
> identificadores (EN 319 142/132/122, 319 162) los aporta el corpus.

## Base legal (verbatim del manual)
- Commission Implementing Decision **(UE) 2015/1505** (listas de confianza de QTSP).
- Commission Implementing Decision **(UE) 2015/1506** (formatos mínimos de firmas/sellos avanzados;
  **arts. 27 y 37** del marco eIDAS 2).
- Implementing Regulation **2024/2981** (certificación de wallets, certificados cualificados).
- Implementing Regulation **2024/2979** (la wallet gestiona certificados ligados a QSCD) → [[reg-2024-2979]].
- Implementing Regulation **2025/1567** (gestión de rQSCD remotos).

*(Solo 2024/1183 y 2024/2979 tienen nodo en el corpus; el resto se cita en prosa.)*

## Estado / gobernanza
- eID nacionales que **ya ofrecen QES**: Austria, Bélgica, Chipre, Estonia, Grecia, Italia, Portugal, Ucrania.
- Pilotado por los LSP **POTENTIAL** y **NOBID**.
- Gobernanza: **QTSP** y **EU Trusted Lists**; servicios de confianza complementarios (sellado de tiempo,
  sello electrónico, autenticación de sitio web).

## Procedencia
CE — *e-signature Manual*, `.../pages/930452287/eSignature`. Consultado 2026-11-16.

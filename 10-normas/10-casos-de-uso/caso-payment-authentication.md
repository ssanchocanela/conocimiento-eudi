---
tema: Caso de uso — Autenticación de pagos (Payment Authentication / SCA)
estado: borrador
fuente: "CE Use case manual: payment authentication"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, pagos, sca, psd2, sd-jwt-vc, oid4vci, oid4vp, instant-payments]
capa: curado
id: caso-payment-authentication
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — Payment Authentication Manual (digital-building-blocks, pág. 935397429)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: usa, destino: sd-jwt-vc }
  - { tipo: usa, destino: openid4vci }
  - { tipo: usa, destino: openid4vp }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Autenticación de pagos (SCA con la wallet)

## En una frase
Autenticar pagos (online y en tienda) con la EUDI Wallet sobre la **infraestructura de pago existente**
(SEPA Credit Transfer, incluidos instantáneos y account-to-account, y tarjeta): habilita **Strong Customer
Authentication (SCA)** desde la wallet y compartir atributos (edad, permiso) durante el pago.

## User journey (según el manual; ejemplos no exhaustivos)
- **Online**: el portal de e-commerce envía una solicitud de pago; se pide escanear un **QR**; la wallet
  muestra **comercio, importe, atributos solicitados y consentimiento**; el usuario confirma con PIN/biometría;
  el comercio verifica identidad/edad y autentica el pago.
- **En tienda**: el terminal genera la solicitud y muestra el QR; misma confirmación en la wallet; el comercio
  verifica y procesa.
- *(La página advierte: los journeys son ejemplos centrados en usuario y comercio —no bancos/PSP— y pueden
  cambiar según los resultados de los LSP.)*

## Atestación y formato
- **Verifiable Credentials** "formateadas como **SD-JWT VC**, aunque pueden seguir otros formatos", con
  atributos opcionales (edad, residencia). Ver [[sd-jwt-vc]].
- **SCA Attestations**: emitidas por los **Payment Service Providers** en las Wallet Units; vinculan
  wallet–pagador–cuenta; su estructura varía por método de pago y se definirá en **SCA Attestation Rulebook(s)**.
- Protocolos: **OID4VCI** (entrega de SCA Attestations), **OID4VP** (presentación), "o **ISO/IEC 18013-5** en
  el futuro". Ver [[openid4vci]], [[openid4vp]]. Documento de referencia: *Specification of Electronic Payments
  SCA Implementation with the Wallet*.

## Base legal (verbatim del manual)
- Commission Delegated Regulation **(UE) 2018/389** (requisitos de **SCA**).
- Regulation **(UE) 2024/886** sobre **Instant Payments** (SCT Inst por defecto).
- Regulation **(UE) 2024/1183** (eIDAS 2) y sus Implementing Regulations → [[reg-2024-1183]].
- Regulation **(UE) 2014/910** (eIDAS). Marco **PSD2** y los próximos **PSD3/PSR**. **Art. 5f** del marco EUDI
  (por el que, **a finales de 2027**, los proveedores de servicios deben aceptar las EUDI Wallets para SCA).

*(Solo 2024/1183 tiene nodo; el resto en prosa.)*

## Estado / gobernanza
- Pilotado por los LSP **EWC** y **NOBID**; "WeBuild y Aptitude construyen sobre su trabajo". Hay vídeos demo.
  "Las especificaciones técnicas se finalizarán en próximos implementing acts y pueden cambiar."
- Gobernanza: **PSP/bancos** actúan como trust service provider y emiten SCA Attestations; acquirers y
  merchants; *trusted lists* federadas; marco de confianza eIDAS.

## Procedencia
CE — *Payment Authentication Manual*, `.../pages/935397429/Payment+Authentication`. Consultado 2026-11-16.

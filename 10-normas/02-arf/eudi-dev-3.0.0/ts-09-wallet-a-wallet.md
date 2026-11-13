---
tema: ARF TS9 — Interacciones Wallet a Wallet (W2W)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 9"
version_norma: ARF 3.0.0 (TS9)   # doc TS9 v1.1, 2026-05-28
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts9, wallet-to-wallet, mdoc, iso18013-5, proximity, ble]
capa: curado             # interno | curado
id: ts-09-wallet-a-wallet
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS9)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF TS9 — Interacciones Wallet a Wallet (W2W)

## Título oficial
*Specification of Wallet to Wallet interactions* (TS9, v1.1, 2026-05-28).

## Objetivo / alcance
Especifica cómo **dos EUDI Wallets interactúan en proximidad** para intercambiar PID u otras Attestations, según art. 5a(4)(c) y 5a(5)(a)(vi) del Reglamento [(UE) 910/2014]. Caso de uso único: dos usuarios acuerdan fuera de banda que uno (Holder) presente atributos al otro (Verifier).

Decisión de alcance clave: **W2W solo soporta atestaciones en formato mdoc conforme a ISO/IEC 18013-5** (no SD-JWT VC), porque toda transacción en proximidad en el ARF exige ISO 18013-5. Ver [[iso-18013-5-mdoc-mdl]].

## Cómo funciona (lo real)
- Se reutiliza el **device retrieval** de ISO/IEC 18013-5: el Holder actúa como *mdoc*, el Verifier como *mdoc reader*.
- **Device Engagement** extendido: se añade opcionalmente un `PresentationOffer` bajo la clave `-1` del `DeviceEngagement` (estructura CBOR propia, minimizada para caber en QR). `ServerRetrievalMethods` SHALL estar ausente.
- Si hay oferta, el `mdoc request` del Verifier SHALL ser un subconjunto de los `DataElementIdentifiers` ofertados; todos los `IntentToRetain` a `false`.
- Engagement: **QR obligatorio** para ambos roles (Holder y Verifier); NFC opcional. Data retrieval: **BLE obligatorio** ambos roles; NFC y Wi-Fi Aware opcionales. No se soporta server retrieval.

## Requisitos técnicos clave (STS9_*)
- STS9_01..04: activación explícita de modo W2W, aviso de uso solo con personas de confianza, elección de rol.
- STS9_12..18: construcción de `PresentationOffer` (`version` "1.0", `DocOffer`/`NameSpacesOffer`).
- STS9_30: el Verifier Wallet Unit SHALL ser autenticado por el Holder como Wallet Unit genuina y no revocada (mecanismo técnico aún no determinado).
- STS9_31..33: **rate limiting** del rol Verifier (máx. 5/hora, 20/día, 50/semana, ventanas deslizantes).
- STS9_34: si la petición excede la oferta, abortar con `DeviceResponse` `status = 10` sin documentos (respuesta en tiempo constante).
- STS9_37: el Verifier NO comunicará los valores recibidos a terceros.
- Objetivos de seguridad (Apéndice A): O1 autenticar Verifier, O2 evitar que WRPs eludan el registro, O3 prevenir recolección de datos.

## Estándares y versiones referenciadas
- [ISO/IEC 18013-5:2021] — base de proximidad (device engagement/retrieval, mdoc/mdoc reader, QR, BLE, NFC, Wi-Fi Aware). Ver [[iso-18013-5-mdoc-mdl]].
- CBOR / CDN para las estructuras (`DeviceEngagement`, `PresentationOffer`). Ver [[cbor-cose-base]].
- [RFC 2119] + [RFC 8174] — niveles de requisito.
- Reglamento [(UE) 910/2014] (art. 5a).

## Gotchas / cadáveres
- Más estricto que ISO 18013-5: allí el mdoc puede soportar solo NFC o solo QR; aquí QR es obligatorio para todos porque el Verifier usa su móvil personal (puede no tener NFC).
- El mecanismo de autenticación del Verifier Wallet Unit (STS9_30) está **sin resolver** — se analiza en el discussion paper "Topic J RR".

## Preguntas abiertas
- Mecanismo concreto de autenticación mutua de Wallet Units en W2W.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts9-wallet-to-wallet-interactions/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts9-wallet-to-wallet-interactions.md`
- Fichas relacionadas: [[iso-18013-5-mdoc-mdl]], [[cbor-cose-base]], [[arf-vision-general]]

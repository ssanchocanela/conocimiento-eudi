---
tema: ARF TS12 — Strong Customer Authentication (SCA) para pagos con la Wallet
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Technical Specification 12"
version_norma: ARF 3.0.0 (TS12)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts12, sca, psd2, pagos, dynamic-linking, sd-jwt, openid4vp]
capa: curado             # interno | curado
id: ts-12-sca-pagos
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS12)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF TS12 — SCA para pagos (electronic payments)

## Título oficial
*Specification of Strong Customer Authentication (SCA) Implementation with the Wallet* (TS12).

## Objetivo / alcance
Especifica estructuras de datos y reglas de procesamiento para realizar **Strong Customer Authentication (SCA)** conforme a [PSD2] (art. 97(1)) usando la EUDI Wallet. La wallet soporta por diseño los tres factores de autenticación (conocimiento, posesión, inherencia) y el **Dynamic Linking**.

Define el comportamiento de la Wallet Unit al recibir una petición de presentación de atributos de una **SCA Attestation** (un tipo de SUA Attestation emitido por el ASPSP del usuario y presentado junto con datos transaccionales a firmar). Se complementa con **SCA Attestation Rulebooks** del sector financiero. Basado en los Topics W y AA del ARF.

## Cómo funciona (lo real)
- La ASPSP (banco) emite una SCA Attestation en la wallet; en el pago, la Relying Party (PSP/Payee/PISP) hace una petición de presentación con los datos transaccionales a firmar (Dynamic Linking).
- Contenido: escenarios SCA, requisitos mínimos de los datos transaccionales en la petición, metadatos de la SCA Attestation, reglas de **rendering** del mensaje de display, y requisitos de interoperabilidad/seguridad del Wallet Solution.
- Los Rulebooks SCA extienden tipos de atestación, atributos, metadatos, datos transaccionales y reglas de renderizado.

## Requisitos técnicos clave
- Especificación mínima de los **transactional data** transportados en la petición de presentación.
- Metadatos de la SCA Attestation y su procesamiento.
- Reglas de renderizado del display message (lo que ve y confirma el usuario para el Dynamic Linking).
- Importes y divisas con [ISO 4217]; mensajería de pago alineada con [ISO 20022]; idiomas con [RFC 5646]; data URIs con [RFC 2397].

## Estándares y versiones referenciadas
- [PSD2] (Directiva (UE) 2015/2366, art. 97; RTS SCA) — base legal del SCA/Dynamic Linking.
- SD-JWT / SD-JWT VC — formato de la SCA Attestation (ver [[sd-jwt-vc]]).
- OpenID for Verifiable Presentations (ver [[openid4vp]]) y OpenID4VCI (ver [[openid4vci]]).
- [OAuth 2.0], [RFC 9101] (JAR), [RFC 7519] (JWT), [RFC 5646] (tags de idioma), [RFC 2397] (data URL), [RFC 2119]/[RFC 8174].
- [ISO 4217] (divisas), [ISO 20022] (mensajería financiera), [ISO 8601] (fechas).

## Gotchas / cadáveres
- TS12 fija el "marco"; el detalle fino (tipos de atestación, atributos, rendering) vive en los **SCA Attestation Rulebooks** del sector financiero, que hay que leer en paralelo.
- Nota de catálogo en eudi.dev: TS12, TS13 y TS14 aparecían con el mismo título por error de la ficha índice; los títulos reales difieren (SCA solo es TS12).

## Preguntas abiertas
- Publicación y versión final de los SCA Attestation Rulebooks.

## Referencias
- Fuente oficial (eudi.dev 3.0.0): https://eudi.dev/3.0.0/technical-specifications/ts12-electronic-payments-SCA-implementation-with-wallet/
- Fuente del texto: repo `eudi-doc-standards-and-technical-specifications`, `docs/technical-specifications/ts12-electronic-payments-SCA-implementation-with-wallet.md`
- Fichas relacionadas: [[sd-jwt-vc]], [[openid4vp]], [[openid4vci]], [[arf-vision-general]]

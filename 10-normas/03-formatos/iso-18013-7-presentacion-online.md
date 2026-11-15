---
tema: ISO/IEC TS 18013-7 — presentación online de mdoc
estado: borrador          # borrador | revisado | curado
fuente: "norma: ISO/IEC TS 18013-7:2025"
version_norma: ISO/IEC TS 18013-7:2025 (2ª ed.; cancela y sustituye a 2024)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [mdoc, iso18013-7, openid4vp, presentacion, online, formatos]
capa: curado             # interno | curado
id: iso-18013-7-presentacion-online
node_type: Estandar
in_force: true
provenance: { instrumento: "ISO/IEC TS 18013-7:2025 (2ª ed.; cancela y sustituye a 2024)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: mandatado-por, destino: reg-2024-2982 }
---

# ISO/IEC TS 18013-7 — presentación online de mdoc

## En una frase
ISO/IEC TS 18013-7 es la especificación técnica (TS) que **extiende el modelo mDL/mdoc de 18013-5 a la presentación remota/online** (presentar un mdoc a un verificador a través de internet, no solo en proximidad), definiendo los perfiles de transporte, entre ellos OpenID4VP.

## Contexto / dónde encaja
- Complementa a [[iso-18013-5-mdoc-mdl]]: 18013-5 define el **contenedor** mdoc (MSO, IssuerSigned, DeviceSigned) y la presentación de proximidad; 18013-7 añade **cómo presentarlo online**.
- Es la pieza que conecta mdoc con los **protocolos de presentación** de la EUDI Wallet (ver [[openid4vp]] si existe la ficha): la presentación online de un mDL/PID en mdoc se apoya en el perfil de OpenID4VP de esta TS.
- Al ser una **TS (Technical Specification)** y no una IS (International Standard), su estatus es pre-normativo/provisional y evoluciona por ediciones.

## Cómo funciona (lo real, no la teoría)
Estructura por anexos (lo relevante para integración):

- **Annex A — device retrieval a un sitio web**: camino basado en los mecanismos de 18013-5 (sesión mdoc cifrada) llevados a un contexto web. Separado del camino OID4VP.
- **Annex B — perfil OpenID4VP para recuperar un mdoc (normativo)**: define un **perfil mdoc-específico de OpenID4VP**, aclarando qué opciones son *mandatory-to-implement*. **Ojo con la versión de OID4VP:** el Annex B perfila un **draft** de OpenID4VP (draft 18, abril 2023, según fuentes de implementación), por lo que **varios nombres de parámetros difieren de OpenID4VP 1.0 final**.
- **Annex C — recuperación vía Digital Credentials API (normativo, añadido en la 2ª ed. 2025)**: integración con la Digital Credentials API del navegador (W3C) para invocar la wallet.
- **Annex D — OID4VP sobre Digital Credentials API**: aparece citado como **en borrador / previsto para una iteración futura**; no he encontrado un Annex D publicado de forma autoritativa. (sin confirmar)

En nuestro stack, la presentación online del PID/mDL en mdoc discurre por el perfil OID4VP (Annex B), con la salvedad de la versión de parámetros arriba indicada.

## Qué dice la norma vs qué hacemos nosotros
- **Versión de OID4VP**: el desfase entre el draft 18 que perfila el Annex B y OpenID4VP 1.0 (final) obliga a verificar parámetro a parámetro (`presentation_definition` vs DCQL, `client_id` schemes, response mode, cifrado de respuesta). Conviene fijar contra qué versión concreta valida cada verificador de nuestro ecosistema.
- **Transporte**: elegir entre Annex B (OID4VP) y Annex C (Digital Credentials API) según el canal (redirect same-device/cross-device vs invocación nativa del navegador).
- (Completar con el perfil concreto adoptado en nuestro despliegue.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **2024 vs 2025**: la 2ª edición (2025) **cancela y sustituye** a ISO/IEC TS 18013-7:2024. Cambios principales: actualización del Annex A.5 (autenticación MAC del mdoc) y **nuevo Annex C** (Digital Credentials API). Citar siempre la edición exacta.
- El `mdoc` que viaja online es el mismo de 18013-5 (MSO, device binding): los errores de digest/sal/`x5chain` de la ficha de 18013-5 aplican igual aquí.
- No confundir "Annex B perfila OID4VP" con "implementa OID4VP 1.0": es un draft anterior; los nombres de campos no coinciden 1:1.

## Preguntas abiertas / sin confirmar
- Estado real del **Annex D** (OID4VP sobre Digital Credentials API): citado como draft/previsto, sin publicación confirmada. (sin confirmar)
- Correspondencia exacta entre el perfil del Annex B (draft 18) y la versión de OpenID4VP que usan nuestros verificadores. (pendiente de verificar)
- Alcance literal de los anexos: texto ISO de pago y con derechos; aquí solo se resume alcance y rol.

## Referencias
- Fuente oficial: ISO/IEC TS 18013-7:2025 — "Personal identification — ISO-compliant driving licence — Part 7: Mobile driving licence (mDL) add-on functions" — https://www.iso.org/standard/91154.html (texto de pago; no reproducido)
- Edición anterior: ISO/IEC TS 18013-7:2024 (sustituida)
- Base del contenedor: [[iso-18013-5-mdoc-mdl]]
- Protocolo perfilado: OpenID for Verifiable Presentations (OID4VP) — perfil del Annex B (draft 18)
- Personas que saben de esto: (por asignar)

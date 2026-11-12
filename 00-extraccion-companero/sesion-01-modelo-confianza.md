---
tema: Sesión 1 de extracción — Modelo de confianza, trusted lists y firma
estado: borrador
fuente: proyecto
actualizado: 2026-11-12
responsable: (tú)
tags: [extraccion, sesion, trust, trusted-lists, firma-mdoc, status-list]
capa: interno
---

# Sesión 1 — Modelo de confianza, trusted lists y firma (≈60 min)

Primera sesión con el compañero. Es el **Bloque A** del [temario](temario-prioritario.md): lo de
mayor riesgo de pérdida. Método: [guía de entrevista](guia-entrevista.md) — **él habla y enseña en
pantalla, tú grabas y capturas**. No le pidas que escriba.

> Objetivo de la sesión: dejar por escrito el **modelo de confianza end-to-end** tal como está
> montado de verdad (no la teoría), y cerrar las preguntas abiertas que la ingesta de normas ha
> dejado marcadas. Cada pregunta de abajo sale de un hueco real del corpus o de una incidencia que
> él vivió: están pensadas para desbloquear lo que tiene en la cabeza.

## Antes de la sesión (tú, 10 min)
- Prepara la grabación (con su permiso) y pídele compartir pantalla con los entornos abiertos.
- Ten a mano, por si hace falta enseñarlos: `config-rpac-rprc-trustlist-cebsi.md`,
  `HANDOFF-wallet-RPRC-statuslist-TLS-block.md`, `verifier-mdoc-x5chain-fix/`,
  `HANDOFF-FNMT-attestation-mdoc-signer.md`, `INTEROP-WIA-statuslist-trust.md`.
- Deja abiertas las fichas destino para volcar luego: `30-interno/trust-trusted-lists-registros-rp.md`,
  `firma-mdoc-certs-x5c.md`, `status-lists-revocacion.md`.

## Bloque 1 (10 min) — El mapa, en una servilleta
Pídele que **dibuje** el modelo de confianza end-to-end y lo explique. Foto → ficha.
- "Dibújame quién confía en quién: wallet, issuer (PID/EAA), verifier, trusted lists, CAs. ¿Dónde
  está cada ancla de confianza y quién la publica?"
- "¿Qué listas consumimos de verdad hoy y de dónde? (RPRC del emisor en `wrprc.dev.credenciales.fnmt.es`,
  WIA en `issuer.eudiw.dev`, listas DEV de la CE…). ¿Cuáles son nuestras y cuáles de terceros?"

## Bloque 2 (20 min) — Recorrido guiado por las incidencias reales (aquí sale el oro)
Que **enseñe en pantalla** y vaya respondiendo el "¿y esto por qué?". Preguntas concretas:

**Trusted lists / registros**
- "El `trust_lists shape` que rompía el verifier-mdoc en CEBSI: ¿qué forma esperaba y qué llegaba?
  ¿Es un bug nuestro, de Kaytrust o de la propia lista? ¿Cómo lo diagnosticaste?"
- "La rotación de la CA de FNMT a «G2R» tumbó el TLS de la RPRC y dio `REVOCATION_STATUS_UNKNOWN`.
  ¿Qué había que confiar exactamente y dónde se configura? ¿Se arregló o sigue con workaround?"
- "El bug de `LoTELegalNotice` (string vs multilingüe) que tumbaba PID/POR/mDL: ¿está parcheado en
  la lib de la wallet o seguimos con variante conforme? ¿Es upstream (Kaytrust)?"
- "WRPAC sin `ServiceUniqueIdentifier` daba x5c «Untrusted». ¿Qué campos del registro RP son
  imprescindibles y cuáles se nos olvidan siempre?"

**Firma mdoc / certificados**
- "Cada credencial firma con su propio cert (`pid-provider-chained`, `mdl-provider-chained`,
  `pubeaa-corpme-chained`…). Dame el **inventario completo** de alias ↔ credencial ↔ entorno. ¿Cuáles
  faltan por confirmar (POR, otros)?"
- "El descasado cert↔clave tras un redeploy del signer: ¿por qué pasa y cómo se realinea (JSON_TRANSFORM
  en BD vs reimportar keystore)? ¿Qué NO hay que tocar nunca?"
- "El `x5chain` como array rompía `_extract_cert_der`. ¿El verifier debe validar la cadena completa
  hasta el trust anchor o solo la hoja? ¿Quedó decidido?"
- "La norma dice que la firma del PID mdoc es **CB-AdES** (no solo COSE_Sign1). ¿Sabes a qué nivel
  (B-B/B-T/B-LT) tendríamos que llegar y si hoy lo cumplimos?"

**Status lists / revocación**
- "El corpus tiene una discrepancia que hay que resolver: HAIP fija **Token Status List draft-14** y
  el acto 2026/1731 fija **draft-20**. ¿Cuál implementa nuestro stack hoy?"
- "El bloqueo de la status list por el header `Accept` por defecto (debía ser `application/statuslist+jwt`)
  y el plan-B con nginx: ¿sigue el proxy en pie? ¿se revierte en cada redeploy?"
- "El «inbox P-384 1.0» como plan B: ¿es el mismo workaround de status-list u otra cosa? (quedó sin
  confirmar en las fichas)."
- "Pregunta de interop sin cerrar: **¿quién debe firmar la revocación de la WIA**? ¿Se aclaró en algún
  evento o sigue abierto?"

## Bloque 3 (15 min) — Los cadáveres (las 4 transversales)
1. "De todo esto, ¿qué es lo que **nadie más** sabe?"
2. "¿Qué te preguntarías a ti mismo dentro de 6 meses y no sabrías responder sin mirar?"
3. "¿Qué parte está «bien» solo porque tú la vigilas? ¿Qué se rompe si nadie la toca?"
4. "Si esto falla un viernes a las 18:00, ¿a quién llamas y qué miras primero?"

## Bloque 4 (10 min) — Accesos y contactos (no las credenciales, dónde están)
- "¿Dónde están las credenciales/kubeconfig/Jenkins/Nexus de cada entorno (dev/staging/prod)? (ubicación,
  no el valor)."
- "Contactos clave por tema: FNMT (certs/TLS/onboarding), CORPME (datasource POR), Kaytrust (verifier/
  issuer), CE/EUDI (interop). Nombre + de qué responde cada uno."
- "¿Qué está **a medias** ahora mismo en trust/firma y cuál es el siguiente paso?"

## Después (tú, 15 min)
- Vuelca la grabación/notas a `30-interno/sesion-20261112-modelo-confianza.md`.
- Lleva cada respuesta a su ficha: trust → `trust-trusted-lists-registros-rp.md`; firma →
  `firma-mdoc-certs-x5c.md` + `etsi-119-152-1-cb-ades.md`; status → `status-lists-revocacion.md`.
- Resuelve en las fichas los "(sin confirmar)" que haya cerrado y marca en el [temario](temario-prioritario.md)
  lo cubierto del Bloque A. Commit + push.
- Apunta las preguntas que surjan para la **sesión 2** (emisión OID4VCI / PID / FNMT).

## Checklist de cierre de la sesión
- [ ] Diagrama del modelo de confianza capturado (foto).
- [ ] Inventario alias cert↔credencial↔entorno completo.
- [ ] Resuelto: draft-14 vs draft-20 de status list; nivel CB-AdES; quién firma revocación WIA.
- [ ] Estado real de los workarounds (proxy Accept, TLS G2R, LoTELegalNotice) tras el último redeploy.
- [ ] Ubicación de accesos + lista de contactos por tema.

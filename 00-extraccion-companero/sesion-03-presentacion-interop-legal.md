---
tema: Sesión 3 de extracción — Presentación, interoperabilidad, marco legal y roadmap (conceptual)
estado: borrador
fuente: proyecto
actualizado: 2026-11-15
responsable: (tú)
tags: [extraccion, sesion, openid4vp, presentacion, interop, conformance, legal, roadmap, contactos, conceptual]
capa: interno
---

# Sesión 3 — Presentación, interop, marco legal y roadmap (≈60 min)

Tercera sesión. **Bloques C y D (parte relacional) del [temario](temario-prioritario.md).** Requisito
previo: [sesión 1](sesion-01-modelo-confianza.md) (confianza) y [sesión 2](sesion-02-emision-oid4vci.md)
(emisión). Cierra el triángulo: tras **confiar** y **emitir**, aquí va **presentar** + el **marco que lo
rodea** (legal, interop/conformance) + lo que **viene** + **con quién se habla**.

> **Aviso de método (cambia respecto a las sesiones 1 y 2):** buena parte de esta sesión —eventos de
> interop, test suites, implementaciones de referencia, Large Scale Pilots y **contactos**— **NO está en
> ninguna norma**. Ahí no hay corpus contra el que contrastar: su respuesta **ES** el entregable. Eso es
> lo que de verdad se pierde cuando se va. Captúralo verbatim, con nombres, URLs y fechas.
> Método: conversación con pizarra; que razone y que **abra su agenda/correo** para los contactos.

## Antes (tú, 5 min)
- Corpus a mano: `04-protocolos/openid4vp.md`, `dcql.md`, `05-confianza-pki/etsi-119-472-2-presentacion.md`,
  `03-formatos/iso-18013-7-presentacion-online.md`, el tracker legal y el índice.
- Volcado luego a `30-interno/presentacion-interop-contactos.md` + `20-decisiones/` para lo que sean decisiones.
- Lee antes el [contraste previo](#contraste-previo-con-la-normativa-y-con-lo-tácito-2026-11-15): da las
  respuestas que la norma sí fija y marca qué bloques son tácitos (sin corpus).

## Bloque 1 (14 min) — Presentación de credenciales
- "Recorre una **presentación** de principio a fin (OID4VP / ISO 18013-7): ¿qué pide el verifier, cómo
  construye la wallet la respuesta, qué se verifica a cada lado?"
- "**DCQL** vs presentation_definition: ¿qué usamos y por qué? ¿Cómo se expresa qué atributos se piden?"
- "**Same-device vs cross-device**, response modes, `transaction_data`, Digital Credentials API del
  navegador: ¿qué soportamos y qué no?"
- "¿Qué relaciones de confianza comprueba la wallet sobre el **verifier** en la presentación (WRPAC,
  WRPRC, over-asking) y qué comprueba el verifier sobre la **credencial** (firma del emisor, estado)?"
- "El **AS de presentación** (el que se desplegaba ~2026-10) y el patrón **PDI/POR** (presentación durante
  la emisión): ¿qué son, en qué estado están y por qué nos importan?"

## Bloque 2 (12 min) — Marco legal: mapa de aplicabilidad
- "Dame el **mapa mental legal**: qué acto aplica a qué capa (wallet, emisión, presentación, trust) y
  **desde cuándo**. ¿Qué es **obligatorio** vs **recomendado**?"
- "**Fechas clave** 2026/2027/2028 que nos condicionan (disponibilidad de wallets, aplicación de los IAs,
  validación obligatoria del WRPRC…). ¿Cuál es la que más nos aprieta?"
- "**LoA alto**: ¿de qué se predica exactamente (wallet/PID), y qué nos exige en la práctica?"
- "**Reconocimiento transfronterizo**: ¿qué significa que una wallet/credencial de otro Estado valga aquí
  y viceversa? ¿Dónde está el criterio tácito que aplicamos ante ambigüedades legales?"

## Bloque 3 (14 min) — Interoperabilidad y conformidad  **(oro tácito — poco corpus)**
- "¿Qué significa para nosotros **ser conforme**? ¿Contra qué nos medimos?"
- "**Test suites / implementaciones de referencia**: EUDI Reference Implementation, EUDIPLO, CEBSI,
  conformance de OpenID… ¿cuáles usamos, para qué, y cuál es fiable vs cuál engaña?"
- "**Eventos de interoperabilidad**: ¿a cuáles nos hemos presentado o presentaremos? ¿Qué se prueba, con
  quién, y qué aprendimos (qué rompió)?"
- "**Certificación**: la lista de **wallets certificadas**, el papel de los **CAB** (organismos de
  evaluación), supervisión. ¿Dónde encajamos y qué nos falta para certificar?"
- "**Large Scale Pilots** (POTENTIAL, etc.): ¿en cuáles estamos, qué se espera, quién es el interlocutor?"

## Bloque 4 (12 min) — Roadmap y "mapa del tesoro" relacional  **(oro tácito — nada de corpus)**
- "¿Qué está **a medias** ahora mismo (PDI/POR, AS de presentación, QEAA/PuB-EAA, status lists) y cuál es
  el siguiente paso real de cada uno?"
- "¿Qué **viene** en los próximos meses que nos obligue a movernos (nuevas versiones, nuevas fechas)?"
- "**Contactos clave** — abre tu agenda/correo: personas de **CE/EC**, **FNMT**, **CORPME**, otros equipos
  y Estados miembros; **listas de correo, foros, Slacks/grupos** donde se cuece la interop; quién responde
  de verdad a qué. (Esto es lo que no podremos reconstruir.)"
- "Si mañana entra alguien nuevo al equipo, ¿cuáles son las **3 cosas** que tiene que saber y **nadie** ha
  escrito?"

## Cierre (5 min) — Las transversales
1. "¿Qué parte de presentación/interop/legal crees que **el equipo entiende peor**?"
2. "¿Dónde la **norma es ambigua** y qué criterio aplicamos?"
3. "Si viene un auditor de conformidad, ¿por dónde nos **cogería** aquí?"
4. "¿Qué te vas a llevar en la cabeza que **deberíamos haber escrito** y no está en ningún sitio?"

## Después (tú, 15 min)
- Vuelca a `30-interno/sesion-YYYYMMDD-presentacion-interop.md`. **Los contactos, a una ficha propia**
  (`30-interno/contactos-foros.md`) — es lo más perecedero.
- Contrasta lo **normativo** con el corpus (`04-protocolos/`, `05-confianza-pki/`, tracker); lo **tácito**
  (interop/contactos) no se contrasta: se registra tal cual.
- Marca los Bloques C/D del [temario](temario-prioritario.md). Convierte en ADRs las decisiones. Commit + push.

## Checklist de cierre
- [ ] Flujo de presentación documentado (OID4VP/18013-7, DCQL, qué verifica cada lado).
- [ ] Estado de AS de presentación y PDI/POR claro.
- [ ] Mapa legal de aplicabilidad + fechas clave que nos aprietan.
- [ ] Interop/conformance: test suites e implementaciones de referencia que usamos, con criterio.
- [ ] **Contactos y foros capturados en ficha propia** (lo irrecuperable).
- [ ] Las "3 cosas que nadie ha escrito".

## Contraste previo con la normativa y con lo tácito (2026-11-15)

Mismo método que en las sesiones 1 y 2, **con una diferencia importante**: aquí **solo los bloques 1 y 2
tienen norma** contra la que contrastar. Los bloques 3 y 4 (interop, conformance, contactos, roadmap) son
**tácitos**: el corpus no tiene nada que decir, así que la respuesta del compañero es el entregable y no se
"valida", se captura.

### Respuestas que la norma ya da (bloques 1 y 2)

- **Perfil de presentación:** OpenID4VP 1.0 + **ETSI TS 119 472-2** (presentación EUDI) y, para online,
  **ISO/IEC TS 18013-7**. HAIP perfila OID4VP. Ver `04-protocolos/openid4vp.md`, `etsi-119-472-2-presentacion.md`.
- **Qué verifica la wallet sobre el verifier:** cadena del **WRPAC** hasta un ancla de CA reconocida,
  revocación, que el RP esté en un Registrar reconocido, y **over-asking** comparando lo pedido con el
  **WRPRC** (2026/1731 anexo XII, WRP-VALIDATION / WRP-OVERASKING). Ver sesión 1.
- **DCQL:** definido en **OpenID4VP 1.0 Final §6** (`dcql.md`); es el mecanismo de consulta de credenciales.
- **LoA alto:** se predica de la **cartera y el PID** (2024/2979 arts. 4.3 y 5.1), no de los roles.
- **Fechas clave (del tracker):** 2026/1731 aplica desde **15-jul-2026** (fija el stack moderno);
  2025/848 (registro de RP) aplica desde **24-dic-2026**; la validación obligatoria del WRPRC por la
  cartera llega el **11-8-2028** (2024/2982 modificado por 2026/1731). Confirmar la que más apriete contra
  `_tracker-eur-lex.md`.
- **Reconocimiento transfronterizo:** principio de eIDAS (Reg. 2024/1183); el detalle operativo (cómo se
  resuelve la confianza entre Estados) se ancla en las Trusted Lists / LoTE (ver sesión 1).
- **Presentación durante la emisión (PDI/POR):** patrón en el que, para emitir, el emisor **presenta** un
  PID; encaja con el flujo de presentación del bloque 1. Estado del proyecto: ver memoria (AS de
  presentación pendiente).

### Lo que es tácito (bloques 3 y 4) — no hay corpus

- **No** tenemos en el corpus: a qué eventos de interop nos presentamos, qué test suites usamos en la
  práctica, en qué Large Scale Pilots estamos, ni los **contactos**. Nada de esto está en las normas ni en
  las fichas. Es exactamente el conocimiento **irrecuperable** si el compañero se va sin contarlo → máxima
  prioridad de captura, y va a `30-interno/` (capa interna, no se publica a externos).

### Enlace con el estado del código / proyecto

- **Presentación:** el `inbox-oid4vp-v10` (verifier) firma la petición con el WRPAC y lleva el WRPRC en
  `verifier_info` (ver tablas de la [sesión 1](sesion-01-modelo-confianza.md), fila "Certificados, parte
  usuaria"). El **AS de presentación** y los mocks de trust-chain están pendientes (memoria PDI/CEBSI).
- **Verificación mdoc:** recuerda los defectos conocidos de `verifier-mdoc` (revocación X.509 de la ruta y
  ancla del firmante de la lista de estado) — relevantes en presentación.
- Las citas de código son las de la sesión 1 (workspace `eudi-workspace`); no se reverificaron aquí.

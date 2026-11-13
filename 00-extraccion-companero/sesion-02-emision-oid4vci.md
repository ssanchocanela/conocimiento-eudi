---
tema: Sesión 2 de extracción — Emisión de credenciales con OpenID4VCI (conceptual)
estado: borrador
fuente: proyecto
actualizado: 2026-11-13
responsable: (tú)
tags: [extraccion, sesion, openid4vci, emision, pid, qeaa, grants, proof, conceptual]
capa: interno
---

# Sesión 2 — Emisión de credenciales con OpenID4VCI (≈60 min)

Segunda sesión. **Nivel conceptual/normativo, NO debugging de FNMT/EUDIPLO.** **Bloque B** del
[temario](temario-prioritario.md). Requisito previo: la [sesión 1](sesion-01-modelo-confianza.md)
(confianza y roles), porque la emisión se apoya en ella. El objetivo es extraer cómo entiende el
compañero **el acto de emitir una credencial**: el protocolo, por qué cada paso, qué fija la norma y
dónde hay margen. Lo específico del proyecto (los 401, el cliente OAuth, el contenido mdoc concreto)
ya está en los `HANDOFF-*`; lo que se va con él es su criterio para interpretar OpenID4VCI y las TS.

> Doble valor: sus respuestas se **contrastan contra el corpus** (`10-normas/04-protocolos/`,
> `03-formatos/`, `etsi-119-472-3-emision.md`). Si difieren, o él sabe algo que la norma no dice (oro)
> o hay un error que corregir. Método: conversación con pizarra; que razone en voz alta. Puede apoyarse
> en un diagrama de secuencia, pero no hace falta mirar código.

## Antes (tú, 5 min)
- Ten el corpus a mano: `openid4vci.md`, `haip.md`, `etsi-119-472-3-emision.md`,
  `03-formatos/` (mdoc, SD-JWT VC), y de confianza la WIA/KA de la [sesión 1](sesion-01-modelo-confianza.md).
- Volcado luego a `30-interno/emision-openid4vci.md`.
- Lee antes el [contraste previo](#contraste-previo-con-la-normativa-y-con-lo-desarrollado-2026-11-13), al
  final: da las respuestas que la norma ya fija a cada bloque y enlaza con los huecos de emisión que ya
  salieron en la sesión 1.

## Bloque 1 (12 min) — Anatomía de una emisión
- "Recorre una emisión **de principio a fin** y dime **qué consigue cada paso**: credential offer →
  autorización/token → (nonce) → credential endpoint. ¿Qué actor habla con quién y qué prueba cada quién?"
- "¿Qué es y qué **no** es el **credential offer**? ¿Va firmado? Si no, ¿de dónde sale la confianza en
  que esa oferta viene de un emisor legítimo?"
- "¿Qué papel juegan los **metadatos del Credential Issuer** y su `.well-known`? ¿Qué parte va **firmada**
  y con qué (signed metadata), y qué se publica ahí (credential configurations, endpoints)?"

## Bloque 2 (12 min) — Grants: pre-auth vs authorization code
Pregunta central: **"¿Cuándo usa un emisor `pre-authorized_code` y cuándo `authorization_code`, y qué
le obliga a soportar la norma?"** Desglósalo:
- "Diferencia conceptual entre los dos grants: ¿qué asume cada uno sobre **cómo se autenticó** ya al
  usuario y sobre **dónde** ocurre esa autenticación?"
- "¿Tiene un PID Provider que soportar **los dos** flujos, o le basta con uno? ¿Y la wallet?"
- "Si el PID se emite **pre-auth-only**, ¿eso riñe con el **nivel de garantía alto**? ¿Dónde se sostiene
  entonces el LoA alto si no hay un flujo de autorización interactivo en la emisión?"
- "`tx_code` (PIN de la oferta), `authorization_details` vs `scope`: ¿para qué sirven y cuándo aparecen?"

## Bloque 3 (12 min) — Pruebas y vínculo con el dispositivo
- "En la emisión viajan **dos atestaciones de la wallet**: la **WIA** y la **Key Attestation**. ¿En qué
  **endpoint** entra cada una (PAR/token vs credential request) y **qué demuestra** cada una?"
- "El **proof of possession** de la clave del titular: ¿qué **tipos de proof** admite OpenID4VCI (`jwt`,
  `attestation`…) y cuáles **exige** la norma EUDI al emisor? ¿Qué pinta el **nonce** (`c_nonce` /
  nonce endpoint) aquí?"
- "**Device binding / holder binding**: ¿cuándo es obligatorio ligar la credencial a una clave en un
  **WSCD**, y cómo se prueba? ¿Qué cambia entre PID (siempre ligado) y una EAA no vinculada a dispositivo?"

## Bloque 4 (12 min) — Contenido y formato de la credencial
- "**mdoc (ISO 18013-5) vs SD-JWT VC**: ¿qué decide usar uno u otro para una credencial dada, y qué
  cambia en namespaces/claims, selective disclosure y firma?"
- "¿De dónde sale el **contenido** de una credencial (los claims) y cómo se **gobierna**? ¿Qué papel juega
  el **rulebook** del tipo (PID, mDL) y la `credential_configuration` del emisor?"
- "¿Qué distingue, en **contenido y firma**, un **PID** de una **QEAA** y de una **PuB-EAA**? (qué marca el
  tipo cualificado / de organismo público en la propia credencial: `category`, QcType, certificado)."
- "Cada credencial, ¿se firma con **su** certificado/clave o con uno común? ¿Por qué importa el
  `key_reference` por configuración de credencial?"

## Bloque 5 (10 min) — Variantes y ciclo de vida de lo emitido
- "**Batch issuance** y **deferred issuance**: ¿cuándo se emiten varias copias de golpe y cuándo se
  difiere la entrega? ¿Qué problema resuelve cada uno?"
- "**Re-emisión / refresh**: cuando una credencial caduca o la clave rota, ¿se re-emite, se renueva con un
  `refresh_token`…? ¿Hay que repetir toda la verificación de confianza?"
- "**Estado y revocación de lo emitido**: ¿cómo se publica el estado (Token Status List) y cómo se liga a
  la revocación de la wallet/WUA? (enlaza con el bloque 5 de la sesión 1)."
- "Cuando algo falla en emisión, ¿qué errores OAuth/OID4VCI son **esperables** (`invalid_request`,
  `invalid_proof`, `invalid_credential_request`) y qué suele estar detrás de cada uno?"

## Cierre (5 min) — Las transversales
1. "¿Qué parte del protocolo de emisión crees que **el equipo entiende peor**?"
2. "¿Dónde **OpenID4VCI o las TS dejan margen** y qué criterio aplicamos nosotros?"
3. "Si viene un auditor de conformidad, ¿por dónde nos **cogería** en emisión?"
4. (Opcional) "Y aterrizando: ¿en qué de esto **nuestra implementación se desvía** del marco y por qué?"
   → enlaza con los pendientes técnicos; no lo agotes aquí.

## Después (tú, 15 min)
- Vuelca a `30-interno/sesion-YYYYMMDD-emision.md`.
- **Contrasta cada respuesta con el corpus** y anota: (a) lo que confirma, (b) lo que añade (→ ficha o
  nota), (c) lo que contradice (→ revisar norma o criterio). Lleva lo bueno a
  `04-protocolos/openid4vci.md` / `haip.md` / `etsi-119-472-3-emision.md` (sección "Qué hacemos nosotros").
- Marca el Bloque B del [temario](temario-prioritario.md). Commit + push.

## Checklist de cierre
- [ ] Flujo de emisión explicado end-to-end (qué consigue cada paso, quién prueba qué).
- [ ] Resuelto: regla de grants (al menos uno el provider, ambos la wallet) y pre-auth-only vs LoA alto.
- [ ] WIA vs KA: en qué endpoint entra cada una y qué demuestra; proof types exigidos.
- [ ] Criterio mdoc vs SD-JWT VC y qué marca el tipo cualificado / de organismo público en la credencial.
- [ ] Estado y revocación de lo emitido, ligado a la revocación de la WUA (sesión 1).

## Contraste previo con la normativa y con lo desarrollado (2026-11-13)

Mismo método que en la [sesión 1](sesion-01-modelo-confianza.md): se repasa el guion contra el corpus
(`10-normas/04-protocolos/` y `03-formatos/`) y contra lo que ya sabemos del estado del código. Las
preguntas de los bloques se dejan como están; aquí van las respuestas que la norma ya da y el enlace con
los huecos de emisión. El guion es coherente con la normativa; no hay correcciones de fondo que hacer.

### Respuestas que la norma ya da

Para contrastar con lo que diga el compañero. Si difiere, o sabe algo que la norma no dice o hay un error.

- **Grants (la pregunta clave del Bloque 2).** El PID/EAA Provider debe soportar **al menos un** grant
  —`authorization_code` **o** `pre-authorized_code`— no los dos (TS 119 472-3, GEN-REQ-4.1-04). La
  **wallet** debe soportar **ambos** (GEN-REQ-4.1-03). HAIP (cl. 4) pide `authorization_code` a los
  emisores en su perfil general, pero para el ecosistema EUDI **la TS EUDI prevalece** (incorporada por
  2026/1731 a 2024/2982). **Pre-auth-only es conforme**: 2026/1731 anula GEN-REQ-4.1-05, que antes
  descartaba pre-auth para emisión presencial / LoA alto. → No hay "gap" de grants. (Ver
  `etsi-119-472-3-emision.md` y la lección en la memoria del proyecto.)
- **El credential offer no va firmado.** Es JSON; la confianza no sale de la oferta sino de los
  **metadatos firmados** del emisor (signed metadata). El esquema de la oferta es `eu-eaa-offer://`
  (TS 119 472-3, GEN-REQ-4.1-06).
- **Firma de metadatos y certificados del emisor.** Los metadatos del Credential Issuer van firmados con
  el **WRPAC** del emisor (ISS-MDATA-4.2.1-01 y -02); el **WRPRC** del emisor va en `issuer_info`,
  obligatorio por 2026/1731 anexo XI (ISS-MDATA-REG_CERT-4.2.3-04). El access cert **no viaja en la
  oferta**.
- **Dónde entra cada atestación de la wallet.** La **WIA** va al PAR y al token; la **KA**, a la petición
  de credencial (2026/1731 anexo III, TR-WIA-3 y TR_KA-3). El emisor **no se autentica** en esos
  endpoints: lo hace con sus metadatos firmados.
- **Qué comprueba el emisor de la WIA y la KA.** Firma con el certificado del `x5c`, cadena hasta un ancla
  de la **lista de proveedores de cartera**, caducidad y prueba de posesión (anexo III, TR-WIA-4 y 4.1–4.3;
  TR_KA-5 a TR_KA-7).
- **Proof types.** La norma exige admitir la prueba **`jwt`** y la **`attestation`** para la KA (anexo III,
  TR_KA-4). Soportar solo `jwt` es incompleto.
- **Vínculo con el dispositivo.** El **PID** se liga siempre a una clave de una KA que mencione un **WSCD**
  (TR_KA-8). Una EAA no vinculada a dispositivo no usa KA (TR_KA-1.1).
- **Formato y tipo en la propia credencial.** La credencial debe indicar que es **cualificada** (QEAA) o
  **de organismo público** (PuB-EAA) e identificar a su sujeto (TS 119 472-1, QEAA-5.2.2.2-01,
  PuB-EAA-5.2.2.3-01). En SD-JWT VC el `typ` moderno es **`dc+sd-jwt`** (draft-26); en mdoc, ISO 18013-5.
- **Cabecera de firma por tipo.** QEAA/PuB-EAA llevan `x5u` y la huella del certificado en la cabecera
  protegida (TS 119 472-1, QEAA-5.6.2-02 / PuB-EAA-5.6.3-02; en mdoc, -6.6.2-02 / -6.6.3-02).
- **Estado de lo emitido.** El estado de PID/QEAA/PuB-EAA **solo admite «revocado»** y la revocación es
  irreversible (2026/1731 anexo IV, EAA-4.2.11.1-06). Se publica con **Token Status List**. Si se revoca
  la **WUA**, el PID se revoca obligatoriamente (2024/2977 art. 5.4.b); para las EAA el reglamento no lo
  exige (ARF 6.6.2.5).

### Enlace con el estado del código (de la sesión 1)

El contraste fino requisito-a-requisito de emisión ya está en las tablas de la
[sesión 1](sesion-01-modelo-confianza.md) («Cartera: qué hay hoy en el código»). Los puntos de **emisión**
que quedaron en «Parcial» o «No» y que esta sesión debería aterrizar:

- **Flujo del PID de AEAD:** la WIA se valida, pero entra por `/authorize-challenge`, **no por PAR** → hoy
  ese PID no se obtiene con **ninguno** de los dos flujos de OpenID4VCI que exige la norma
  (GEN-REQ-4.1-04). Es el hueco de conformidad más claro de emisión.
- **Proof `attestation`:** el emisor solo admite la prueba **`jwt`** para la KA; falta `attestation`.
- **WSCD:** aún no hay dispositivo cualificado; el binding está en desarrollo.
- **Firma por tipo (QEAA/PuB-EAA):** nada comprueba que el certificado sea **cualificado** ni aplica reglas
  por tipo (`category`, QcType); hoy ni se emiten ni se verifican con las reglas de su tipo.
- **Cadena `x5c`:** se acepta desordenada (RFC 7515 §4.1.6 pide el firmante primero y cada cert
  certificando al anterior).

### No comprobado / dependencias de proyecto

- Los **detalles de FNMT/EUDIPLO** (alta del cliente OAuth, `permitAll` del gateway, el contenido mdoc
  concreto como CLOB, los gotchas del motor: `/api`, `tenant_id`, `synchronize`, `ddl-validate`) son
  **estado de nuestro despliegue**, no normativa: viven en los `HANDOFF-*` y en
  [[eudiplo-engine-gotchas]], y son material para una sesión técnica de debugging aparte, no para este
  guion conceptual. Tráelos solo como **ejemplo** si ayudan a ilustrar un concepto.
- Las citas de código y de despliegue son las de la sesión 1 (workspace `eudi-workspace`), no se han
  revisado de nuevo para esta sesión.
- No se ha repasado deferred/batch issuance contra el detalle de OpenID4VCI 1.0 Final en esta pasada; las
  respuestas de arriba cubren grants, pruebas, firma y estado, no el detalle de esas dos variantes.

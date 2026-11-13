---
tema: Sesión 1 de extracción — Modelo de confianza, roles y ciclo de vida (conceptual)
estado: borrador
fuente: proyecto
actualizado: 2026-11-12
responsable: (tú)
tags: [extraccion, sesion, trust, roles, rpac, rprc, qtsp, revocacion, conceptual]
capa: interno
---

# Sesión 1 — Modelo de confianza, roles y ciclo de vida de la EUDI Wallet (≈60 min)

Primera sesión. **Nivel conceptual/normativo, NO debugging de CEBSI.** El objetivo es extraer cómo
entiende el compañero la **arquitectura de confianza del marco EUDI** (roles, obligaciones, qué se
verifica, qué pasa cuando algo se compromete). Lo específico del proyecto (CEBSI/FNMT) ya está en los
HANDOFF; lo que se va con él es su criterio experto para interpretar las normas.

> Doble valor: sus respuestas se **contrastan contra el corpus** (`10-normas/05-confianza-pki/`,
> `02-arf/`). Si difieren, o él sabe algo que la norma no dice (oro) o hay un error que corregir.
> Método: conversación con pizarra; que razone en voz alta. No hace falta que mire código.

## Antes (tú, 5 min)
- Ten el corpus a mano para contrastar: `modelo-confianza-eudi.md`, `etsi-119-411-8-rpac.md`,
  `etsi-119-475-rp-registration.md`, `etsi-119-472-1-atestacion-general.md`, `arf-modelo-confianza.md`,
  y el tracker legal (2024/2979 Art.7, 2025/847 brechas).
- Volcado luego a `30-interno/trust-trusted-lists-registros-rp.md`.
- Lee antes el [contraste previo](#contraste-previo-con-la-normativa-y-con-lo-desarrollado-2026-11-12), al final
  de este documento: corrige siete puntos del guion, da las respuestas que la norma ya fija y dice qué hay hoy en
  el código de cada bloque.

## Bloque 1 (12 min) — Roles y quién los habilita
- "Enumérame los **roles** del ecosistema y, por cada uno, **quién lo designa/certifica**: Wallet
  Provider, PID Provider, (Q)EAA Provider, PuB-EAA Provider, Relying Party, proveedor de RPAC,
  proveedor de RPRC, Access CA, operador de trusted list, CAB, QTSP."
- "¿Qué roles **tienen que ser un QTSP** (prestador cualificado) y cuáles no? En concreto:
  **¿tiene el proveedor de RPAC que ser un QTSP?** ¿Y el de RPRC? ¿Y un PID Provider?"
- "**¿Una PuB-EAA (de organismo público) tiene que firmarse con un certificado cualificado?** ¿Qué la
  distingue de una QEAA y de una EAA no cualificada en cuanto a quién la emite y con qué certificado?"
- "¿Qué nivel de garantía (LoA) y qué régimen de supervisión/responsabilidad aplica a cada rol?"

## Bloque 2 (12 min) — Certificados y formatos
- "Diferencia **RPAC vs RPRC**: qué es cada uno, **qué formato** tiene (RPAC = certificado X.509 de
  acceso; RPRC = objeto de registro, ¿JWT/CWT?), quién lo emite, qué contiene y para qué sirve cada uno."
- "¿Qué **perfil de certificado** aplica a cada actor (issuer de PID/EAA, wallet, verifier)? ¿Qué
  cambia entre persona física y jurídica, y qué añaden los perfiles EUDI (QcStatements, OID de rol)?"
- "El **access certificate** del verifier: ¿qué garantiza y cómo lo valida la wallet? ¿Dónde encaja el
  `registration certificate` (RPRC) y el control de **over-asking** (que el RP no pida de más)?"
- "¿Cómo se expresa que un certificado/servicio es **cualificado**? (trusted list, QcStatements…)"

## Bloque 3 (10 min) — Anclas de confianza y listas
- "Mapa de **trusted lists / registros** del ecosistema: LOTL, listas nacionales de TSP, lista de
  **wallets certificadas**, lista de **wallet providers / PID providers** (notificaciones), **registros
  de relying parties**. ¿Qué publica cada una, quién la mantiene y para qué se consulta?"
- "¿De dónde saca la wallet sus **trust anchors**? ¿Cómo encadena desde un artefacto (credencial, request
  del verifier) hasta un ancla de confianza publicada?"

## Bloque 4 (14 min) — Qué se verifica en oferta y emisión (el núcleo)
Pregunta central: **"¿Qué relaciones de confianza y verificaciones se comprueban desde la wallet y
desde el provider en una oferta y en la emisión de una credencial?"** Desglósalo:
- "En la **oferta**: ¿qué comprueba la wallet sobre el emisor antes de aceptarla? (access cert del
  emisor, metadata firmada del issuer, cadena hasta el ancla…)"
- "En la **emisión**: ¿qué verifica el **provider** sobre la wallet? (Wallet Unit Attestation / WIA,
  Key Attestation, que la wallet **no esté revocada/suspendida**, binding de clave al WSCD…)."
- "¿Qué verifica la **wallet** sobre la credencial recibida? (firma del emisor, validez, status)."
- "¿Qué es **autenticación mutua** aquí y en qué puntos ocurre (PAR, token endpoint, credential endpoint)?"
- "Cuéntame el **holder/device binding**: ¿cuándo es obligatorio y cómo se prueba?"
- (Cierre del bloque) "Si tuvieras que dar una **checklist de confianza** de emisión a alguien nuevo,
  ¿cuáles son los 6-8 puntos que SIEMPRE hay que comprobar?"

## Bloque 5 (12 min) — Ciclo de vida: compromiso, cancelación y revocación
Pregunta central: **"Si se compromete un Wallet Provider y hay que cancelar su rol, ¿qué pasa?
¿Se revoca todo? ¿Qué se revoca exactamente? ¿Cómo se notifica y a quién?"** Desglósalo:
- "¿Qué se **revoca/suspende** y qué NO: las Wallet Unit Attestations, la solución entera, los PID/EAA
  ya emitidos, los certificados? ¿Se pueden seguir usando las credenciales ya en la wallet?"
- "¿Cuál es la **diferencia entre suspensión y retirada** de una wallet solution, y los **plazos**
  (p.ej. la ventana de 3 meses, notificación en 24 h)?"
- "¿**Cómo se notifica** y a quién: usuarios, relying parties, puntos de contacto únicos (SPOC), la
  Comisión? ¿Qué papel juega la **lista de wallets certificadas** (dar de baja) y CIRAS/ENISA?"
- "Mismo ejercicio para otros compromisos: **¿y si se compromete un PID Provider, o un emisor de EAA,
  o una Access CA / trusted list?** ¿Qué se revoca y cómo se propaga la pérdida de confianza?"
- "¿Cómo se **restablece** el servicio tras remediar (reemisión de WUA, nueva versión de la wallet)?"

## Cierre (5 min) — Las transversales
1. "¿Qué parte de este modelo de confianza crees que **el equipo entiende peor** y más se nos escapa?"
2. "¿Dónde la **norma es ambigua** o deja margen, y qué criterio aplicamos nosotros?"
3. "Si viene un auditor de conformidad, ¿por dónde nos **cogería** en trust/roles?"
4. (Opcional, si da tiempo) "Y aterrizando: ¿en qué de todo esto **nuestra implementación se desvía**
   del marco y por qué?" → esto enlaza con las sesiones técnicas, no lo agotes aquí.

## Después (tú, 15 min)
- Vuelca a `30-interno/sesion-YYYYMMDD-modelo-confianza.md`.
- **Contrasta cada respuesta con el corpus** y anota: (a) lo que confirma, (b) lo que añade (→ ficha
  nueva o nota), (c) lo que contradice (→ revisar norma o su criterio). Lleva lo bueno a
  `05-confianza-pki/` y a `trust-trusted-lists-registros-rp.md`.
- Marca el Bloque A del [temario](temario-prioritario.md). Commit + push.

## Checklist de cierre
- [ ] Tabla de roles ↔ quién los habilita ↔ QTSP sí/no.
- [ ] Resuelto: PuB-EAA con cert cualificado (sí/no y por qué); RPAC Provider = QTSP (sí/no).
- [ ] RPAC vs RPRC (formato, emisor, contenido, uso) claro.
- [ ] Checklist de verificaciones de confianza en oferta + emisión (6-8 puntos).
- [ ] Qué se revoca y cómo se notifica si se compromete un Wallet Provider (y otros roles).

## Contraste previo con la normativa y con lo desarrollado (2026-11-12)

Revisión del guion hecha antes de la sesión, contra la carpeta de normativa (`C:\Repositories\Normativas`) y
contra el código y el mapa del ecosistema (`eudi-workspace`). Sirve para tres cosas: corregir el guion, tener a
mano la respuesta que la norma ya da a cada pregunta, y saber en qué puntos lo que diga el compañero toca código
que ya existe.

Resultado: el guion es coherente con la normativa en lo esencial, con siete puntos imprecisos o desactualizados.
El contraste con el código tiene dos partes:

- **Cartera** (lo que este proyecto emite y verifica: WIA, KA, PID y verificación de edad). Los bloques 2 a 5
  describen cosas que hoy hacemos; lo que queda parcial está en las anclas de confianza y en la validación de la
  WIA y la KA (bloques 3 y 4).
- **QEAA y PuB-EAA.** Cartera no las emite, pero los componentes de emisión y de verificación son compartidos con
  otros proyectos que sí. Hoy esos componentes no las soportan: no se pueden emitir con las reglas de su tipo, y
  los verificadores las rechazan. Para la PuB-EAA la base de la verificación está preparada pero desactivada;
  para la QEAA no hay nada.

Las preguntas de los bloques se han dejado como estaban: las correcciones están solo en esta sección.

### Correcciones al guion

1. **«Wallet Unit Attestation / WIA» no son sinónimos (bloques 4 y 5).** La declaración de unidad de cartera (WUA)
   comprende una o varias declaraciones de instancia de cartera (WIA) y una o varias atestaciones de clave (KA):
   2026/1731, anexo III, punto 1.
2. **Faltan 2026/1731 y 2026/1730 en el «tracker legal».** Cambian tres cosas que el guion pregunta:
   - los Estados miembros ya están obligados a autorizar al menos a un proveedor de certificados de registro
     (2025/848 art. 8.1, modificado por 2026/1730: «autorizarán», antes «podrán autorizar»);
   - hay una lista nueva de proveedores de certificados de registro (2024/2980 art. 5.2 y anexo II sección 5,
     modificados por 2026/1731);
   - la cartera solo está obligada a validar el certificado de registro desde el 11-8-2028 (2024/2982 arts. 3.4
     y 8, modificados por 2026/1731).
3. **El certificado de acceso del emisor no va en la oferta (bloque 4).** Es el certificado con el que se firman
   los metadatos del emisor (TS 119 472-3, ISS-MDATA-4.2.1-01 y -02). El certificado de registro va en
   `issuer_info`, obligatorio por 2026/1731 anexo XI (ISS-MDATA-REG_CERT-4.2.3-04).
4. **El bloque 5 mezcla dos mecanismos.**
   - Lo que regula 2025/847 es la suspensión o retirada de la *solución* de cartera por el Estado miembro, no
     «cancelar el rol» del proveedor. La invalidación del proveedor en su lista solo la describe el ARF (6.2.3).
   - Faltan plazos: 24 h para aplicar las medidas tras la suspensión (art. 4.3) y 72 h para retirar una vez
     pasados los tres meses (art. 8.1).
   - Hay otras dos «24 h» distintas: el aviso del proveedor de cartera al usuario tras revocar (2024/2979
     art. 7.3) y el del proveedor de PID (2024/2977 art. 5.3).
5. **El mapa de listas del bloque 3 está incompleto.** Faltan las listas de proveedores de certificados de acceso
   y de registro, la de registradores (2024/2980 art. 5.1) y la de organismos que expiden PuB-EAA (eIDAS
   art. 45 septies.3). Tampoco distingue que la QEAA se resuelve en Trusted Lists (TS 119 612) y el resto en
   LoTE (TS 119 602): ARF 6.3.2.4.
6. **«LoA de cada rol» (bloque 1).** El nivel de seguridad se predica de la cartera y del PID (nivel alto:
   2024/2979 arts. 4.3 y 5.1), no de los roles.
7. **Nombres.** Las normas dicen WRPAC y WRPRC (TS 119 411-8, TS 119 475), no RPAC y RPRC. «Access CA» es
   término del ARF; en los reglamentos es «proveedor de certificados de acceso de partes usuarias de la cartera».

### Respuestas que la norma ya da

Para contrastar con lo que diga el compañero. Si difiere, o sabe algo que la norma no dice o hay un error.

- **PuB-EAA con certificado cualificado: sí.** Firma o sello cualificado, con un certificado cualificado que
  lleva atributos específicos (eIDAS art. 45 septies.1.b y anexo VII, letra g).
- **Proveedor de WRPAC = QTSP: no es obligatorio.** Es una autoridad de certificación autorizada por el Estado
  (2025/848 art. 7.1), con política mínima NCP; las políticas cualificadas son opcionales (TS 119 411-8,
  OVR-4.2.2-02 y cl. 5.5).
- **Proveedor de WRPRC: tampoco.** Es un prestador de servicios de confianza que puede figurar como cualificado
  o no (TS 119 475, cl. 4.4).
- **Proveedor de QEAA: sí es un QTSP.** La QEAA la expide un prestador cualificado y lleva su firma o sello
  cualificado (eIDAS art. 3.45 y anexo V, letra g). Su certificado lo expide un QTSP (TS 119 412-6, QEA-7.1-03).
- **Organismo que expide PuB-EAA: no es un QTSP, pero se le exige lo equivalente.** Tiene que alcanzar un nivel
  de fiabilidad equivalente al de un QTSP y el Estado lo notifica a la Comisión con un informe de un organismo
  de evaluación de la conformidad (eIDAS art. 45 septies.2 y .3). Su certificado cualificado lleva el `QcPSB`,
  con la ley que lo habilita, la fuente auténtica y el país (TS 119 412-6, PSB-8.3-01 a -04).
- **Dónde se ancla la confianza de cada una:** la QEAA, en las Trusted Lists nacionales (ARF, OIA_13); la
  PuB-EAA, en la LoTE de organismos PuB-EAA, que sí lleva estado de servicio, `notified` o `withdrawn`
  (ARF, OIA_14; TS 119 602, perfil de la lista PuB-EAA).
- **PID Provider:** no se ha encontrado exigencia de que sea QTSP. Su certificado lleva el QcType
  `id-etsi-qct-pid` (TS 119 412-6, PID-4.5-01).
- **Formato del WRPRC:** JWT o CWT firmado, con `typ` `rc-wrp+jwt` o `rc-wrp+cwt` (TS 119 475, GEN-5.2.1-01).
  El WRPAC es un certificado X.509.
- **Wallet Provider:** no recibe certificado de acceso ni de registro; se notifica y sus anclas van a la lista
  de proveedores de cartera (ARF 6.2.2).
- **Emisores:** el proveedor de PID y el de EAA se registran como partes usuarias y reciben certificado de
  acceso y de registro (2025/848, anexo I, punto 12; ARF 6.3.2.3).
- **Autenticación en la emisión:** la WIA va al PAR y al token; la KA, a la petición de credencial (2026/1731,
  anexo III, TR-WIA-3 y TR_KA-3). El emisor no se autentica en esos endpoints, sino con los metadatos firmados.
- **Qué comprueba el emisor de la WIA y la KA:** la firma con el certificado del `x5c`, que ese certificado
  llegue a un ancla de la lista de proveedores de cartera, la caducidad y la prueba de posesión (anexo III,
  TR-WIA-4 y 4.1 a 4.3; TR_KA-5 a TR_KA-7).
- **Vínculo con el dispositivo:** el PID se liga siempre a una clave de una KA que mencione un WSCD (TR_KA-8).
  En una EAA no vinculada a dispositivo no se usa KA (TR_KA-1.1).
- **Si se revoca la WUA:** el PID se revoca obligatoriamente (2024/2977 art. 5.4.b). Para las EAA no lo exige
  el reglamento (ARF 6.6.2.5).
- **Suspensión y retirada de la solución de cartera:**
  - en la suspensión no se proporcionan ni activan unidades, y revocar las WUA se evalúa (2025/847 arts. 4.1
    y 4.2);
  - en la retirada, revocarlas es obligatorio e irreversible (art. 8.2);
  - se informa en 24 h a usuarios, partes usuarias registradas, puntos de contacto únicos y Comisión (arts. 5.1
    y 9.1); a estos dos últimos, por CIRAS (art. 10);
  - no existe un estado «suspendido» de la unidad de cartera ni de sus declaraciones. La suspensión es de la
    solución: se deja de proporcionar y activar unidades y, si se decide, se revocan las WUA. El ARF lo recoge
    igual: revocar la unidad es opcional en la suspensión y obligatorio en la retirada (6.5.4.2). En el PID, la
    QEAA y la PuB-EAA el estado solo admite «revocado» (2026/1731, anexo IV, EAA-4.2.11.1-06).
- **Restablecimiento:** nueva versión de la solución o nuevas WUA a las unidades que cumplan (2025/847 art. 6).
- **Pérdida de confianza de un proveedor:** en la LoTE de proveedores de PID no hay estado de servicio; al
  proveedor se le quita de la lista (TS 119 602, tabla D.3). Si se suspende o cancela el registro de un emisor,
  se revocan sus certificados de acceso y el proveedor revoca lo emitido (ARF 6.3.3).
- **Over-asking:** la cartera compara lo pedido con lo registrado en el WRPRC y avisa al usuario si la
  validación falla (2026/1731, anexo XII, WRP-VALIDATION-01 y -02, WRP-OVERASKING-01).

### Cartera: qué hay hoy en el código y si cumple

«Sí» significa que no se ha visto ninguna divergencia en lo revisado ni hay un defecto conocido y pendiente sobre
ese punto. No es una auditoría requisito a requisito. Los datos de despliegue salen de
[`mapa/despliegue.md`](../mapa/despliegue.md).

| Bloque | Qué tenemos hoy | ¿Se cumple completamente? | Dónde |
| --- | --- | --- | --- |
| 1. Roles | Somos Wallet Provider, PID Provider (AEAD y FNMT), EAA Provider (verificación de edad) y parte usuaria. No emitimos QEAA ni PuB-EAA, y el verifier tiene desactivados esos roles | **No aplica** a Cartera. Para QEAA y PuB-EAA, ver la tabla siguiente | verifier, `etsi-lote-provider-profiles.yaml:297-308` |
| 2. Certificados, parte usuaria | La petición OpenID4VP se firma con el WRPAC (`x5c`, `client_id` `x509_hash`) y lleva el WRPRC en `verifier_info` | **Sí** (TS 119 472-2, OIDFVP-HAIP-COMMON-REQ-RO-13 y RO-22). El WRPRC llega por configuración | inbox-oid4vp-v10, `SignServiceKeystore.java:79-120` y `OpenID4VPService.java:86-179`; `despliegue.md:100-101` |
| 2. Certificados, emisor | Metadatos firmados con el WRPAC y WRPRC en `issuer_info` | **Sí** (TS 119 472-3, ISS-MDATA-4.2.1-01 y -02), en los dos despliegues del PID. Al proveedor de EAA no le aplica: solo emite la verificación de edad (AV), que queda fuera del marco de la EUDI Wallet | issuance-issuer, `IssuerMetadataController.java:179-192` y `WellKnownService.java:391-433`; `despliegue.md:131-134` |
| 2. Perfil de certificado | Se comprueba el QcType de PID y de Wallet Provider, keyUsage, SKI y AIA | **Sí, en lo que nos toca.** La obligación es de la CA externa (TS 119 412-6); nosotros solo lo comprobamos. No se mira el valor del EKU | trust, `EudiX509ProfileValidator.java:42-112` |
| 3. Anclas | LoTE de PID Providers y de Wallet Providers. La Trusted List y la LOTL solo anclan la firma de la LoTE. No se consumen listas de WRPAC ni de WRPRC: las usa la cartera, no el backend | **Parcial.** La LoTE de PID y de Wallet está completa, pero hay tres defectos conocidos y pendientes de corregir: se acepta una cadena `x5c` desordenada (RFC 7515 §4.1.6); y en verifier-mdoc, la comprobación de revocación X.509 de la ruta tiene un fallo y el ancla del firmante de la lista de estado no es la que pide la norma (2026/1731 anexo IV, EAA-6.2.10.1-05) | trust, `LoteProfileValidator.java:62-145` |
| 4. Emisión: WIA | Firma contra la LoTE de proveedores de cartera, caducidad, PoP y estado | **Parcial.** La validación cumple TR-WIA-4 y 4.1 a 4.3 en los tres servidores de autorización. En AEAD la WIA entra por `/authorize-challenge`, no por PAR: el PID de AEAD no usa ninguno de los dos flujos de OpenID4VCI que exige la norma (TS 119 472-3, GEN-REQ-4.1-04). Es un defecto conocido y pendiente de corregir | authorization-server-pid, `AuthorizationServerConfig.java:254-286`; verifier, `WalletAttestationTrustValidationService.java:31-110` |
| 4. Emisión: KA | Se valida en la petición de credencial con su estado, y el PID se liga a `attested_keys` | **Parcial.** Solo se admite la prueba `jwt`, no `attestation`, que la norma también exige (TR_KA-4). Aún no hay WSCD (TR_KA-8, transitorio). Los dos puntos son conocidos y están pendientes | issuance-issuer, `ImprovedIssuanceService.java:792-801` y `:1033-1058`; `despliegue.md:205-228` |
| 4. Oferta | JSON sin firma; la autenticación va por los metadatos | **Sí**, en lo que pregunta el guion. El esquema `eu-eaa-offer://` (TS 119 472-3, GEN-REQ-4.1-06) está sin comprobar | issuance-issuer, `CredentialOfferService.java:142-146` |
| 5. Revocación de la cartera | A petición del usuario (app y portal) o de un administrador con una lista explícita de carteras. Marca WIA y KA en una Token Status List, de forma irreversible | **Sí.** Cumple la revocación a petición del usuario y la publicación del estado (eIDAS art. 5 bis.9; 2024/2979 arts. 6.3.c y 7.4). La norma no pide un estado «suspendido»: si se suspende o se retira la solución, lo que se hace es revocar, y para eso está el lote del administrador. Sin comprobar: la revocación por fallecimiento (eIDAS art. 5 bis.9.c) | wallet-provider-back, `RevocationBatchProcessor.java:181`; wallet-provider-database-model, `WalletStatusEnum.java:3-24` |
| 5. Propagación al PID | Cada 24 h se comprueban las WIA y KA; si están revocadas, se revoca el PID | **Sí** (2024/2977 art. 5.4.b; 2026/1731 anexo III, LC_GEN-4) | checker e issuance-issuer; `despliegue.md:195-199` |
| 5. Aviso al usuario en 24 h | Aviso de la revocación del PID (activo en el despliegue de FNMT) y de la revocación de la cartera | **Sí**, con el desarrollo que se está terminando (2024/2977 art. 5.3; 2024/2979 art. 7.3) | `despliegue.md:113-114` |
| 5. Verificación de edad | No tiene revocación | **No aplica.** La verificación de edad (AV) queda fuera del marco de la EUDI Wallet; además, el ARF no exige a los proveedores de EAA la revocación ligada a la cartera (6.6.2.5) | `despliegue.md:75` |

Tres de los «Sí» dependen del despliegue y no solo del código: el WRPAC y el WRPRC de la parte usuaria, la firma
de los metadatos del emisor en los despliegues del PID (`despliegue.md:131-134`), y que la WIA y DPoP estén
configurados como obligatorios en los tres servidores de autorización (`despliegue.md:34-37`).

### QEAA y PuB-EAA: qué hay que asegurar y si se cumple

Lo que el modelo de confianza exige de más para estos dos tipos, y si los componentes compartidos lo cumplen
hoy. Aquí no hay «Parcial»: lo que no se cumple del todo va como «No». Lo que no depende del tipo de credencial
(petición de la parte usuaria con WRPAC y WRPRC, estado, vínculo con el titular) es lo de la tabla anterior.

| Bloque | Qué hay que asegurar | Qué tenemos hoy | QEAA | PuB-EAA | Dónde |
| --- | --- | --- | --- | --- | --- |
| 1 y 2. Emisión | La credencial va firmada o sellada de forma cualificada, con un certificado cualificado. En la PuB-EAA, ese certificado lleva la ley que habilita al organismo y la fuente auténtica (eIDAS anexo V g; art. 45 septies.1.b y anexo VII g; TS 119 412-6, QEA-7.1-03 y PSB-8.3-01 a -04) | El servicio de firma usa la clave de un keystore o de un HSM. Nada comprueba que el certificado sea cualificado ni que su tipo cuadre con el de la credencial: depende solo de lo que se despliegue | **No** | **No** | signer, descrito en `mapa/fichas/signer.yaml:5-9` |
| 4. Emisión | La credencial indica que es cualificada o de organismo público e identifica a su sujeto (eIDAS anexos V y VII, letras a y c; TS 119 472-1, QEAA-5.2.2.2-01, PuB-EAA-5.2.2.3-01 y PuB-EAA-4.2.6.8-01) | El sistema no sabe qué tipo de credencial emite y los servicios de firma no aplican reglas por tipo: no ponen `category`. Está diseñado, sin implementar | **No** | **No** | attestation-sd-jwt, `JwsSignService.java:64-73`; no hay `category` ni `QcType` en attestation-sd-jwt ni en attestation-mdoc |
| 2. Emisión | La cabecera protegida lleva `x5u` y la huella del certificado (eIDAS anexos V y VII, letra h; TS 119 472-1, QEAA-5.6.2-02 y PuB-EAA-5.6.3-02; en mdoc, QEAA-6.6.2-02 y PuB-EAA-6.6.3-02) | `x5c` y la huella se ponen siempre; `x5u`, solo si está configurado. No se exige por tipo | **Sí**, si se configura `x5u` | **Sí**, si se configura `x5u` | attestation-sd-jwt, `JwsSignService.java:64-73` |
| 5. Emisión | El estado solo admite «revocado» y la revocación es irreversible (2026/1731 anexo IV, EAA-4.2.11.1-06 y -06.1; eIDAS arts. 45 quinquies.4 y 45 septies.4) | La lista de estado solo permite pasar a revocado y rechaza la reactivación | **Sí** | **Sí** | cartera-digital-status-list, `StatusListService.java:195-211` |
| 4. Emisión | El emisor valida la WIA y la KA y firma sus metadatos, igual que para el PID (2026/1731 anexo III, TR-WIA-1 y TR_KA-1) | Los mismos mecanismos que en Cartera | **No**: quedan los puntos parciales de la tabla anterior (WIA y KA) | **No**: los mismos | Filas «4. Emisión» de la tabla anterior |
| 3. Verificación | QEAA: la confianza sale de las Trusted Lists nacionales (ARF, OIA_13; TS 119 612) | La Trusted List solo se usa para anclar la firma de la LoTE. El rol de proveedor de QEAA está desactivado y sin fuente de confianza | **No** | — | verifier, `etsi-lote-provider-profiles.yaml:302-306` |
| 3. Verificación | PuB-EAA: la confianza sale de la LoTE de organismos PuB-EAA, con el servicio en estado `notified` y el nombre de la organización del certificado igual al de la lista (ARF, OIA_14; TS 119 602, perfil de la lista PuB-EAA) | El rol y sus tipos de servicio están declarados, pero desactivados. El flujo genérico de confianza está probado; faltan el rechazo de servicios `withdrawn` y la coincidencia estricta del nombre | — | **No** | verifier, `etsi-lote-provider-profiles.yaml:297-301`; trust, `LoteProfileValidator.java:140-145` |
| 2. Verificación | Se valida que la firma o el sello son cualificados (eIDAS arts. 32 y 40; 2025/1945; ARF, OIA_13) | Se validan la firma criptográfica y la cadena de certificados. No hay validación de «cualificado» en trust, verifier ni verifier-mdoc | **No** | **No** | Sin código |
| 2. Verificación | Se comprueba el perfil del certificado del emisor: expedido por un QTSP en la QEAA; `QcPSB` en la PuB-EAA (TS 119 412-6, cláusulas 7 y 8) | El perfil X.509 de esos roles no existe: la configuración solo admite desactivarlo | **No** | **No** | verifier, `TrustedListValidationProperties.java:104-122` |

En la práctica, hoy verifier y verifier-mdoc rechazan cualquier QEAA o PuB-EAA que se les presente: solo aceptan
credenciales de un perfil habilitado, y los de esos dos tipos están desactivados (verifier,
`EudiCredentialProfileResolver.java:75-76`).

Las dos obligaciones de la primera fila son del emisor y de su prestador de certificados: el sistema puede
cumplirlas si se despliega un certificado cualificado en un dispositivo cualificado, pero no lo asegura. No se
han revisado los despliegues de los otros proyectos.

### Dónde chocará la sesión con el estado actual

Son los puntos que quedan en «Parcial» o en «No» en las dos tablas, todos ya conocidos. Conviene llevarlos a la
pregunta 4 del cierre («¿en qué se desvía nuestra implementación?»).

- **QEAA y PuB-EAA, emisión (bloques 1, 2 y 4):** no se pueden emitir con las reglas de su tipo, y nada
  comprueba que el certificado sea cualificado.
- **QEAA y PuB-EAA, verificación (bloques 2 y 3):** los verificadores las rechazan. Para la PuB-EAA falta
  activar y completar su perfil; para la QEAA falta todo, empezando por la confianza en Trusted Lists.

- **Flujo de emisión del PID de AEAD (bloque 4):** la WIA se valida, pero entra por `/authorize-challenge` y no
  por PAR. Hoy ese PID no se obtiene con ninguno de los dos flujos de OpenID4VCI que exige la norma.
- **Prueba `attestation` (bloque 4):** el emisor solo admite la prueba `jwt` para la KA; la norma exige admitir
  las dos.
- **«Binding al WSCD» (bloque 4):** aún no hay WSCD; está en desarrollo (`despliegue.md:205-228`).
- **Cadena `x5c` (bloque 3):** se acepta desordenada, y la norma pide que el primer certificado sea el del
  firmante y cada uno certifique al anterior. Está detectado y se corregirá.
- **Validación de mdoc (bloque 3):** en verifier-mdoc están pendientes un fallo en la revocación X.509 de la
  ruta y el ancla del firmante de la lista de estado.

Dos cosas que pueden parecer un choque y no lo son:

- **Suspensión:** que la cartera no tenga un estado «suspendido» es coherente con la norma, que solo prevé
  revocar (ver «Respuestas que la norma ya da»).
- **CIRAS y puntos de contacto únicos:** son obligación del Estado miembro (2025/847 art. 10); no hay código,
  como es de esperar.

### No comprobado

- El corpus que cita este guion (`10-normas/`, `30-interno/`, `temario-prioritario.md`) no está en
  `eudi-workspace`: el contraste es contra `C:\Repositories\Normativas`, no contra esas fichas.
- El inventario de código se hizo por exploración; solo se verificaron directamente seis de sus citas.
- No se han leído eIDAS art. 5 bis ni la tabla de proveedores de cartera de TS 119 602 (solo las de PID y
  PuB-EAA).
- Para QEAA y PuB-EAA no se han revisado los proyectos que las emiten ni sus despliegues: la tabla habla solo de
  los componentes compartidos. Tampoco se han leído los anexos de 2025/1945 ni TS 119 615 (cómo se determina
  que una QEAA es cualificada).

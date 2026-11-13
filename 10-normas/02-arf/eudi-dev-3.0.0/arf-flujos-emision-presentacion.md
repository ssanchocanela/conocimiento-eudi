---
tema: ARF v3.0.0 — Flujos de emisión y presentación (Secciones 4, 5 y 6.6)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Main Document §4.4, §5.7-5.8, §6.6 (eudi.dev/3.0.0)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, flujos, openid4vci, openid4vp, mdoc, iso18013-5, iso18013-7, haip, device-binding, presentacion, emision]
capa: curado             # interno | curado
id: arf-flujos-emision-presentacion
node_type: Proceso
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-modelo-confianza }
  - { tipo: referencia, destino: arf-roles-ecosistema }
  - { tipo: referencia, destino: arf-main-document }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: dcql }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: iso-18013-7-presentacion-online }
  - { tipo: referencia, destino: sd-jwt-vc }
---

# ARF v3.0.0 — Flujos de emisión y presentación (Secciones 4, 5 y 6.6)

## En una frase
Cómo entran las credenciales en la wallet (emisión vía OpenID4VCI) y cómo salen (presentación: remota con OpenID4VP, proximidad con ISO/IEC 18013-5, remota-mdoc con ISO/IEC 18013-7), incluyendo las comprobaciones de confianza que hace cada parte en cada paso.

## Contexto / dónde encaja
- Integra los flujos descritos en §4.4 (arquitectura), §5.7-5.8 (protocolos) y §6.6 (confianza por ciclo de vida de la credencial). Modelo de confianza completo en [[arf-modelo-confianza]]; roles en [[arf-roles-ecosistema]]; resumen en [[arf-main-document]].
- Protocolos de referencia: [[openid4vci]], [[openid4vp]], [[dcql]], [[iso-18013-5-mdoc-mdl]], [[iso-18013-7-presentacion-online]], [[sd-jwt-vc]].

## Cómo funciona (lo real, no la teoría)

### Interfaces y protocolos (§4.3.3, §5.7-5.8)
- **Emisión** (PID Issuance Interface / Attestation Issuance Interface): **OpenID4VCI**, acotado por el perfil **HAIP** (High Assurance Interoperability Profile).
- **Presentación remota:** **OpenID4VP** (perfil HAIP), sobre custom URI scheme o sobre la **W3C Digital Credentials API**.
- **Presentación en proximidad:** **ISO/IEC 18013-5** sobre NFC / BLE / Wi-Fi Aware; setup de conexión por QR o tag NFC.
- **Presentación remota con mdoc:** **ISO/IEC 18013-7** con la Digital Credentials API (opcionalmente custom URI scheme).
- **Formatos:** ISO/IEC 18013-5 (mdoc, CBOR — proximidad) y SD-JWT VC (JSON — remoto). Selective disclosure por hashes salteados en ambos.

### Variantes de flujo de presentación (§4.4)
- **Proximidad** (supervisada y no supervisada): ISO 18013-5.
- **Remoto mismo-dispositivo:** custom URI scheme o Digital Credentials API.
- **Remoto cross-device:** custom URI scheme o Digital Credentials API sobre túnel CTAP hybrid; aquí la **comprobación de proximidad por BLE es obligatoria** (anti-relay).

### Flujo de EMISIÓN (OpenID4VCI) — pasos y comprobaciones (§6.6.2)
1. **Inicio** en un punto de suministro: QR, tag NFC o lista de providers preconfigurada por el Wallet Provider.
2. **Wallet Unit autentica al provider:** valida el **access certificate** en la metadata del Credential Issuer (validez + autenticidad) y verifica la firma de la metadata. Si falla, avisa y detiene.
3. **Wallet Unit verifica el registration certificate** (de la misma metadata): presente y bien formado, firmado por un trust anchor del LoTE de registration-cert-providers, no caducado/revocado, identificadores de provider/servicio que coinciden con el access cert, y entitlement (PID/QEAA/PuB-EAA/EAA) + tipo de atestación que coinciden con lo esperado. *(Este check solo aplica 24 meses tras entrar en vigor el CIR 2024/2982 modificado.)*
4. **Wallet Unit envía la authorization request** con su **WIA** y normalmente una **KA**.
5. **Provider valida la Wallet Unit:** verifica firmas de WIA/KA con el trust anchor del Wallet Provider (Trusted List); opcionalmente valida propiedades del WSCA/WSCD en la KA (PID Providers pueden exigirlo; attestation providers fijan el nivel); confirma el binding de clave al contexto (la KA contiene el nonce del provider, o la Wallet Unit firma el nonce con una clave listada en la KA).
6. **Provider comprueba revocación** (info en WIA/KA). PID Providers deben re-chequear con regularidad durante la vida del PID y comprobar si el Wallet Provider está suspendido/cancelado en el LoTE.
7. **Provider autentica al usuario** cuando procede; para PID debe alcanzar **LoA Alto**.
8. **Wallet Unit verifica la credencial emitida:** que coincide con la petición y que la firma valida contra un trust anchor disponible; muestra el contenido al usuario para aprobación; si falla, la borra.
9. **Activación (solo PID):** el usuario debe activar el PID (mecanismo no prescrito por el ARF).
10. **Embedded disclosure policy:** si la metadata la incluye, la Wallet Unit la guarda localmente.
- **Device binding en emisión:** el WSCA/WSCD (o keystore) genera el par de claves; la Wallet Unit envía la pública al provider, que la incluye en la credencial.

### Flujo de PRESENTACIÓN a Relying Party (OpenID4VP / ISO 18013-5) — pasos y comprobaciones (§6.6.3)
**Precondiciones:** la RP tiene access certificates de una Access CA; la Wallet Unit tiene trust anchors del Access CA LoTE y del LoTE de registration-cert-providers.

1. **Autenticación de la petición (Wallet Unit → RP Instance):** la request lleva la cadena del access cert (sin el trust anchor) y una firma. La Wallet Unit verifica la firma con la pública del access cert, valida la cadena hasta un trust anchor del **Access CA LoTE**, y comprueba revocación (CRL/OCSP) de cada certificado. Firma inválida o cadena no confiable → detener; errores menores de formato pueden ignorarse.
2. **Registration certificate:** verifica firma, validez, estado de revocación y coincidencia de identificadores con el access cert. Con intermediary, los identificadores se cotejan contra el campo `usesIntermediary`.
3. **Alcance de atributos:** compara atributos pedidos con los registrados y avisa al usuario de los que sobran.
4. **Disclosure policy:** si la atestación tiene política embebida, la evalúa junto al registration cert y reporta el resultado.
5. **Aprobación del usuario:** se le muestra identidad de la RP, uso previsto, política de privacidad, resultado del scope check y de la policy; debe aprobar/denegar explícitamente. Solo se envían los atributos aprobados.
6. **Verificación de firma del emisor (RP Instance):** contra un trust anchor del LoTE/Trusted List (puede ser un cert de firma intermedio); opcionalmente confirma que el provider está registrado para ese tipo de atestación.
7. **Revocación:** si hay info de revocación, la RP comprueba la status list / revocation list (recomendado, no obligatorio). Sin info → análisis de riesgo.
8. **Device binding:** **obligatorio para PID y para atestaciones ISO/IEC 18013-5**, **recomendado para SD-JWT VC**. La RP pide a la Wallet Unit firmar un reto aleatorio con la clave privada ligada: "mdoc authentication" en ISO 18013-5, "key binding" en SD-JWT VC. En OpenID4VP la RP lo exige con `require_cryptographic_holder_binding`.
9. **User binding:** la RP puede confiar en la autenticación de usuario de la Wallet Unit (depende del device binding) o hacer comprobaciones extra (comparar retrato o documento).
10. **Presentaciones combinadas:** si los atributos vienen de varias atestaciones, la RP verifica que pertenecen al mismo usuario (binding por presentación, por atributo o criptográfico).

### Presentación wallet-to-wallet e intermediarios (§6.6.4-6.6.5)
- **Wallet-to-wallet:** **solo proximidad**, roles Holder/Verifier. La Wallet verificadora solo puede pedir atributos que el Holder ofreció (no puede añadir) y está **rate-limited**.
- **Intermediary:** se conecta por cuenta de otras RP; el `usesIntermediary` del registration cert cambia cómo se validan identificadores.

## Qué dice la norma vs qué hacemos nosotros
- Nuestra emisión (EUDIPLO issuer / CEBSI) debe producir credenciales con device binding correcto: clave generada en WSCA/WSCD y pública embebida (paso device binding de §6.6.2). Verificar que el firmado mdoc por credencial (ver notas internas de CEBSI) encaja con la "mdoc authentication" de presentación.
- OpenID4VCI/VP deben seguir el perfil **HAIP**; conviene validar que nuestra configuración (EUDIPLO) cumple HAIP y no solo OID4VCI/VP "a secas".
- El check del **registration certificate** (pasos de emisión y presentación) aún no es exigible (ventana de 24 meses); no bloquear por su ausencia hoy.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- En **cross-device** la comprobación de **proximidad BLE es obligatoria** (mitiga ataques de relay); no es opcional.
- Device binding es **obligatorio para PID e ISO 18013-5** pero solo **recomendado para SD-JWT VC** — fácil de pasar por alto al implementar verifiers de SD-JWT VC.
- La KA/WIA se envían **solo en emisión** (al provider), nunca a la Relying Party en presentación.
- La metadata del Credential Issuer transporta **access cert + registration cert**: si tu issuer no los sirve en la metadata, la Wallet Unit no puede autenticarlo.
- La W3C Digital Credentials API sigue siendo **Working Draft** y no está implementada en todos los navegadores/OS; los flujos remotos pueden tener que caer a custom URI scheme.

## Preguntas abiertas / sin confirmar
- Detalle íntegro de §6.6.4-6.6.5 (wallet-to-wallet e intermediarios) — texto no extraído completo; verificar antes de implementar esos flujos.
- Encaje exacto de nuestro `require_cryptographic_holder_binding` / mdoc authentication actual con lo que esperan los verifiers de referencia.
- Si usamos DCQL ([[dcql]]) en las queries de presentación y cómo se relaciona con el perfil HAIP (el Main Document no menciona DCQL explícitamente; está en la spec de OpenID4VP).

## Referencias
- Fuente oficial (arquitectura/flujos): https://eudi.dev/3.0.0/main/04-high-level-architecture/
- Fuente oficial (protocolos): https://eudi.dev/3.0.0/main/05-data-model-and-data-exchange-protocols/
- Fuente oficial (confianza por ciclo de vida): https://eudi.dev/3.0.0/main/06-trust-model/
- Material interno relacionado: [[arf-main-document]], [[arf-modelo-confianza]], [[openid4vci]], [[openid4vp]], [[iso-18013-5-mdoc-mdl]], [[iso-18013-7-presentacion-online]], [[sd-jwt-vc]], [[dcql]]
- Personas que saben de esto: "(por asignar)"

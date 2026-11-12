---
tema: Firma mdoc por credencial — certificados, x5c/x5chain y TLS/CT
estado: borrador          # borrador | revisado | curado
fuente: mixto             # varios HANDOFF internos + RFC 7515/9360/9052, ISO 18013-5, política CT de Apple
version_norma: RFC 7515 (JWS/x5c) · RFC 9360/9052 (COSE x5chain) · ISO 18013-5:2021 (mso_mdoc) · OID4VCI
actualizado: 2026-11-12
responsable: (por asignar)
tags: [mdoc, firma, x5c, x5chain, certificados, keystore, signer, tls, certificate-transparency, cose, fnmt, cebsi]
capa: interno             # interno | curado
---

# Firma mdoc por credencial — certificados, x5c/x5chain y TLS/CT

## En una frase
Cada credencial mdoc (PID, mDL, POR…) se firma con **su propio** certificado/clave: la
`automatic_issuance_key` apunta por `key_reference` (= alias del keystore del `signer`) a una clave
privada, y el `x5c` publicado en BD debe encadenar hasta esa clave; si cert y privada se descasan, o si
la cadena no se interpreta bien al verificar, la emisión/presentación falla.

## Contexto / dónde encaja
Toca toda la vertical mdoc del proyecto:
- **Emisión:** `attestation-mdoc` pide la firma al servicio `signer` (keystore remoto) usando el alias de
  la credencial. Valida coherencia cert↔clave **antes** de firmar.
- **Verificación/presentación:** `verifier-mdoc` extrae el certificado del `x5chain` COSE del `issuerAuth`
  para validar la firma del MSO (p.ej. en *presentation during issuance*).
- **Transporte:** la wallet (iOS incluida) tiene que establecer TLS con los hosts del emisor/verifier;
  en dev de FNMT choca con Certificate Transparency de Apple.

Relacionado: firma mdoc por credencial en CEBSI (memoria `cebsi-mdoc-signing-per-credential.md`),
PDI/POR (`pdi-por-presentation-during-issuance.md`), drift de esquema del issuer
(`issuer-schema-drift-ddl-validate.md`) y el redeploy CEBSI que rompió emisión
(`cebsi-redeploy-pdi-mdl-fixes.md`).

## Cómo funciona (lo real, no la teoría)

### 1. Firma por credencial (emisión, `attestation-mdoc` → `signer`)
Cada `CREDENTIAL_CONFIGURATION` lleva en `CONTENT.automatic_issuance_key`:
- `key_source: "KEY_STORE"` — la privada vive en el keystore del `signer`.
- `key_reference` — **alias** del keystore (p.ej. `pid-provider-chained`, y por el mismo patrón
  `mdl-provider-chained` para mDL). Es lo que se pasa a `get_key`/firma.
- `x5c` — array base64 DER, **leaf-first** (RFC 7515 §4.1.6): primero el cert emisor de la credencial
  (el que casa con la privada del alias), luego CA intermedia y raíz.
- `signing_algorithm: [-7]` (ES256; alg COSE `-7`). **Evitar `-9`.**

Flujo: `attestation-mdoc._sign_with_remote_signer` → `signer_client.get_key(kid=<alias>, source=KEY_STORE)`
y, **antes de firmar**, `_validated_certificate_chain` comprueba que la clave pública del `x5c[0]` y la
pública que el `signer` devuelve para ese alias son **el mismo par**. Si no, aborta:
*"Signing certificate public key does not match signer public key for alias '<alias>'."*

### 2. Verificación de la cadena (`verifier-mdoc`, COSE x5chain)
`verifier-mdoc/services/crypto_service.py` → `_extract_cert_der(issuerAuth)` lee el header COSE
`x5chain` (**label 33**) de `issuerAuth[1]` y carga el certificado para extraer la pública y validar la
firma del MSO. Por RFC 9360/9052, label 33 es **un bstr** (1 cert) **o un array de bstr** (varios,
leaf-first). El fix aplicado: si es lista, quedarse con `cert_der[0]` (leaf).

### 3. TLS de transporte (wallet iOS ↔ hosts FNMT dev)
Cadena de servidor correcta (`*.dev.credenciales.fnmt.es` → `AC SERVIDORES SEGUROS TIPO2` →
`AC RAIZ FNMT-RCM SERVIDORES SEGUROS`), pero el cert dev lleva SCTs de logs CT **no aprobados por Apple**.
En dev se desbloquea con `SecTrustSetCTExceptions` (iOS 12.1.1+) para `dev.credenciales.fnmt.es`.

## Qué dice la norma vs qué hacemos nosotros
- **x5c leaf-first (RFC 7515 §4.1.6):** nos ceñimos; `x5c[0]` = emisor de la credencial.
- **COSE x5chain como bstr-o-array (RFC 9360/9052):** la norma permite ambas formas; el código del
  verifier asumía solo bstr → lo corregimos para tolerar array (ver Gotchas). Mejora pendiente: usar
  `cert_der[1:]` para construir/validar el path hasta el trust anchor, no solo el leaf.
- **Certificate Transparency (política de Apple):** Apple exige ≥2 SCTs de logs aprobados para raíces de
  su programa. En **dev** relajamos **solo CT** (no cadena/fechas/hostname) y **solo** para dominios FNMT
  dev. El arreglo correcto y permanente es lado servidor: certs dev con CT aprobado (como ya hace prod).
- **key attestation en el proof (OID4VCI/EUDI):** el `kid` del `openid4vci-proof+jwt` es un **índice**
  dentro de `key_attestation.attested_keys`, no un identificador de clave (ver ficha issuer; relacionado).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Cert↔clave descasados por redeploy del `signer`.** Si el `signer` se reinicia con otro keystore o se
  regenera la entrada del alias, la privada cambia pero el `x5c` en BD sigue siendo el antiguo →
  *"Signing certificate public key does not match signer public key"*. El `key_reference` resuelve bien
  (no es error de alias), **no lo toques**: lo que no casa es el material de clave. Mismo fallo y fix en
  CEBSI y FNMT.
- **Realinear = elegir fuente de verdad.** Opción A: actualizar el `x5c` en BD con la cadena de la privada
  **actual** del keystore (SQL `JSON_TRANSFORM SET '$.automatic_issuance_key.x5c'`, aplicado en CEBSI a
  `MDOC_POR`, `MDOC_PID`, `MDOC_MDL`). Opción B: re-importar en el keystore el par que casa con el `x5c`
  ya publicado (no toca BD).
- **Troceado del CLOB en SQL\*Plus.** La sustitución de variables se corta ~2500 chars/línea: partir cada
  `v := v || '...'` en trozos de ~2000. `SET DEFINE OFF` para que los `&` del base64 no se interpreten
  como variables de sustitución.
- **`signer` caído = 502 al firmar, health 200.** `attestation-mdoc` responde `GET /health` 200 aunque el
  `signer` esté caído; solo falla al firmar con `[Errno 111] Connection refused` → 502. Health no cubre la
  dependencia del `signer`.
- **x5chain array revienta el verifier.** Si el emisor PID mete cadena (leaf+CA), `cert_der` es
  `[b'leaf', b'ca']` y `bytes(cert_der)` lanza *"'bytes' object cannot be interpreted as an integer"* →
  "Verifier rejected the response" en *presentation during issuance*. Fix: quedarse con el leaf si es
  lista. Revisar también el 2º uso de `_extract_cert_der` (misma función, ya cubierto).
- **Plan-B del verifier por configmap+subPath.** El rootfs del pod es read-only para el usuario de la app;
  el hotpatch monta `crypto_service.py` parcheado por configmap+subPath sobre el original. Imagen afectada
  `verifier-mdoc:0.6.3` (ns `eaa-provider`, deploy `verifier-mdoc-deployment`). Al integrar el fix en
  imagen, **retirar el plan-B** (script de reversión).
- **CT solo afecta a Apple y solo en dev.** Android y `curl` con bundle Mozilla/OpenSSL conectan sin
  problema; un sitio FNMT de **producción** da 200 en macOS (Apple sí confía en la raíz FNMT). No es la
  cadena ni la raíz: es CT.
- **ATS no quita CT.** `NSRequiresCertificateTransparency` solo **añade** el requisito; no hay clave ATS
  para relajar el CT base de Apple. `NSAllowsArbitraryLoads` tampoco exime. Usar `SecTrustSetCTExceptions`
  (o anchor custom, que está exento de CT).

## Preguntas abiertas / sin confirmar
- ¿Hay health/readiness que cubra la dependencia `attestation-mdoc` → `signer`, para no servir 200 con el
  `signer` caído? (hoy el 502 solo aparece al firmar).
- ¿Se adopta la mejora de **validar la cadena completa** (`cert_der[1:]`) hasta el trust anchor en el
  verifier, o nos quedamos solo con el leaf?
- ¿El fix de `x5chain` array y el de key_attestation los integra **Kaytrust de serie** en imagen, o
  seguimos con plan-B/hotpatch por entorno? (hoy: CEBSI dev parcheado, FNMT no en el momento del handoff).
- ¿Inventario confirmado de aliases por credencial y entorno? Confirmados: `pid-provider-chained`,
  `mdl-provider-chained`; falta mapear POR y el resto (CEBSI vs FNMT).
- Lado servidor FNMT: ¿se emitirán los certs TLS de **dev** con SCTs de logs CT aprobados por Apple (fix
  definitivo), o seguimos con la excepción de CT en la app?
- ¿Qué dominios FNMT dev concretos usa la wallet (issuer/verifier/auth) para acotar la excepción de CT, o
  basta con el comodín `dev.credenciales.fnmt.es`?

## Referencias
- Fuente oficial: RFC 7515 §4.1.6 (`x5c`, JWS) · RFC 9360 y RFC 9052 (COSE `x5chain`, label 33) ·
  ISO 18013-5:2021 (mso_mdoc) · OID4VCI (`openid4vci-proof+jwt`) · Política de Certificate Transparency de
  Apple · API `SecTrustSetCTExceptions` (iOS 12.1.1+).
- Material interno relacionado:
  - `HANDOFF-FNMT-attestation-mdoc-signer.md` (descasado cert↔clave, SQL de realineo x5c, alias `*-chained`).
  - `HANDOFF-issuer-kid-extract-y-errordesc.md` (key_attestation: `kid` como índice; ORA-12899 en
    ERROR_DESCRIPTION).
  - `HANDOFF-IOS-TLS-CT-fnmt.md` (TLS/CT en Apple, `SecTrustSetCTExceptions`).
  - `verifier-mdoc-x5chain-fix/README.md` y `verifier-mdoc-x5chain-fix/plan-b-hotpatch/` (fix
    `_extract_cert_der` + scripts desplegar/revertir, configmap+subPath).
  - Referencias cruzadas en CEBSI: `release-integration-fnmt/02-db-x5c/fix-x5c-fnmt.sql`,
    `verifier-statuslist-fix/plan-b-sin-registro/apply-edits.py`.
- Personas que saben de esto: (por asignar). Infra FNMT opera el `signer`/keystore; Kaytrust mantiene
  issuer/verifier.
</content>
</invoke>

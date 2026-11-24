---
tema: ADR-012 Verificador de firma ES256 en Python puro — cerrar el hook de firma EUDI sin dependencias
estado: aceptada
actualizado: 2026-11-24
responsable: (por asignar)
tags: [decision, arquitectura, brain, identidad, eudi, firma, es256, ecdsa, p-256, jws, jwk, stdlib]
capa: interno
---

# ADR-012 — Verificador de firma ES256 (ECDSA P-256) en Python puro

## Estado
aceptada. Enchufa el **hook de firma** que [ADR-011](adr-011-costura-identidad-eudi.md) dejó abierto:
`eudi_vp.registrar_verificador_firma(...)`. Convierte la única pieza que quedaba como costura —la
verificación criptográfica de la firma del SD-JWT VC— en **real**, **sin romper la invariante
stdlib-puro** del repo.

## Contexto
ADR-011 verifica de verdad formato, *disclosures*, validez, trust-list y cadena de mandato, pero deja la
**firma** como hook: por defecto `firma_verificada=false`, porque la **stdlib de Python no trae cripto de
curva elíptica** (ES256/EdDSA). La opción evidente —añadir `cryptography`/PyJWT— choca con la regla dura
del proyecto: **sin dependencias** (ni siquiera pyyaml). Pero ES256 es **ECDSA sobre P-256 (secp256r1) con
SHA-256**, y la **verificación** (y la firma) de ECDSA se implementan con solo **enteros grandes de Python
+ `hashlib`**: ~100 líneas, sin dependencias. Es el encaje honesto: cripto real y stdlib-pura.

## Decisión
1. **`_tooling/eudi_firma.py`** (stdlib): ECDSA **P-256** en Python puro.
   - Aritmética de campo y curva secp256r1 (parámetros estándar NIST), suma/doblado de puntos y
     multiplicación escalar (doble-y-suma); inverso modular con `pow(x, -1, m)`.
   - **Verificar** `verificar_jws_es256(jwt, jwk_pub)`: parte el JWS, `e = int(SHA-256(signing_input))`,
     `sig = r‖s` (64 bytes, formato JWS **raw**, no DER), comprueba `u1·G + u2·Q` → `x mod n == r`.
   - **Firmar** `firmar_es256(signing_input, jwk_priv)` y `generar_claves()`: para **demo/pruebas**
     self-contained (acuñar SD-JWT VC firmados de verdad). La firma usa `k` aleatorio (`secrets`).
   - **JWK** EC P-256 (`{kty:EC, crv:P-256, x, y[, d]}`), base64url.
2. **Enganche — `activar(trust)`**: registra un verificador en `eudi_vp` que, por cada credencial, lee la
   **clave pública del issuer en la trust-list** (`issuers[iss].clave` = JWK) y verifica el JWS. Sin clave
   en la trust-list → no verifica (y con `exigir_firma=True` → rechazo). El pipeline de ADR-011 **no
   cambia**: solo se le enchufa el hook.
3. **Producción**: `eudi_firma.activar()` + `exigir_firma=True` (o `BRAIN_EUDI_EXIGIR_FIRMA=1`) →
   `Principal` solo si la firma del issuer **confiable** valida. El emisor de demo queda para pruebas.

## Alcance y límites (honesto)
- **Solo ES256** (P-256). Es el `alg` por defecto de SD-JWT VC. **EdDSA (Ed25519)** se añadiría igual
  (otra curva), **no** está hecho. Un `alg` no soportado → el verificador devuelve `False` (no finge).
- **No es una librería de cripto endurecida**: implementación didáctica y correcta para **verificar**;
  la **verificación** no maneja secretos (solo clave pública), así que el riesgo de canal lateral es
  irrelevante. La **firma** (solo demo) usa `secrets` para `k`; no uses este firmador para claves reales
  de producción —ahí firma el emisor real (wallet/issuer), aquí solo **verificamos**.
- **Sin cadena de confianza de claves**: la clave del issuer se toma de la trust-list local (como en
  ADR-011); no se valida una cadena X.509/Trusted List ETSI real. Eso sigue siendo trabajo aparte.
- **Sin key-binding (kb-jwt)**: no se verifica la prueba de posesión del holder; fuera de alcance.
- **Revocación / status list**: fuera de alcance.

## Consecuencias
- **+** El hook de firma queda **cerrado con cripto real** y el repo **sigue sin dependencias**: un
  `git clone` + `python3` verifica firmas ES256.
- **+** `firma_verificada=true` pasa a ser **verdad comprobada** (issuer confiable + firma válida), no un
  flag optimista; `exigir_firma=True` es un borde de producción usable.
- **−** Mantener aritmética de curva propia es más superficie que delegar en `cryptography`; se acota a
  verificación ES256 y se cubre con golden (roundtrip + *tamper*).
- **−** Solo una curva/alg; ampliar a EdDSA/ES384 es trabajo adicional.

## Alternativas descartadas
- **Añadir `cryptography`/PyJWT**: rompe la regla stdlib-pura por una función (verificar ES256) que cabe
  en ~100 líneas; se descarta.
- **Dejar la firma como costura**: ADR-011 ya lo dejó así; el usuario pidió cerrar el hook con cripto real.
- **Implementar también DER/ES384/EdDSA ahora**: más superficie sin necesidad inmediata; ES256 raw (JWS)
  es lo que usan los SD-JWT VC del caso.

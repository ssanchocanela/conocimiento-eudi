---
tema: ADR-011 Costura de identidad EUDI — gobernar el brain con una presentación SD-JWT VC (dogfooding)
estado: aceptada
actualizado: 2026-11-20
responsable: (por asignar)
tags: [decision, arquitectura, brain, identidad, eudi, sd-jwt-vc, mandato, delegacion, trust-list, ts-119-471, ts-119-472, dogfooding]
capa: interno
---

# ADR-011 — Costura de identidad EUDI (SD-JWT VC + mandato)

## Estado
aceptada. Convierte el backend `eudi` de [`identidad.py`](../_tooling/identidad.py) (que ADR-009 dejó
como costura que **lanzaba** `AutenticacionError`) en una **verificación real de la parte gobernable**:
el consumidor presenta una **credencial SD-JWT VC** (+ opcional **cadena de mandato**) que se **verifica**
y se mapea a `Principal{tenant, rol, scopes}`. Es el *dogfooding*: usar la propia wallet para gobernar el
brain. Decisiones de alcance tomadas con el usuario antes de picar código:
- **Cripto**: estructura + confianza + delegación **reales en stdlib**; la **verificación de firma** es un
  **hook** enchufable (por defecto *no verificada*, con flag ruidoso). Python stdlib **no** hace crypto
  EC (ES256/EdDSA) y el repo es stdlib-puro → la firma es la única pieza que queda como costura real.
- **Formato**: **SD-JWT VC** (`<jwt>~<disclosure>~…~<kb-jwt>?`), el de PID/attestations.
- **Delegación**: **sí**, estilo `mandatado-por` + conceptos de **TS 119 471 / 119 472** (actuar «en
  nombre de»).

## Contexto
Hasta aquí la identidad del brain era `estatico` (token→Principal) y `mtls`/`eudi` costuras. La forma más
fiel de gobernar quién consume el brain —y la más alineada con el proyecto— es que el consumidor **pruebe
quién es con la wallet**: presente una attestation (y, si actúa por otro, la cadena de mandato) y el brain
la **verifique** antes de resolver tenant/rol. Eso ancla la exposición por rol (ADR-008) y la cuota por
tenant (ADR-009) en una identidad **verificable**, no en un token compartido.

## Decisión
1. **Pipeline de verificación — `_tooling/eudi_vp.py`** (stdlib): dada una **presentación**
   `{credencial: "<sd-jwt-vc>", mandatos?: ["<sd-jwt-vc>", …]}` (o su forma compacta base64url-JSON para el
   `Authorization: Bearer`), verifica en pasos **auditables**, cada uno con veredicto:
   - **parseo** — separa `jwt ~ disclosures ~ [kb-jwt]`; decodifica cabecera/payload (base64url+JSON).
   - **formato** — `typ` = `dc+sd-jwt`, `alg` presente, `_sd_alg` = sha-256.
   - **disclosures** — cada *disclosure* `[salt, nombre, valor]` cuyo `sha-256(base64url)` ∈ `_sd`; se
     reconstruyen los claims divulgados. Un *disclosure* no anclado en `_sd` → **rechazo** (no se cuela).
   - **validez temporal** — `now ∈ [nbf, exp]`, `iat` no futuro (con holgura pequeña).
   - **confianza** — `iss` debe estar en la **trust-list** (`politicas/trust_eudi.json`; se versiona
     `.sample`). Issuer desconocido → **rechazo**. (En real: ETSI TS 119 612 / LOTL.)
   - **firma (HOOK)** — `verificar_firma(jwt, cabecera, payload, meta_issuer)`: **enchufable**. Por defecto
     **no** verifica (stdlib no hace EC) y marca `firma_verificada=False` con **aviso ruidoso**. Con
     `exigir_firma=True` (o un verificador que falle) → **rechazo fail-closed**.
   - **mandato / delegación** — si hay `mandatos`, se resuelve la **cadena** `mandante → mandatario`
     contigua desde el titular (`sub` de la credencial) hasta una **raíz**; el **tenant efectivo** = la
     raíz (la entidad representada), el **rol** = `poder → rol` del mandato más cercano, con *fallback* a
     `vct → rol`. Modela `mandatado-por` a nivel de credencial (conceptos TS 119 471/472, RPACI/RPRC).
2. **Mapeo → Principal** — `{tenant, rol, scopes, firma_verificada, cadena, vct}`. `tenant` de la raíz del
   mandato (o del `iss`/claim org si no hay cadena); `rol` de `poder_rol`/`vct_rol` de la trust-list.
3. **Cableado — `identidad.autenticar(cred, modo="eudi")`** delega en `eudi_vp.autenticar_eudi(cred)`. El
   motor sigue recibiendo **solo** el `Principal`; cambiar de `estatico` a `eudi` **no toca** `contexto.py`.
4. **Gobierno sin código** — trust-list y mapeos `vct_rol`/`poder_rol` en `politicas/trust_eudi.json`; el
   real **gitignored**, se versiona `trust_eudi.sample.json`. `exigir_firma` por `BRAIN_EUDI_EXIGIR_FIRMA`.
5. **Pruebas self-contained** — `eudi_vp.py` incluye un **emisor de demo** (acuña SD-JWT VC y mandatos sin
   firmar, para golden/CLI); preguntas-oro **26-29** como criterio de cierre.

## Alcance y límites (honesto)
- **La firma NO se verifica por defecto**: la parte gobernable (formato, disclosures, validez, confianza de
  issuer, cadena de mandato) es **real**; la **cripto de firma es un hook**. Sin un verificador enchufado y
  `exigir_firma=True`, el `Principal` sale con `firma_verificada=False` y **no es apto para producción**.
  Esto es **a propósito** (stdlib-puro) y está marcado en cada respuesta.
- **No es OpenID4VP**: no hay request/response de presentación, `nonce`, *device binding* ni *key binding*
  verificado. Aceptamos una presentación ya formada; el flujo de presentación es otro proyecto (EUDIPLO/
  verifier real).
- **Trust-list de demo**: fichero local, no una LOTL/Trusted List ETSI real ni su cadena de firmas.
- **Alineación conceptual con TS 119 471/472**, no perfil completo: modelamos mandante→mandatario y
  poderes, no todos los campos/formatos normativos.
- **Revocación / status list**: fuera de alcance (sería otra costura).

## Consecuencias
- **+** El brain se gobierna con una **credencial verificable** y **delegación**, no con un token
  compartido: la exposición por rol y la cuota por tenant quedan ancladas en identidad real.
- **+** La única pieza que exige cripto (firma) es un **hook** aislado: enchufar `cryptography`/un verifier
  real, o poner `exigir_firma=True`, cierra producción sin tocar el resto.
- **+** Reutiliza el modelo `mandatado-por` del corpus a nivel de runtime: coherencia conceptual.
- **−** Un `Principal` con `firma_verificada=False` es engañoso si alguien ignora el flag: hay que exigir
  firma en el borde de producción y documentarlo.
- **−** Más superficie (formato SD-JWT VC, cadena de mandato) que mantener alineada con la norma real.

## Alternativas descartadas
- **Firma real con `cryptography`**: añade dependencia y gestión de JWK; rompe stdlib-puro. Se deja como el
  verificador que enchufa el hook.
- **mdoc/mDL (CBOR/COSE)**: sin soporte nativo en stdlib; desproporcionado para gobernar el brain.
- **OpenID4VP completo**: es un subproyecto de verificador, solapa con EUDIPLO/CEBSI; aquí solo se gobierna
  el consumo del brain.
- **Sin delegación (solo issuer+claims→rol)**: pierde el «en nombre de», que es justo lo que hace
  gobernable el acceso de un representante.

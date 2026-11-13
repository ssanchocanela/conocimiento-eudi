---
tema: ETSI TS 119 472-2 — Perfiles de presentación de EAA/PID al Relying Party
estado: revisado
fuente: norma
version_norma: ETSI TS 119 472-2 V1.3.1 (2026-07)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [presentacion, eaap, openid4vp, haip, mdoc, sd-jwt, verifier-info, etsi, 119472-2, eudi]
capa: curado
id: etsi-119-472-2-presentacion
node_type: Perfil
in_force: true
provenance: { instrumento: "ETSI TS 119 472-2 V1.3.1 (2026-07)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-472-3-emision }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: haip }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
---

# ETSI TS 119 472-2 — Perfiles de presentación de EAA/PID al Relying Party

> Ficha verificada contra el **texto real** de ETSI TS 119 472-2 **V1.3.1 (2026-07)** (versión vigente).
> Las citas verbatim (`-RO-23`, `-RESP-01`, `-RO-01`, `registration_cert`, `x509_hash`, "shall prevail")
> se han confirmado sin cambios. **OJO: hay cambios normativos relevantes** respecto a V1.2.1 — ver abajo.

## Cambios vs versión anterior (V1.2.1 → V1.3.1)
- **`OIDFVP-HAIP-SUPPORT-03` pasa a estar en estado "Void"**: el mecanismo **API-mediated** deja de ser
  obligatorio y pasa a ser **OPCIONAL** tanto para el wallet (`SUPPORT-02`: "may") como para el RP. Esto
  **corrige** lo que decía la versión anterior (y esta ficha): el cross-device **ya NO se soporta solo vía
  API-mediated**. El cross-device no-API se hace con el **CTAP 2.2 hybrid flow** (`OIDFVP-HAIP-ADD-API-05`,
  sección 11.5 de HAIP). Añadida referencia informativa a **DC-API** y nota de que esto puede evolucionar.
- **API-mediated eliminado del perfil ISO/IEC-mdoc** (cl. 5): ese perfil queda solo para transmisión no-API
  (proximidad).
- **Reestructuración de realizaciones**: el cuerpo (cl. 4) mantiene solo **SD-JWT VC** e **ISO/IEC-mdoc**.
  La realización **JSON-LD W3C VC** se mueve al **Annex A** (requisitos en Annex C) y **X509-AC** al
  **Annex B / Annex D** (Annex D normativo: requisitos para *solicitar* presentación de X509-AC EAAs).
  La NOTE 1 sigue diciendo que *"the realization of X509-AC EAAP will be added in the next version"* (la
  realización completa aún no está; ya existe el annex de requisitos de solicitud).
- **`verifier_info` / Request Object**: el parámetro `credential` en el RO pasa a ser **opcional**; se
  ajusta el CDDL de `EUWrpRegistrarInfo` (cl. 5.3.2) para incluir `purpose` (obligatorio), `policyUri`
  (obligatorio) y `credential` (opcional). Se eliminan requisitos sobre `iat`/`aud` en el RO que ya impone
  HAIP/OID4VP.

## En una frase
Perfila **cómo un RP pide y el EUDIW entrega EAA/PID**: define tres realizaciones de presentación
(SD-JWT VC, ISO/IEC-mdoc, JSON-LD W3C VC) y dos perfiles de protocolo —uno sobre ISO/IEC 18013-5
(proximidad) y otro sobre OpenID4VC-HAIP (OpenID4VP, redirect y API-mediated)— incluyendo el
transporte del certificado de registro del RP en el _request_.

> Alcance (cl.1): (1) tres realizaciones de **EAAP** sobre las EAA de TS 119 472-1 (SD-JWT VC,
> ISO/IEC-mdoc, JSON-LD W3C VC); (2) dos perfiles de protocolo para que los RP pidan EAAP/PID al
> EUDIW: el **ISO/IEC-mdoc profile** (18013-5, no-API) y el **OpenID4VC-HAIP profile** (API-mediated
> y no-API). *"X509-AC EAAP will be added in the next version"*.

## Contexto / dónde encaja
Es la contraparte de presentación de la familia 119 472: 472-1 (requisitos generales de EAA),
**472-2 (presentación, esta)** y [[etsi-119-472-3-emision]] (emisión OpenID4VCI). Se apoya en:

- **OpenID4VC-HAIP 1.0** y [[openid4vp]] para el perfil principal (ver [[haip]]).
- **ISO/IEC 18013-5** para el perfil de proximidad mdoc (ver [[iso-18013-5-mdoc-mdl]]).
- **SD-JWT VC** / mdoc para las realizaciones de atestación (ver [[sd-jwt-vc]]).
- **ETSI TS 119 475** (certificado de registro del RP, WRPRC): esta norma lo cita como **[14]** y
  define su **transporte** en la petición. Ver [[etsi-119-475-rp-registration]].
- **ETSI TS 119 612** (trusted lists) para el `etsi_tl` del Authority Key Identifier. Ver
  [[etsi-119-612-trusted-lists]].

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Profiles for Electronic Attestation of Attributes; Part 2: Profiles for
  EAA/PID Presentations to Relying Party". Versión analizada **V1.3.1 (2026-07)**. Requisitos por
  tópico: `EAAP-SD-JWT VC-*`, `EAAP-ISO/IEC-mdoc-*`, `ISO/IEC 18013-*`, `OIDFVP-HAIP-*`.
- **Realizaciones de EAAP (cl.4)**:
  - SD-JWT VC: con `cnf` → la presentación es **SD-JWT+KB** firmada por el sujeto
    (`EAAP-SD-JWT VC-01`, `-04`); sin `cnf` → SD-JWT VC sin KB (`-02`).
  - ISO/IEC-mdoc: cada `Document` del `documents` de un `DeviceResponse` sin `errors` es un EAAP
    (`EAAP-ISO/IEC-mdoc-01`); los atributos divulgados van en `issuerSigned` (`-02`).
- **Perfil OpenID4VC-HAIP (cl.6)** — el Request Object (RO) es el núcleo:
  - `OIDFVP-HAIP-COMMON-REQ-01`: la Authorization Request usa **Client Identifier Prefix
    `x509_hash`**.
  - `OIDFVP-HAIP-COMMON-REQ-RO-23`: *"The RO shall be signed by the RP using the private key whose
    corresponding public key is enclosed within the RP access certificate"*.
  - `OIDFVP-HAIP-COMMON-RESP-01`: *"The EUDI Wallet shall encrypt the authorization response"*.
  - Cross-device (actualizado en V1.3.1): `OIDFVP-HAIP-SUPPORT-03` está ahora **"Void"**; el
    API-mediated es **opcional** y el cross-device no-API usa el **CTAP 2.2 hybrid flow**
    (`OIDFVP-HAIP-ADD-API-05`).
- **Transporte de datos del registrar y del WRPRC** (cl.6.3.2.2) — pieza clave para over-asking:
  - `OIDFVP-HAIP-COMMON-REQ-RO-01`: *"The RO JWT body shall contain the `verifier_info` parameter"*.
  - Datos del registrar (`-RO-02..12`): un elemento del array `verifier_info` con
    `format: "registrar_dataset"` y `data` que incluye `identifier`, `srvDescription`,
    `registryURI`, `intendedUseIdentifier`, `purpose`, `policyURI` y opcionalmente `credential`
    (todos definidos por clases de TS 119 475, Annex B).
  - Certificado de registro (`-RO-13..16`): si el RP tiene WRPRC, un elemento de `verifier_info` con
    `format: "registration_cert"` y `data` = *"base64url encoding of the serialized RP registration
    certificate"*.
  - `OIDFVP-HAIP-COMMON-REQ-RO-17`: el Authority Key Identifier usa el mecanismo de **ETSI Trusted
    Lists** (`etsi_tl`).
- **Perfil ISO/IEC-mdoc (cl.5)**: binding sobre 18013-5 para transmisión no-API (proximidad);
  `DeviceRequest` / `DeviceResponse`.

## Qué dice la norma vs qué hacemos nosotros
- Es un **perfil de protocolo**: no inventa criptografía ni formatos, restringe y combina
  OpenID4VP/HAIP, 18013-5 y las realizaciones de atestación. `OIDFVP-HAIP-GEN-03`: si esta norma
  modifica un requisito de HAIP, *"the modified requirement... shall prevail"*.
- **Confirma el transporte del WRPRC** que quedaba abierto en la ficha de TS 119 475: viaja en
  `verifier_info`, no en un parámetro propietario. Esto cierra la "pregunta abierta" de aquella
  ficha.
- Como verifier, nuestro RO debe ir firmado con la clave del access certificate (`x509_hash`), con
  `verifier_info` que lleve el `registrar_dataset` y, si existe, el `registration_cert`; y recibir
  la respuesta **cifrada**.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **`verifier_info` lleva DOS cosas distintas**: (a) el _dataset_ del registrar
  (`registrar_dataset`) con nombre/propósito/uso previsto, y (b) opcionalmente el certificado de
  registro (`registration_cert`). Si no hay WRPRC, el wallet usa el `registrar_dataset` +
  `registryURI` para consultar la API del Registrar y verificar (NOTE 2 de cl.6.3.2.2, alineado con
  ARF/TS05).
- **El `identifier` del RO-06 es el del RP final, no el del intermediario** (NOTE 2): con
  intermediario, difiere del identificador del access certificate del intermediario.
- **Esquema de URL del wallet**: `eu-eaap://` como `authorization_endpoint` para el mecanismo no-API
  (`OIDFVP-HAIP-REDIRECTS-03`); en no-API el RO se pasa **por referencia** con `request_uri`
  (`OIDFVP-HAIP-REDIRECTS-04`).
- **Respuesta siempre cifrada** (`OIDFVP-HAIP-COMMON-RESP-01`) — fácil de olvidar al montar el
  verifier.
- **X509-AC todavía no**: la realización X.509-AC se sigue anunciando "para la próxima versión" (NOTE 1);
  en V1.3.1 ya existe el **Annex D (normativo)** con requisitos para *solicitar* presentación de X509-AC
  EAAs, pero la realización completa aún no está. En V1.3.1 el cuerpo (cl.4) cubre solo SD-JWT VC y mdoc;
  **JSON-LD W3C VC se movió al Annex A/C**.
- **Dependencias con fecha**: referencia RFC 9901 (SD-JWT, nov-2025), OpenID4VP 1.0 (jul-2025) y
  OpenID4VC-HAIP 1.0 (29-dic-2025); versiones muy recientes, cuidado con implementaciones que vayan
  por borradores anteriores.

## Preguntas abiertas / sin confirmar
- Qué perfil usamos en producción (HAIP redirect vs API-mediated; mdoc proximidad para mDL).
- Si nuestro verifier ya envía `registration_cert` cuando hay WRPRC o solo el `registrar_dataset`.
- Soporte real del cifrado de la respuesta y del prefijo `x509_hash` en nuestras librerías.

## Referencias
- ETSI TS 119 472-2 V1.3.1 (2026-07) — "ESI; Profiles for Electronic Attestation of Attributes;
  Part 2: Profiles for EAA/PID Presentations to Relying Party":
  https://www.etsi.org/deliver/etsi_TS/119400_119499/119472/
- OpenID4VC-HAIP 1.0 (29-12-2025); OpenID4VP 1.0 (07-2025); ISO/IEC 18013-5.
- ETSI TS 119 472-1 (requisitos generales de EAA); ETSI TS 119 475 (WRPRC); ETSI TS 119 612
  (trusted lists).
- Marco: ARF EUDI (presentación) y TS05 (API/formatos de registro de RP).
- Normas ligadas: [[etsi-119-475-rp-registration]], [[etsi-119-472-3-emision]], [[haip]],
  [[openid4vp]], [[sd-jwt-vc]], [[iso-18013-5-mdoc-mdl]], [[etsi-119-612-trusted-lists]].
- Texto fuente: `scratchpad/norm-txt/ts_11947202v010301p.txt` (V1.3.1, 2026-07).
- Personas que saben de esto: "(por asignar)".

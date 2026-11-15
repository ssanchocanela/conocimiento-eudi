---
tema: ETSI TS 119 475 — Atributos de registro de relying parties (WRPRC)
estado: revisado
fuente: norma
version_norma: ETSI TS 119 475 V1.2.1 (2026-03)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, relying-party, registro, wrprc, wrpac, etsi, 119475, eudi, over-asking]
capa: curado
id: etsi-119-475-rp-registration
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 475 V1.2.1 (2026-03)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-472-2-presentacion }
  - { tipo: referencia, destino: etsi-119-472-3-emision }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: mandatado-por, destino: reg-2026-1730 }
---

# ETSI TS 119 475 — Atributos de registro de relying parties (WRPRC)

## En una frase
Define el **perfil y los requisitos de política del certificado de registro de wallet-relying
party (WRPRC)**: un objeto de datos firmado que declara el uso previsto, los _entitlements_ y
los atributos que un RP está autorizado a solicitar al wallet, para que el EUDIW pueda detectar
_over-asking_ y el usuario decida con transparencia.

> Alcance (cl.1): *"specifies requirements for the use of certificate-based attestations that
> support the identification and authorization of wallet-relying parties when interacting with
> the European Digital Identity Wallet (EUDIW)"*. Define: (1) requisitos de política y perfil
> del WRPRC; (2) guía de mapeo de información del RP en ambos certificados; (3) recomendaciones
> de coordinación entre proveedores de WRPRC y WRPAC.

## Contexto / dónde encaja
Es la pieza de "uso declarado" del par de certificados del verificador. La norma distingue
explícitamente dos certificados complementarios (cl.4.5):

- **WRPAC — Access Certificate** → autentica **la identidad** del RP (política en
  [[perfiles-certificado-etsi]] / ETSI TS 119 411-8).
- **WRPRC — Registration Certificate** → declara **el uso previsto** y los atributos
  registrados (esta norma).

> cl.4.5: *"While the WRPAC ensures WRP authentication, the WRPRC conveys the WRP's declared
> use cases and data access policies to both the EUDIW and the end user. Together, they form a
> dual-layer trust framework"*.

Ambos se enlazan por el **identificador del WRP** (`GEN-5.1.1-02`: el proveedor debe verificar
que el identificador del WRPAC coincide con uno del WRPRC). Ver
[[access-certificates-y-registros]] y [[modelo-confianza-eudi]]. El transporte del WRPRC en la
petición de presentación lo fija [[etsi-119-472-2-presentacion]] (parámetro `verifier_info`,
formato `registration_cert`). Para la emisión automática de WRPRC ver [[etsi-119-472-3-emision]]
y el acto de ejecución correspondiente.

## Cómo funciona (lo real, no la teoría)
- **Título oficial**: "ESI; Relying party attributes supporting EUDI Wallet user's authorization
  decisions". Versión analizada **V1.2.1 (2026-03)**. Nomenclatura de requisitos: `GEN-*`
  (generales de perfil), `OVR-*`, `REG-*`, `REV-*` (política de proveedor).
- **Formato** (`GEN-5.2.1-01`): *"The WRPRC shall be formatted as signed JSON Web Token (JWT) or
  CBOR Web Token (CWT)"*. El JWT se firma con **JAdES B-B** de ETSI TS 119 182-1
  (`GEN-5.2.1-04`, ver [[jades-119-182-1]]); el CWT con AdES COSE según RFC 9052 + RFC 9360
  (`GEN-5.2.1-05`). `typ` = `rc-wrp+jwt` / `rc-wrp+cwt`.
- **Conformidad legal** (`GEN-5.2.1-02`): *"The WRPRC shall comply with the syntactic and
  semantic requirements specified in Annex V paragraph 3 of CIR (EU) 2025/848"*.
- **Payload** (cl.5.2.4, `GEN-5.2.4-01`): incluye `sub` (identificador), `name`/`sub_ln`,
  `country`, `registry_uri`, `srv_description`, `entitlements`, `credentials`/`purpose` (uso
  previsto), `policy_id`, `iat`, `status` (URI a status list). Los `entitlements` deben incluir
  al menos uno de la lista del Annex A (`GEN-5.2.4-03`).
- **Over-asking** (Tabla 9, campo `credentials` de la clase `IntendedUse`): *"A set of credential
  queries... The EUDIW will use this information to perform an over-asking validation"*. El `claim`
  declara el conjunto de atributos que el RP puede pedir; si `claim` está ausente, el WRPRC no
  declara atributos específicos.
- **Intermediarios** (`GEN-5.2.4-09`): si el RP actúa a través de intermediario, el WRPRC incluye
  `act.sub` con el identificador semántico del intermediario, y se emite **un WRPRC por
  intermediario**.
- **No ligado a clave** (cl.6.2.3.5/6.2.3.7, NOTE): *"For WRPRC is not bound to a key pair"* → no
  hay re-key; una "modificación" es la emisión de un certificado nuevo.

## Qué dice la norma vs qué hacemos nosotros
- La norma ETSI define **el perfil y la política del WRPRC**; el acto de ejecución (CIR 2025/848,
  Art. 8 y Anexo V) define **el objeto de datos legal** y su obligatoriedad. Alineación explícita:
  `GEN-5.2.1-02` cita el Anexo V de CIR 2025/848 por número.
- **Opcionalidad** (cl.4.4): *"Member States may mandate or allow the issuance of WRPRC... In
  cases where a WRPRC is not issued, the EUDIW retrieves the relevant information from the national
  register"*. Es decir, el control de over-asking **no depende** de que exista WRPRC: hay doble vía
  (certificado o registro nacional vía API).
- Nosotros, como verifier, generamos/portamos el WRPRC y, como wallet, lo validamos (firma + no
  revocado vía `status`) y aplicamos el _subset check_ frente al uso registrado.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Cambio de terminología desde v1.1.1**: en V1.2.1 los términos son **WRPRC** y **WRPAC**
  (antes "WRPRC"/"WRPAC"). Al leer actos/ARF antiguos, mapear mentalmente.
- **Transporte del WRPRC — ya confirmado**: viaja en el parámetro `verifier_info` de la petición
  OpenID4VP, con `format: "registration_cert"` y `data` = base64url del certificado serializado.
  Lo fija TS 119 472-2 (`OIDFVP-HAIP-COMMON-REQ-RO-13..16`, ver [[etsi-119-472-2-presentacion]]).
  Ya **no** es "sin confirmar".
- **Emisión sin identity-proofing nuevo** (cl.4.6.3): *"WRPRC is not linked to signing or sealing
  keys and therefore does not require full identity proofing for every issuance"*; se asume que el
  proofing se hizo en el registro o en el WRPAC. El proveedor sí debe verificar en cada emisión que
  el WRP está en el registro y tiene un WRPAC válido (`REG-6.2.2.2-02/03`).
- **Revocación con dependencia del registro** (`REV-6.2.3.9-02`): el proveedor debe *"continuously
  monitor any changes in the WRP national register"* y revocar si se suspende/cancela el registro.
- **Privacidad** (cl.4.6.3): el WRPRC *"only issued to the party they pertain to"* — no se entrega
  a terceros.
- **OID de política** (`OVR-6.1.3-01`): `{itu-t(0) identified-organization(4) etsi(0)
  eudiwrpa(19475) policy-identifiers(3) wrprc(1)}`.

## Preguntas abiertas / sin confirmar
- Obligatoriedad del WRPRC en nuestro Estado/entorno (Art. 8 "may" de CIR 2025/848).
- Si usamos la vía "registro nacional vía API" como alternativa cuando no hay WRPRC, y cómo se
  implementa el fallback en wallet.
- Acto de ejecución exacto para la **emisión automática** de WRPRC (el memo interno cita
  Reg. (UE) 2026/1730 + TS05 ARF — verificar número y estado en EUR-Lex).

## Referencias
- ETSI TS 119 475 V1.2.1 (2026-03) — "ESI; Relying party attributes supporting EUDI Wallet user's
  authorization decisions": https://www.etsi.org/deliver/etsi_TS/119400_119499/119475/
- CIR (UE) 2025/848 (WRPRC, Art. 8 y Anexo V §3): https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj
- Reg. (UE) 2026/1730 (emisión automática de WRPRC) + TS05 ARF — (verificar en EUR-Lex).
- Normas ligadas: ETSI EN 319 411-1 (política base), ETSI TS 119 411-8 (WRPAC), ETSI TS 119 182-1
  (JAdES), ETSI EN 319 412-1/-2/-3 (perfiles de identificación).
- Texto fuente: `scratchpad/etsi-pdfs/ts119475-v1.2.1.txt`.
- Material interno relacionado: notas PDI/POR, CEBSI.
- Personas que saben de esto: "(por asignar)".

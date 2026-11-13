---
tema: TS7 - Interfaz común para solicitudes de borrado de datos a Relying Parties
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS7)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts7, gdpr, borrado, relying-party, mailto, support-uri]
capa: curado
id: ts-07-interfaz-borrado-datos
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS7)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-05-formatos-api-registro-rp }
  - { tipo: referencia, destino: ts-06-conjunto-comun-info-rp }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
---

# TS7 - Specification of Common Interface for Data Deletion Requests to Relying Parties

## En una frase
Define protocolos e interfaces comunes para que la Wallet Unit invoque una app externa (navegador, cliente de email o teléfono) y el usuario solicite el borrado (GDPR Art. 17) de datos personales previamente compartidos vía wallet a una Wallet-Relying Party.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0. Reutiliza el registro de RP de TS5 ([[ts-05-formatos-api-registro-rp]]) y TS6 ([[ts-06-conjunto-comun-info-rp]]), y descubre el canal a partir del `supportURI` del certificado de acceso de la WRP. Relacionada con [[access-certificates-y-registros]]. Base legal: Art. 5a(5)(a)(ix) eIDAS (implementado por 2024/2982) + GDPR Art. 17.

## Cómo funciona (lo real, no la teoría)
Versión 1.0 (2026-07-12, final). Objetivo: no crear interfaces técnicas nuevas, reutilizar las existentes de la WRP. Fuera de alcance: cómo la WRP procesa y ejecuta el borrado (paso 4).

**Requisitos (serie DATA_DLT):**
- DLT_01: los Wallet Providers garantizan que sus Wallet Units soporten los mecanismos de borrado.
- DLT_02: la Wallet Unit soporta al menos uno de: (a) abrir URL en navegador externo, (b) abrir borrador de email, (c) abrir app de teléfono para llamar a la WRP.
- DLT_03: el usuario puede seleccionar una WRP para la solicitud.
- DLT_05/06: las solicitudes se registran y son visibles en el dashboard de la wallet; cada entrada incluye al menos fecha/hora, WRP y atributos solicitados para borrado.
- DLT_07: antes de ejecutar, la WRP autentica al usuario o la solicitud (usando facilidades de autenticación/firma de la wallet cuando sea posible).
- DLT_08/09: el asunto del email debe indicar claramente que solicita erasure bajo Art. 17 GDPR de datos provistos vía wallet; el cuerpo debería indicar qué atributos borrar (o todos los compartidos).

**Interfaces (I1-I8):** I1 UI de wallet (log de transacciones e inicio de solicitud); I2 navegador de plataforma abriendo el `supportURI` de la WRP; I3 web app de la WRP; I4 interfaz de correo con `mailto:` prerellenado; I5 sistema de correo de la WRP; I6 interfaz de teléfono; I7 sistema telefónico de la WRP; I8 interfaz de identificación/firma de la wallet (basada en TS 119 472-2 y TS 119 432, a discreción de la WRP).

**Flujo:** (1) Descubrimiento: la wallet lee el `supportURI` del Subject Alternative Name del certificado de acceso de la WRP y detecta si es email, URL o teléfono. (2) Selección: muestra opciones o aplica preferencia guardada. (3) Invocación y logging: abre la app externa y registra. (4) Handling: la WRP procesa (fuera de alcance).

## Qué dice la norma vs qué hacemos nosotros
Pendiente de mapear a la UX de nuestra wallet/portal. Relevante para cumplimiento GDPR.

## Gotchas / cadáveres
- Se asume navegador siempre disponible en la plataforma; cliente de correo opcional.
- Se RECOMIENDA que las WRP registren un `supportURI` apuntando a un helpdesk o web de soporte.
- Inconsistencia menor de versión ETSI TS 119 475 en la spec (V1.2.1 citada en Sección 3.3 y Anexo V).
- No referencia OpenID, W3C, OpenAPI ni ISO 18013.

## Preguntas abiertas / sin confirmar
- Mecanismo concreto de autenticación de la solicitud (DLT_07) en cada canal.

## Estándares referenciados
- Legal: Reglamento (UE) 910/2014 (eIDAS) Art. 5a(5)(a)(ix); GDPR 2016/679 Art. 17; CIR (UE) 2024/2982 Art. 6 y Anexo II; CIR (UE) 2025/848 Art. 3,4,7,8 y Anexos I,II,IV,V; CIR 1352/2013 (EORI), 2022/1860 (LEI), 2021/1042 (EUID), 389/2012 (excise).
- ETSI: TS 119 411-8 V1.1.1 (2025-10, política de cert. de acceso WRP); [[etsi-119-475-rp-registration]] TS 119 475 V1.2.1; TS 119 472-2 V1.2.1 (interfaz wallet identificación/presentación); TS 119 432 V1.3.1 (firma remota).
- IETF: RFC 2119; RFC 5280 cl. 4.2.1.6 (SAN `uniformResourceIdentifier`).
- ISO: ISO 3166-1 alpha-2.
- Specs internas: [[ts-05-formatos-api-registro-rp]] TS5 y TS10.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts7-common-interface-for-data-deletion-request/
- Repositorio fuente: `docs/technical-specifications/ts7-common-interface-for-data-deletion-request.md`
- Material interno relacionado: [[ts-05-formatos-api-registro-rp]], [[ts-06-conjunto-comun-info-rp]], [[access-certificates-y-registros]]

---
tema: TS5 - Formatos comunes y API para información de registro de Relying Parties
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS5)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts5, relying-party, registro, api, openapi, openid4vp, etsi]
capa: curado
id: ts-05-formatos-api-registro-rp
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS5)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-06-conjunto-comun-info-rp }
  - { tipo: referencia, destino: ts-07-interfaz-borrado-datos }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
---

# TS5 - Specification of common formats and API for Relying Party Registration information

## En una frase
Define el modelo de datos, los formatos y la API REST (solo lectura, abierta) para la información de registro de las Wallet-Relying Parties (WRP) que exige el Reglamento eIDAS.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0. Es el núcleo del registro de RP: TS6 ([[ts-06-conjunto-comun-info-rp]]) define qué datos se registran y mapea cada ítem a la clase `WalletRelyingParty` de TS5; TS7 ([[ts-07-interfaz-borrado-datos]]) y TS8 lo complementan. Relacionada con [[etsi-119-475-rp-registration]], [[openid4vp]] y [[access-certificates-y-registros]].

## Cómo funciona (lo real, no la teoría)
Última versión en la tabla: 1.6.1 (2026-11-10) (desde 1.0 de 2025-06-13; 1.5 de 2026-08-20). Especifica el modelo de datos, formatos y API REST de la Relying Party Registration legible por máquina. Cubre: modelo de datos de WRP, sus servicios, usos previstos, atestaciones provistas e intermediarios; API común, abierta y de solo lectura para consultar registradores; protecciones del registro frente a abuso. No es spec de API de escritura (los métodos de escritura son informativos, en Anexo A.3).

**Formato y firma:** API REST descrita en OpenAPI, salida JSON; respuestas firmadas JWS (RFC 7515); métodos de lectura abiertos al público; direcciones físicas excluidas de las respuestas.

**Endpoints (solo GET desde v1.6):**
- `/wrp` con filtros (identifier, legal/trade name, serviceIdentifier, policy URL, entitlement, atestaciones provistas/solicitadas, intermediarios, campos de intended-use) combinables, con paginación por cursor.
- `/wrp/{identifier}` (o 404).
- `/wrp/check-intended-use` devuelve booleano firmado (FALSE si el uso está revocado).
- `/wrp/{identifier}/services/{serviceIdentifier}` devuelve el WRP padre solo con el servicio coincidente (o 404).
- Clientes deben percent-encode `+` en query (p.ej. `dc%2Bsd-jwt`).

**Reglas de datos:** `serviceIdentifier` único dentro de su WRP (no global); referencias cruzadas con triple `ServiceReference` (WRP id, service id, URI de registro); `isIntermediary` debe ser FALSE si hay `usesIntermediaries`; al menos uno de `supportURI`/`email`/`phone` por servicio; `status` ∈ {active, suspended, revoked}; EUID como identificador único por defecto; texto localizado en todas las lenguas oficiales de los EM aplicables; retención de datos 10 años (por CIR).

## Qué dice la norma vs qué hacemos nosotros
Relevante para el consumo de registros de RP en verificación. Pendiente de mapear.

## Gotchas / cadáveres
- Inconsistencia de versión ETSI en la propia spec: la lista de referencias cita TS 119 612 V2.4.1 pero el texto cita Anexo E de V2.3.1 para localización (a resolver).
- Protecciones recomendadas: CDN, gateway con rate-limiting, WAF, load balancing, caching, monitoring, segmentación. GET rate-limited por IP; registradores deben publicar límites de tasa y de complejidad de consulta (ejemplos como 3 llamadas/min, a validar en pruebas).

## Preguntas abiertas / sin confirmar
- Versión definitiva aplicable de ETSI TS 119 612 para localización.

## Estándares referenciados
- Legal: Reglamento (UE) 910/2014 (eIDAS) Art. 5b(11); CIR (UE) 2025/848 y su modificación 2026/1730; CIR 2021/1042 (BRIS); GDPR Art. 5(1)(b),(c) y 51.
- ETSI: [[etsi-119-475-rp-registration]] TS 119 475 V1.2.1; TS 119 612 (V2.4.1 / V2.3.1); EN 319 412-1 V1.6.1 ([[perfiles-certificado-etsi]]).
- IETF: RFC 7515 (JWS); RFC 5322; RFC 2806; RFC 3986.
- ISO: ISO 8601-1:2019; ISO 3166-1 alpha-2.
- OpenID/formatos: [[openid4vp]] OpenID4VP (Secc. 6.1, 6.3, 7.1, 7.2, Apéndice B); [[openid4vci]] OpenID4VCI (Apéndice A, vct/doctype); [[sd-jwt-vc]] SD-JWT VC e [[iso-18013-5-mdoc-mdl]] ISO mdoc (doctype).
- Tooling: OpenAPI 3.1 (YAML normativo); JSON Schema (A.1, normativo); XML Schema (A.4, informativo).
- Otros: ARF topics 6, 44, 52 y RPRC_12; SEMIC Style Guide 1.0.0 y Core Business Vocabulary 2.2.0; TS2, TS6, TS7, TS11.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts5-common-formats-and-api-for-rp-registration-information/
- Repositorio fuente: `docs/technical-specifications/ts5-common-formats-and-api-for-rp-registration-information.md`
- Material interno relacionado: [[ts-06-conjunto-comun-info-rp]], [[ts-07-interfaz-borrado-datos]], [[etsi-119-475-rp-registration]], [[openid4vp]]

---
tema: TS6 - Conjunto común de información de RP a registrar
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS6)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts6, relying-party, registro, identificadores, entitlements]
capa: curado
id: ts-06-conjunto-comun-info-rp
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS6)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-05-formatos-api-registro-rp }
  - { tipo: referencia, destino: ts-07-interfaz-borrado-datos }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
---

# TS6 - Common Set of Relying Party Information to be Registered

## En una frase
Define el conjunto mínimo común de datos que una Wallet-Relying Party debe aportar al registrarse bajo el marco EUDI, mapeando cada ítem a la clase `WalletRelyingParty` de TS5.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0. Es el "qué registrar" frente al "cómo" de TS5 ([[ts-05-formatos-api-registro-rp]]). Apunta a TS2, TS5, TS7 ([[ts-07-interfaz-borrado-datos]]) y TS8. Base en Art. 5b de eIDAS y CIR (UE) 2025/848 (Anexo I). Ver [[eidas2-reglamento]].

## Cómo funciona (lo real, no la teoría)
Última versión en la tabla: 1.2.2 (2026-08-20); la serie 1.2 se alinea con CIR (UE) 2026/1730. Cubre RP directas e intermediarios. Datos clave:
- **Nombre:** legal (persona jurídica) o nombre y apellidos (persona física); si no hay nombre oficial, se usa el trade name.
- **Trade name:** nombre reconocible por el usuario (`tradeName` / `serviceTradeName`).
- **Identificadores:** uno o más de los tipos listados (EORI, nº registro nacional, LEI, VAT, excise, referencia fiscal, EUID, o esquema nacional). EUID obligatorio si está disponible en el registro nacional. URIs definidas en TS2 (cl. 2.8.2) o ETSI TS 119 475 (Tabla 2). Para EORI/VAT/excise/fiscal/nacionales, prefijo de código país ISO 3166-1 alpha-2 (Grecia usa "EL").
- **Dirección y web:** dirección física del establecimiento y, si aplica, URL informativa.
- **Contacto:** al menos uno de web de soporte, teléfono o email (`supportURI` recomendado).
- **Descripción de servicio y datos:** por cada uso previsto, descripción del servicio, datos/atestaciones solicitados (nombre amigable y técnico, legible por máquina) y propósito.
- **Sector público:** indicar si es organismo del sector público.
- **Entitlements:** elegir entre diez valores definidos (p.ej. `Service_Provider`, `QEAA_Provider`, `Non_Q_EAA_Provider`, `PID_Provider`, y varios tipos de servicios de confianza cualificados/no); usar URIs normativas ETSI; proveedores EAA no cualificados pueden declarar sub-entitlements.
- **Atestaciones provistas:** solo para entitlements QEAA, Non-Q EAA, PUB-EAA o PID provider.
- **Intermediarios:** la RP que usa intermediario lo lista en `usesIntermediaries`; el intermediario lista las RP que sirve vía sus `serviceIdentifier` y mantiene esa lista con su registrador (cada atributo lo porta solo un lado de la relación).
- **Autoridad de supervisión:** el registro nacional debe guardar la autoridad de protección de datos competente y su contacto.

## Qué dice la norma vs qué hacemos nosotros
Pendiente de mapear al alta de nuestros verifiers/RP.

## Gotchas / cadáveres
- No referencia estándares ISO, OpenID ni W3C (solo legal, ETSI 119 475 e IETF RFC 2119).
- Erratas en la tabla de referencias de la spec: el Reglamento 1352/2013 se describe como de "formas de aplicación aduanera de PI" pero se usa para EORI (verificar contra fuente).

## Preguntas abiertas / sin confirmar
- Lista exacta y vigente de los diez entitlements y sus URIs normativas ETSI.

## Estándares referenciados
- Legal: Reglamento (UE) 910/2014 (eIDAS) Art. 3(6), 5a(5)(a)(x), 5b(1) y (10); Reglamento (UE) 2024/1183; Reglamento (UE) 2024/2982 Art. 7; Reglamento (UE) 389/2012 Art. 2(12).
- Actos de ejecución: CIR (UE) 2025/848 Art. 3(2) y Anexo I; CIR (UE) 2026/1730; CIR 1352/2013 (EORI); CIR 2022/1860 (LEI); CIR 2021/1042 (EUID, cl. 9).
- ETSI: [[etsi-119-475-rp-registration]] TS 119 475 V1.2.1 (2026-03).
- IETF: RFC 2119.
- Specs CE: TS2, [[ts-05-formatos-api-registro-rp]] TS5, [[ts-07-interfaz-borrado-datos]] TS7, TS8.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts6-common-set-of-rp-information-to-be-registered/
- Repositorio fuente: `docs/technical-specifications/ts6-common-set-of-rp-information-to-be-registered.md`
- Material interno relacionado: [[ts-05-formatos-api-registro-rp]], [[etsi-119-475-rp-registration]], [[eidas2-reglamento]]

---
tema: ETSI TS 119 615 — Procedimientos para usar e interpretar las Trusted Lists nacionales
estado: revisado
fuente: norma
version_norma: ETSI TS 119 615 V1.4.1 (2026-05)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trusted-lists, lotl, procedures, validacion, qualified, qscd, etsi, eudi]
capa: curado
id: etsi-119-615-trusted-lists-procedures
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 615 V1.4.1 (2026-05)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: etsi-119-602-trusted-list-datamodel }
  - { tipo: referencia, destino: modelo-confianza-eudi }
---

# ETSI TS 119 615 V1.4.1 — Procedimientos de uso e interpretación de Trusted Lists

## En una frase
Especifica, **como algoritmos**, cómo una relying party **usa e interpreta las Trusted Lists
nacionales (TL) de los Estados miembros** para validar salidas de servicios cualificados:
autenticar la LOTL y las TL, encontrar los servicios que casan con un certificado y **determinar
si un certificado es cualificado** (y para qué tipo) en una fecha dada.

## Contexto / dónde encaja
Es la cara **procedimental** de las trusted lists: donde [[etsi-119-612-trusted-lists]] y
[[etsi-119-602-trusted-list-datamodel]] definen el *formato*, esta TS define los *algoritmos de
consumo*. Imprescindible para el **verificador** del ecosistema ([[modelo-confianza-eudi]]) al
decidir la cualificación de un certificado. Verbatim (cláusula 1): *"specifies procedures for
using and interpreting EUMS national trusted lists when validating EU qualified trust service
outputs against them..."*

## Qué define (procedimientos clave de la cláusula 4)
- **4.0 Provisiones generales**: define algoritmos con **comportamiento conforme**; permite
  implementaciones alternativas si dan el mismo output; preconfigura **OJEU-Loc**,
  **OJEU-LOTL-Loc** y **OJEU-LOTL-Certs-Set** (localización del DOUE, URL del XML de la LOTL y
  conjunto de certificados del LOTLSO).
- **4.1 Autenticar la LOTL** (List Of Trusted Lists compilada por la CE): cadena de confianza
  desde el XML de la LOTL hasta los certificados LOTLSO publicados en el DOUE; maneja el
  mecanismo de **pivot LOTL** (rotación de localización/certificados sin nueva publicación DOUE).
- **4.2 Autenticar una TL de un EUMS** concreto.
- **4.3 Obtener servicios listados que casan con un certificado** (por country code, fecha/hora y
  service type identifier).
- **4.4 Determinación de certificado cualificado UE**: dice si un certificado **era QC en fecha
  y hora dadas y para qué tipo** (resultados `Not_Qualified`, `Not_Qualified_For_eSig`,
  `Not_Qualified_For_eSeal`, `Not_QWAC`, etc.).
- **4.5 Determinación de QSCD** y **4.6 Determinación de la cualificación del emisor** del token
  de servicio de confianza.

## Requisitos clave (cita verbatim corta)
- Equivalencia de implementaciones — GPR-4.0-01: *"Alternative implementations may be used
  provided that they shall produce the same output and main status indication when given the
  same set of input information."*
- Valor constitutivo de la TL — 4.1.1: *"It is the single formal source to verify that a claimed
  EU qualified trust service provider and the claimed EU qualified trust service it provides are
  indeed granted an EU qualified status by the competent EUMS body."*
- Tolerancia a fallo de https — GPR-4.0-03: *"whenever the validation of an https connection
  fails, implementations should refrain from stopping the processing [...] but should add an
  appropriate warning..."*
- Objetivo de 4.4 — 4.4.1: *"...allows determining whether a certificate is confirmed by the
  applicable EUMS trusted list to have been an EU qualified certificate at a specific date and
  time and for which type."*

## Qué dice la norma vs qué hacemos nosotros
- Nuestro verificador debe implementar (o delegar en una librería que implemente) la cadena
  LOTL → TL del EUMS → servicio que casa → determinación QC, **anclada a fecha/hora** de la firma,
  no al "ahora".
- El **pivot LOTL** implica que la localización y los certificados del LOTLSO **rotan**: no
  hardcodear el set de certificados; leerlos del primer tuple de 'Pointers to other TSLs' con
  Scheme territory "EU".

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- La validación es **a fecha/hora pasada** (Date-time input), clave para firmas antiguas: un
  certificado hoy caducado pudo ser QC cuando se firmó.
- **Preconfiguración por DOUE**: el ancla de confianza inicial sale de una publicación del DOUE
  (C 276), no de la propia LOTL; los valores NOTE del documento (`eu-lotl.xml`, URI de C276) son
  *ejemplos a fecha de publicación*, pueden cambiar.
- Un fallo de TLS al bajar una TL **no debe abortar** la validación: se añade warning y se sigue
  (GPR-4.0-03).
- Es TS V1.4.1 de 2026-05 y aún se apoya en **TS 119 612 / CID 2015/1505** para el formato de la
  TL; la convivencia con el modelo nuevo de [[etsi-119-602-trusted-list-datamodel]] está en
  transición.

## Preguntas abiertas / sin confirmar
- ¿El verifier-mdoc valida la cualificación **a la fecha de firma** o al momento actual?
- ¿Implementamos el seguimiento de **pivot LOTL** o fijamos certificados LOTLSO estáticos (riesgo
  al rotar)?

## Referencias
- Fuente oficial: ETSI TS 119 615 V1.4.1 (2026-05) — *Trusted lists; Procedures for using and
  interpreting European Union Member States national trusted lists*.
- Normas relacionadas: [[etsi-119-612-trusted-lists]], [[etsi-119-602-trusted-list-datamodel]],
  [[modelo-confianza-eudi]].
- Personas que saben de esto: (por asignar)

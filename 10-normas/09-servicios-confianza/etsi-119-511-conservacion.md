---
tema: ETSI TS 119 511 — Requisitos de política para TSP que prestan CONSERVACIÓN a largo plazo de firmas/datos
estado: revisado
fuente: norma
version_norma: ETSI TS 119 511 v1.1.1 (2019-06)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, tsp, etsi, 119511, conservacion, preservation, firma, evidencia, eidas, servicios-confianza]
capa: curado
id: etsi-119-511-conservacion
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 511 v1.1.1 (2019-06)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-401 }
  - { tipo: referencia, destino: etsi-319-422-timestamp-protocolo }
  - { tipo: referencia, destino: etsi-319-421-timestamp-tsp }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: etsi-119-441-validacion-tsp }
---

# ETSI TS 119 511 — Requisitos de política para TSP que prestan conservación a largo plazo de firmas/datos

## En una frase
Fija los **requisitos de política y seguridad** del TSP que ofrece **conservación a largo
plazo** (preservation) de firmas digitales y de datos en general usando técnicas de firma
digital (firmas, sellos de tiempo, registros de evidencia), de modo que una firma siga
siendo validable y su estado de validez se mantenga aunque caduque el certificado o el
algoritmo quede obsoleto.

## Contexto / dónde encaja
Es un **servicio de confianza de eIDAS 2 adyacente al wallet**. Se apoya en [[etsi-319-401]]
(base de todo TSP) y usa como ladrillos los sellos de tiempo de
[[etsi-319-422-timestamp-protocolo]] / [[etsi-319-421-timestamp-tsp]] y la validación de
[[creacion-validacion-en-319-102-1]]. Es la hermana "a largo plazo" de
[[etsi-119-441-validacion-tsp]]: mientras aquella dice si una firma es válida ahora, esta
conserva la prueba de que lo era. El anexo A cubre el **servicio cualificado de conservación**
del art. 34 de eIDAS.

## Alcance (cláusula 1)
> "The present document builds on the general policy requirements specified in ETSI EN 319
> 401 [1], specifies policy and security requirements for trust service providers providing
> long-term preservation of digital signatures and of general data, i.e. signed data or
> unsigned data, using digital signature techniques."

Aborda dos casos: (1) conservar en el tiempo la **capacidad de validar** una firma y su
**estado de validez**, más una prueba de existencia del dato firmado tal como estaba al
enviarlo, aun si luego se compromete la clave o el algoritmo; y (2) proveer **prueba de
existencia** de objetos digitales, firmados o no. Cubre distintas estrategias de servicio
(con/sin/temporal almacenamiento), y los requisitos aplicables dependen de la estrategia
elegida.

## Estructura
Requisitos con prefijos `OVR-*` (general, muchos heredados de 319 401), `PRP-*` (protocolo
de conservación). Se etiquetan por estrategia/objetivo con marcadores entre corchetes:
- **[WST]** con almacenamiento · **[WOS]** sin almacenamiento · **[WTS]** almacenamiento
  temporal.
- **[PDS]** preservación de firmas digitales · **[PGD]** datos generales · **[PDS+PGD]**
  combinado · **[AUG]** aumento de evidencias de conservación aportadas.

Bloques: cláusula 4 (modelo funcional, perfiles y política de evidencia), 5-7 (políticas,
prácticas, gestión y operación; 7.15 aumento de evidencias), 8 (protocolo y notificación),
9 (proceso de conservación), anexo A (servicio cualificado art. 34).

## Requisitos normativos clave
- **Objetivo de preservación de firma** (9.3): `OVR-9.3-03 [PDS]` "To extend the ability to
  validate a digital signature and to maintain its validity status, the preservation service
  shall, at the minimum, provide a proof of existence of the signature and of the validation
  data needed to validate the signature using digital signature techniques (digital
  signatures, time-stamps, evidence records)."
- **Recolección de datos de validación** (9.3): `OVR-9.3-01 [PDS][PDS+PGD]` si el cliente no
  los aporta, "the preservation service shall make its best efforts to collect and verify the
  validation data according to the signature validation policy supported by the preservation
  profile."
- **Formato de las evidencias** (9.2): `OVR-9.2-01` si se usa sello de tiempo "it shall
  conform to IETF RFC 3161 ... updated by IETF RFC 5816"; `OVR-9.2-02` debería conformar al
  perfil de EN 319 422; `OVR-9.2-03` si se usa registro de evidencia "shall conform to IETF
  RFC 4998 ... or IETF RFC 6283."
- **Almacenamiento según estrategia** (9.1): `OVR-9.1-01 [WOS][WTS]` sin/temporal
  almacenamiento "should not store the data to be preserved after the evidence has been
  created."
- **Notificación de obsolescencia** (8.2): `OVR-8.2-02 [CONDITIONAL]` si la política de
  evidencia referenciada en un perfil activo "is considered to become insecure, the
  preservation service shall notify its subscribers" del riesgo específico.
- **Servicio cualificado (anexo A, art. 34)**: `OVR-A-02 [PDS][PDS+PGD]` debe conservar "all
  information needed to check the qualification status of the electronic signature or seal
  that would not be publicly available until the end of the preservation period"; `OVR-A-03`
  los sellos de tiempo de la evidencia "should be provided by a qualified TSA"; `OVR-A-04`
  exige un identificador de servicio conforme a TS 119 612 para localizarlo en la trusted
  list del EUMS.

## Qué acto EUDI/eIDAS la referencia
- **CIR (UE) 2025/1946** — acto de ejecución sobre el **servicio cualificado de conservación**
  de firmas/sellos electrónicos cualificados bajo eIDAS 2. TS 119 511 (con su anexo A, ligado
  al art. 34 del Reglamento) es la norma técnica de política y seguridad de referencia. Es un
  servicio **adyacente** al wallet, no un componente de este.

## Qué dice la norma vs qué hacemos nosotros
- Norma de **servicio/organización TSP**. En EUDI no operamos un servicio de conservación;
  el ecosistema del wallet usa presentaciones de corta vida (mdoc/SD-JWT VC), no conservación
  AdES a décadas.
- Relevancia indirecta: cualquier flujo que exija prueba de existencia o validez de larga
  duración (p. ej. archivado legal de firmas sobre documentos) recaería en un PSP conforme a
  esta TS.

## Gotchas / cadáveres
- El servicio puede recibir **solo un hash** del dato firmado (`OVR-9.3-05`): en ese caso solo
  conserva el hash y no puede garantizar que corresponda al documento (`OVR-9.3-07`); la
  responsabilidad del vínculo es del cliente.
- Versión en la fuente: **v1.1.1 (2019-06)** — es anterior a eIDAS 2; el acto 2025/1946 la
  reutiliza como referencia técnica. Vigilar revisiones posteriores.
- "Conservación" aquí es criptográfica (evitar que la firma deje de ser validable), **no** es
  migración de formato ni anti-obsolescencia del visor: eso queda explícitamente fuera.

## Preguntas abiertas / sin confirmar
- Si 2025/1946 fija una versión concreta de TS 119 511 o remite a la última; confirmar si hay
  una v1.2.x más reciente adoptada por el acto.

## Referencias
- Fuente oficial: ETSI TS 119 511 v1.1.1 (2019-06), "ESI; Policy and security requirements
  for TSP providing long-term preservation of digital signatures or general data using
  digital signature techniques". https://www.etsi.org/deliver/etsi_ts/119500_119599/119511/
- Acto EUDI/eIDAS: CIR (UE) 2025/1946 (conservación cualificada, art. 34 eIDAS).
- Fichas relacionadas: [[etsi-319-401]], [[etsi-319-421-timestamp-tsp]],
  [[etsi-319-422-timestamp-protocolo]], [[etsi-119-441-validacion-tsp]],
  [[creacion-validacion-en-319-102-1]].
- Personas que saben de esto: "(por asignar)".

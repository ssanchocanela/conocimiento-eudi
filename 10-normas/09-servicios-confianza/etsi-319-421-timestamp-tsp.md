---
tema: ETSI EN 319 421 — Requisitos de política y seguridad para TSP que emiten SELLOS DE TIEMPO
estado: revisado
fuente: norma
version_norma: ETSI EN 319 421 v1.3.1 (2025-07)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, tsp, etsi, 319421, timestamp, tsa, tsu, utc, eidas, servicios-confianza]
capa: curado
id: etsi-319-421-timestamp-tsp
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 421 v1.3.1 (2025-07)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-422-timestamp-protocolo }
  - { tipo: referencia, destino: etsi-319-401 }
  - { tipo: referencia, destino: etsi-119-511-conservacion }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
---

# ETSI EN 319 421 — Requisitos de política y seguridad para TSP que emiten sellos de tiempo

## En una frase
Fija los **requisitos de política y seguridad** que debe cumplir una **Autoridad de Sellado
de Tiempo** (TSA): cómo genera y protege las claves de sus unidades de sellado (TSU), cómo
mantiene su reloj sincronizado con UTC y qué garantías da al emitir sellos de tiempo. Es la
cara de "política/operación"; el formato del token lo define
[[etsi-319-422-timestamp-protocolo]].

## Contexto / dónde encaja
Es un **servicio de confianza de eIDAS 2 adyacente al wallet**. Se apoya en [[etsi-319-401]]
(base de todo TSP), de la que hereda las cláusulas 5-7 (riesgo, prácticas, personal, acceso,
cripto, seguridad física/operación). Los sellos que emite se usan como ladrillos en
conservación [[etsi-119-511-conservacion]] y en validación de firmas de larga duración
[[creacion-validacion-en-319-102-1]]. El perfil técnico del token y del protocolo es la
norma hermana [[etsi-319-422-timestamp-protocolo]].

## Alcance (cláusula 1)
> "The present document specifies policy and security requirements relating to the operation
> and management practices of TSPs issuing time-stamps."

Los sellos pueden usarse en soporte de firmas digitales o para cualquier aplicación que
necesite probar que un dato existía antes de un instante. **No** especifica el protocolo de
acceso a las TSU (eso es EN 319 422, vía RFC 3161/5816) ni cómo evaluar la conformidad (eso
es EN 319 403-1).

## Estructura
Requisitos con prefijos por bloque: `OVR-*` (general/política, muchos heredados de 319 401),
`TIS-*` (requisitos particulares de sellado: claves de TSU y emisión/sincronización).
Define **una** política: la **Best practices Time-Stamp Policy (BTSP)**, con precisión de 1
segundo o mejor. Bloques: cláusula 5 (políticas e identificación), 6 (prácticas, obligaciones
TSA), 7 (gestión y operación: 7.6 controles criptográficos de la TSU, 7.7 sellado y
sincronización, 7.14 terminación).

## Requisitos normativos clave
- **Una política identificable** (5.1/5.2): `OVR-5.1-02 [CONDITIONAL]` si la TSA define su
  propia política "it shall incorporate or further constrain the requirements identified in
  the present document"; `OVR-5.2-01A` debe incluir el OID de la BTSP en la política de sello
  y en el disclosure statement para declarar conformidad.
- **Claves de la TSU en HSM** (7.6.2): `TIS-7.6.2-03` la generación de las claves de firma
  "shall be carried out within a secure cryptographic device" certificado a EAL 4+ (ISO/IEC
  15408) o ISO/IEC 19790 / FIPS 140-2 o 140-3 nivel 3; `TIS-7.6.2-08` "A TSU shall have a
  single time-stamp signing key active at a time."
- **Clave dedicada y bajo doble control** (7.6.2/7.7.1): `TIS-7.6.2-01` la generación "shall
  be undertaken in a physically secured environment ... under, at least, dual control";
  `TIS-7.7.1-08` "The time-stamp shall be signed using a key generated exclusively for this
  purpose."
- **Conformidad con el perfil del token** (7.7.1): `TIS-7.7.1-01` "Time-stamps shall conform
  to the time-stamp profile as defined in ETSI EN 319 422 [5]."
- **Tiempo trazable a UTC** (7.7.1): `TIS-7.7.1-04` los valores de tiempo "shall be traceable
  to at least one of the real time values distributed by a UTC(k) laboratory";
  `TIS-7.7.1-07 [CONDITIONAL]` si el reloj se detecta fuera de la precisión declarada
  "time-stamps shall not be issued."
- **Precisión y parada ante desviación** (7.7.2): `TIS-7.7.2-03` "The declared accuracy shall
  be of 1 second or better."; `TIS-7.7.2-06 [CONDITIONAL]` si el tiempo deriva o salta fuera
  de sincronía con UTC "the TSU shall stop time-stamp issuance." Incluye gestión de
  **leap second** (`TIS-7.7.2-07/08/09`).
- **Caducidad de la clave privada** (7.6.7): `TIS-7.6.7-06` "The TSU private keys shall not be
  used beyond their expiration date."; `TIS-7.6.7-04` la validez de la privada debe ser más
  corta que la del certificado público (ej.: `privateKeyUsagePeriod`).

## Qué acto EUDI/eIDAS la referencia
- **CIR (UE) 2025/1929** y **CIR (UE) 2025/2532** — actos de ejecución sobre **servicios
  cualificados de sellado electrónico de tiempo** bajo eIDAS 2. EN 319 421 es la norma de
  política/seguridad de la TSA; EN 319 422 (ficha hermana) aporta el perfil técnico del token
  y el protocolo. Servicio **adyacente** al wallet.

## Qué dice la norma vs qué hacemos nosotros
- Norma de **operación de TSA**, no de formato de credencial. En EUDI no operamos una TSA
  propia; cuando necesitamos un sello de tiempo cualificado se consume de un TSP externo
  listado en la trusted list.
- Relevancia: entender estas garantías (clave dedicada, parada ante desincronía, trazabilidad
  UTC) es lo que justifica confiar en el `genTime` de un token de terceros al construir
  evidencias de larga duración.

## Gotchas / cadáveres
- Versión en la fuente: **v1.3.1 (2025-07)** — rama 1.3.x alineada con eIDAS 2; cita FIPS
  140-2/140-3 y avisa de que los módulos 140-2 pasan a histórico ~21 sep 2026.
- "accuracy 1 second or better" es el **mínimo** de la BTSP; si la TSA ofrece mejor precisión
  (`OVR-5.1-03`) debe declararla en el disclosure y en cada sello afectado.
- El sello se firma con una clave **exclusiva** de sellado (`TIS-7.7.1-08`): no se reutiliza
  la clave de otra función del TSP.

## Preguntas abiertas / sin confirmar
- Reparto exacto entre 2025/1929 y 2025/2532 respecto a timestamping: confirmar cuál fija los
  requisitos de servicio y cuál el perfil/formato, y a qué versión de la EN remiten.

## Referencias
- Fuente oficial: ETSI EN 319 421 v1.3.1 (2025-07), "ESI; Policy and Security Requirements
  for Trust Service Providers issuing Time-Stamps".
  https://www.etsi.org/deliver/etsi_en/319400_319499/319421/
- Actos EUDI/eIDAS: CIR (UE) 2025/1929 y CIR (UE) 2025/2532 (sellado cualificado de tiempo).
- Fichas relacionadas: [[etsi-319-401]], [[etsi-319-422-timestamp-protocolo]],
  [[etsi-119-511-conservacion]], [[creacion-validacion-en-319-102-1]].
- Personas que saben de esto: "(por asignar)".

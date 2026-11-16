---
tema: Caso de uso — Identificación en escenarios de proximidad
estado: borrador
fuente: "CE Use case manual: identification in proximity scenarios"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, proximidad, presencial, iso-18013-5, iso-18013-7, nfc, ble, supervised, unsupervised]
capa: curado
id: caso-identificacion-proximidad
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — Identification in proximity scenarios Manual (digital-building-blocks, pág. 930451396)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: referencia, destino: caso-mdl }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: usa, destino: iso-18013-7-presentacion-online }
  - { tipo: usa, destino: openid4vp }
  - { tipo: usa, destino: siopv2-y-client-auth }
  - { tipo: usa, destino: openid4vci }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Identificación en escenarios de proximidad

## En una frase
Uso de la EUDI Wallet para **interacciones presenciales** (cara a cara) que exigen fuerte garantía de
identidad: el usuario presenta su ID digital (potencialmente un PID con **foto** vinculada) por comunicación
segura **dispositivo-a-dispositivo**, en modo **supervisado** (operador humano) o **no supervisado** (kiosco).

## User journey (según el manual)
- **Supervisado** (check-in de hotel): el recepcionista pide identificación con un verificador que genera un
  **QR**; el usuario lo escanea con la wallet; revisa que se piden nombre, DoB, nacionalidad y **foto**, y
  confirma con PIN/biometría; el verificador valida y muestra la foto al recepcionista para cotejo.
- **No supervisado** (puertas de seguridad de aeropuerto): la pantalla pide un ID digital con foto; la wallet
  **verifica la autenticidad del proveedor**, el usuario revisa los datos y la puerta concede acceso.

## Atestación y formato
- Atributos **PID** (nombre, DoB, o claims derivados tipo "18+") u otras atestaciones, con **selective
  disclosure**.
- Proximidad: **ISO/IEC 18013-5** (mdoc sobre **NFC/BLE**); presentación remota: **ISO/IEC 18013-7** /
  **ISO 23220-4** (ver [[iso-18013-5-mdoc-mdl]], [[iso-18013-7-presentacion-online]]).
- Protocolos: **OID4VP**, **SIOPv2**, **OID4VCI** (ver [[openid4vp]], [[siopv2-y-client-auth]], [[openid4vci]]).
  El **ARF** fija los pasos de validación de firma/certificado y las comprobaciones de revocación.

## Base legal (verbatim del manual)
- "En esta etapa, **no hay un acto legal de la UE dedicado exclusivamente** a la identificación en
  proximidad." El fundamento está embebido en el **marco general eIDAS 2** (obligación de emitir/reconocer
  wallets a finales de 2026; papel de los *service provider certificates* y las *trusted lists*).
- Anclaje general: **Reglamento (UE) 2024/1183** → [[reg-2024-1183]]. *(La página no cita Implementing
  Regulations numeradas.)*

## Estado / gobernanza
- La **mDL** es el ejemplo más consolidado de identificación en proximidad (pilotada por **POTENTIAL** y
  **NOBID**). Pilotos: check-in de hotel, verificación de edad en retail, experimentos de control fronterizo.
  Demuestran NFC/BLE de corto alcance, flujos supervisado/no supervisado y **capacidad offline**.
- Gobernanza: *trusted lists* y *service provider certificates* para autenticar verificadores; issuers
  registrados (registro de población / ministerio o TSP designados).

## Procedencia
CE — *Identification in proximity scenarios Manual*, `.../pages/930451396/...`. Consultado 2026-11-16.

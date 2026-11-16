---
tema: Caso de uso — Digital Travel Credential (DTC)
estado: borrador
fuente: "CE Use case manual: travel credentials (DTC)"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, dtc, viaje, icao-9303, 23220-2, emrtd, eu-lisa, fronteras]
capa: curado
id: caso-dtc-travel
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — Digital Travel Credential Manual (digital-building-blocks, pág. 930451772)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Digital Travel Credential (DTC)

## En una frase
El **DTC** es la representación digital de un documento de viaje (pasaporte, DNI…) con casi la misma
información que el chip físico, almacenada en la wallet; un **Traveller Router** recoge y verifica los datos
de viaje y los reenvía a las autoridades fronterizas para **pre-screening**.

## User journey (según el manual)
- **Emisión escaneando el documento físico**: el usuario escanea el pasaporte/DNI con la **EU Digital Travel
  app** (emisor: **eu-LISA** vía la app), que lee y verifica los *data groups* y emite el DTC a la wallet.
- **Emisión por la autoridad**: el usuario lo solicita directamente a la autoridad emisora del EM (pasaportes/
  policía), que lo emite.
- **Presentación**: antes de salir, el usuario envía DTC + datos de viaje (nº de vuelo, fecha) al **Traveller
  Router**, que los reenvía a la autoridad fronteriza para pre-screening; las comprobaciones finales se
  completan en frontera.

## Atestación y formato
- DTC como **electronic attestation of attributes**; contiene datos equivalentes al chip del **eMRTD**.
- Usa **ICAO 9303** e **ISO/IEC TS 23220-2:2024** para estructura de datos y pruebas criptográficas, sobre
  **PKI** de pasaportes/DNI. *(Estos estándares no tienen aún nodo propio en el corpus; se citan aquí.)*

## Base legal (verbatim del manual — propuestas)
- **COM/2024/670 final**: propuesta de Reglamento que establece la **EU Digital Travel application**.
- **COM/2024/671 final**: propuesta de Reglamento del Consejo sobre emisión y estándares técnicos de DTC
  basados en documentos de identidad.
- Anclaje general del ecosistema: **Reglamento (UE) 2024/1183** → [[reg-2024-1183]].

## Estado / gobernanza
- "Los DTC **no están actualmente en uso** en ningún Estado miembro." Pilotado por **EWC** (concluido);
  WeBuild y Aptitude construyen sobre sus hallazgos.
- "La **EU Digital Travel app** se prevé operativa a **finales de 2030**." Uso voluntario; los EM quedarán
  obligados a aceptar DTCs una vez adoptada la legislación y disponible la solución técnica común.
- Gobernanza: **eu-LISA**, autoridades emisoras de pasaportes/DNI, *border authorities*, **Traveller Router**
  (intermediario seguro), *trusted lists* / PKI.

## Procedencia
CE — *Digital Travel Credential Manual*, `.../pages/930451772/Travel+Credentials`. Consultado 2026-11-16.

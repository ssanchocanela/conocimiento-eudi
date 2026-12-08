---
tema: CCN-STIC-2024 — Registro de riesgos del Esquema de Certificación de la EUDI Wallet
estado: revisado
fuente: "CCN-STIC-2024 «Esquema Nacional de Certificación de la Cartera Europea de Identidad Digital. Registro de riesgos» (CCN)"
version_norma: "v05 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, riesgos, amenazas, registro-riesgos, es]
capa: curado
id: ccn-stic-2024-registro-riesgos
node_type: Lista
in_force: true
provenance: { instrumento: "CCN-STIC-2024 v05 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: ccn-stic-2020-certificacion-eudiw }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2023-objeto-ciberseguridad }
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: rd-311-2022-ens }
requisitos:
  - { id: "2", en_vigor: true, enunciado: "[informativo] catálogo base de 14 riesgos de nivel alto (R1-R14) + 3 riesgos de sistema (SR1-SR3); cada componente recibe una relevancia (Baja/Media/Alta/Muy alta) por riesgo" }
  - { id: "3.2", en_vigor: true, enunciado: "las claves privadas no abandonan el perímetro seguro del WSCD; entorno aislado y resistente a manipulación (por remisión a CCN-STIC-2023)" }
  - { id: "5.3", en_vigor: true, enunciado: "en la presentación de atributos ante una parte usuaria, la vigilancia (R14: identificadores persistentes, sobre-divulgación, correlación) es el riesgo más característico" }
  - { id: "7", en_vigor: true, enunciado: "[informativo] anexo de amenazas a las carteras (TR1-TR133), selección no exhaustiva; el proveedor responde solo de los componentes dentro de su ámbito de certificación" }
---

# CCN-STIC-2024 — Registro de riesgos

## En una frase
**Catálogo de riesgos y amenazas** del ecosistema EUDI: relaciona cada subesquema, componente y **flujo funcional** con los riesgos aplicables (R1‑R14) y sus amenazas (TT, TR), para fundamentar los requisitos de las demás piezas.

## Por qué importa al ecosistema EUDI
- Es la base de criticidad: aquí se justifica **por qué** WSCA/WSCD son críticos y por qué un flujo (p. ej. presentación ante una RP) exige ciertos controles. Alimenta la metodología de evaluación y el reconocimiento de certificados de esquemas ya reconocidos.

## Qué contiene
- **§2 Catálogo base (Tabla 1)**: 14 riesgos de nivel alto — R1 identidad existente, R2 identidad falsa, R3 atributos falsos, R4 usurpación, R5 robo de datos, R6 divulgación, R7 manipulación, R8 pérdida, R9 transacción no autorizada, R10 manipulación de transacción, R11 repudio, R12 divulgación de datos de transacción, R13 interrupción del servicio, R14 vigilancia — más riesgos de sistema SR1 (vigilancia integral), SR2 (reputación) y SR3 (incumplimiento normativo).
- **§3 Subesquema de Cartera**: riesgos por componente (WSCA/ACSC, WSCD/DCSC, Wallet Application/Instance, plataforma/dispositivo, servicio de provisión/gestión/operación), cada uno con relevancia por riesgo.
- **§4 Subesquema eID**: on‑boarding y provisión/gestión de identidad.
- **§5 Flujos funcionales de referencia**: provisión inicial de la Wallet Unit; obtención de una EAA; presentación de atributos ante una parte usuaria.
- **§6 Amenazas técnicas (TT1‑TT5)**: físicas, errores/configuración, recursos poco fiables, averías/cortes, acciones malintencionadas (MITM, phishing, fuerza bruta, cadena de suministro, malware…).
- **§7 Amenazas a las carteras (TR1‑TR133)**: catálogo detallado agrupado por riesgo (identidad falsa, vinculación PID‑Wallet incorrecta, atributos falsos, robo/exportación de claves del WSCD, usurpación, transacciones no autorizadas, etc.).

## Puntos clave
- Patrón por componente: la **WSCA** controla/invoca el uso de claves (muy alta en R4/R6/R9/R10); el **WSCD** protege las claves (muy alta en R4‑R7: extracción/clonación); la **App** gestiona PID/atributos/consentimiento (muy alta también en **R14 vigilancia**); el **servicio de provisión** no toca el PID pero sí datos técnicos/ciclo de vida (R4/R7/R9/R13).
- Flujo de **presentación**: el riesgo estelar es **R14 (vigilancia)** — identificadores persistentes y correlación entre partes usuarias.
- Es **catálogo**, no norma: casi todas las exigencias están **por remisión a CCN‑STIC‑2023**; las relevancias son valoración del CCN para este documento.
- Nomenclatura ES: **ACSC** = WSCA y **DCSC** = WSCD (versión española del Anexo I del RE (UE) 2024/2981).

## Relación con la serie
Anexo de riesgos de [[ccn-stic-2020-certificacion-eudiw]]; se apoya en [[ccn-stic-2021-alcance-certificacion]] (subesquemas) y remite a [[ccn-stic-2023-objeto-ciberseguridad]] para los requisitos concretos.

## Enganche con el corpus
- Base legal: [[implementing-acts-mapa]] (RE 2024/2981 Anexo I; 2024/1183).
- Seguridad: [[rd-311-2022-ens]].

## Procedencia
CCN‑STIC‑2024 v05 (noviembre de 2026), CCN, **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)**; catálogo de riesgos del CCN (selección no exhaustiva). Las relevancias y la lista TR no son del Anexo I del RE 2024/2981 literal, sino valoración del CCN. Verificar el texto vigente antes de citar.

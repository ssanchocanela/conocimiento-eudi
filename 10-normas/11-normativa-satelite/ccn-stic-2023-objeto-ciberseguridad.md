---
tema: CCN-STIC-2023 — Objeto de la Evaluación de Ciberseguridad (WSCA, WSCD, Wallet Instance)
estado: revisado
fuente: "CCN-STIC-2023 «... Objeto de la Evaluación de la Conformidad de Ciberseguridad» (CCN)"
version_norma: "v05 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, ciberseguridad, wsca, wscd, wallet-instance, toe, cra, es]
capa: curado
id: ccn-stic-2023-objeto-ciberseguridad
node_type: Concepto
in_force: true
provenance: { instrumento: "CCN-STIC-2023 v05 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: ccn-stic-2022-eval-ciberseguridad }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2024-registro-riesgos }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: ts-03-wallet-unit-attestation }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: implementing-acts-mapa }
requisitos:
  - { id: "2.3.5", en_vigor: true, enunciado: "WSCA: certificación EUCC AVA_VAN.5 o CC nacional EAL4+ AVA_VAN.5, con el PP de WSCA; AVA_VAN.2 solo si actúa como proxy sin acceso a activos críticos" }
  - { id: "2.4.5", en_vigor: true, enunciado: "WSCD: certificación EUCC/CC AVA_VAN.5 con PP EN 419221-5 (también BSI-CC-PP-0084/-0117/-0104-2019); resistencia a atacante de potencial alto" }
  - { id: "2.5.6", en_vigor: true, enunciado: "aplicación de cartera (Wallet Instance): nivel Sustancial; producto CPSTIC + LINCE o PP EN 17640 (FiT CEM) con declaración de seguridad" }
  - { id: "2.6.6", en_vigor: true, enunciado: "plataforma/dispositivo: nivel Sustancial; EUCC según CCN-STIC-140 Anexo M.1 (NIAP MDF o CCN-PP-TP_EAL2), o EAL2 con declaración ETSI TS 103 932-1/103 732-1/-2" }
  - { id: "2.1", en_vigor: true, enunciado: "todos los productos de la cartera son 'productos con elementos digitales' del CRA; el proveedor aporta al OEC un mapeo certificados↔CRA" }
  - { id: "2.7.2", en_vigor: true, enunciado: "la Wallet Unit Attestation (WUA) solo se emite si la certificación de Aplicación, WSCA, WSCD y plataforma está vigente" }
  - { id: "2.7.1", en_vigor: true, enunciado: "los servicios gestionados se operan desde sistema ENS categoría Alta con SGSI, sin exclusiones de alcance" }
  - { id: "2.2", en_vigor: true, enunciado: "neutralidad arquitectónica (modelos local/integrado, híbrido/distribuido, remoto/centralizado); límites del TOE y supuestos de confianza documentados" }
---

# CCN-STIC-2023 — Objeto de la Evaluación de Ciberseguridad (TOE)

## En una frase
Describe **qué se evalúa** en la dimensión de ciberseguridad: los **objetos de evaluación (TOE)** —WSCA, WSCD, Aplicación de la Cartera y plataforma/dispositivo— con sus funciones de seguridad, dependencias, **evidencias** y **nivel/perfil de certificación** exigido, más los servicios gestionados.

## Por qué importa al ecosistema EUDI
- Es la pieza más técnica y la más citada por las demás: traduce "certificar la wallet" en requisitos concretos por componente (p. ej. **WSCD con PP EN 419221‑5 y AVA_VAN.5**, **App Sustancial con LINCE/EN 17640**). Imprescindible para diseñar la arquitectura criptográfica de un despliegue y preparar las evidencias.

## Objetos de evaluación (TOE)
| Componente | Qué es | Criticidad / nivel | Certificación exigida |
|---|---|---|---|
| **WSCA** (Wallet Secure Cryptographic Application) | gestiona activos críticos y opera las primitivas por delegación en el WSCD | **crítico · Alto** | EUCC AVA_VAN.5 / CC EAL4+ AVA_VAN.5; PP de WSCA. Remoto: EN 419241‑2 + EN 419221‑5 |
| **WSCD** (Wallet Secure Cryptographic Device) | dispositivo resistente a manipulación; protege claves y ejecuta cripto | **crítico · Alto** | EUCC/CC AVA_VAN.5; PP **EN 419221‑5** |
| **Aplicación / Wallet Instance** | orquesta UI, onboarding, ciclo de vida de credenciales | **no crítico · Sustancial** | CPSTIC + LINCE, o PP **EN 17640** (FiT CEM) |
| **Plataforma/dispositivo** | SO y elementos seguros (eSE/eSIM) donde corre la App | **no crítico · Sustancial** | EUCC (CCN‑STIC‑140 MDF) o EAL2 + ETSI TS 103 732 |

- Las **claves privadas nunca salen** del WSCD; la WSCA no puede operar sin WSCD.
- **Servicios gestionados (§2.7)**: provisión/gestión/operación de la Wallet Unit (incluida la emisión de **WUA**), on‑boarding (ETSI TS 119 461) y provisión del PID (FprCEN/TS 18098) — todos sobre **ENS categoría Alta**.

## Modelos de arquitectura (§2.2)
- **Local/integrado**: WSCA+WSCD en el dispositivo (tarjeta, eSE/eSIM).
- **Híbrido/distribuido**: WSCD remoto; se evalúa la interfaz local‑remota (autenticación mutua, E2E, anti‑MITM).
- **Remoto/centralizado**: WSCA+WSCD en infraestructura remota (ENS Alta); la evaluación de producto puede limitarse al cliente.
- El esquema exige **neutralidad arquitectónica** y seguridad extremo a extremo coherente; una Wallet Unit puede usar varias WSCA/WSCD.

## Puntos clave
- **Evidencias por componente**: diseño, acceso al **código fuente** (incluso si es abierto), SFR/objetivos, pruebas funcionales y de penetración, análisis de vulnerabilidades, procedimientos de configuración/actualización, evidencia de integridad (attestation).
- **Separación de datos** argumentada por dominios (identidad, atributos, credenciales, claves, logs).
- **CRA**: todos los productos son "productos con elementos digitales"; se aporta mapeo certificados↔CRA; los certificados pueden sustentar la presunción de conformidad.
- **No duplicación**: el OEC verifica/integra evidencias y certificados base, no los repite.

## Relación con la serie
Es el "qué se evalúa" de la dimensión ciberseguridad: lo usa [[ccn-stic-2022-eval-ciberseguridad]] (el "cómo"), toma la criticidad de [[ccn-stic-2024-registro-riesgos]] y el alcance de [[ccn-stic-2021-alcance-certificacion]].

## Enganche con el corpus
- Confianza/PKI: [[perfiles-certificado-etsi]], [[modelo-confianza-eudi]], [[ts-03-wallet-unit-attestation]] (WUA).
- Base legal: [[implementing-acts-mapa]] (RE 2024/2981 art. 2/11/13 y Anexo IV; CRA 2024/2847; EUCC 2024/482).

## Procedencia
CCN‑STIC‑2023 v05 (noviembre de 2026), CCN, **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)**; doctrina del CCN. El propio documento tiene alguna inconsistencia menor de referencias (p. ej. art. 11 vs. 13 del RE 2024/2981 en las tablas de vulnerabilidades); verificar el texto del CCN antes de citar una cláusula concreta.

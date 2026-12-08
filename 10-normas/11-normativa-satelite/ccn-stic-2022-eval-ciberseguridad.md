---
tema: CCN-STIC-2022 — Evaluación de la Conformidad de Ciberseguridad de la EUDI Wallet
estado: revisado
fuente: "CCN-STIC-2022 «Esquema Nacional de Evaluación de la Conformidad de Ciberseguridad de la Cartera Europea de Identidad Digital» (CCN)"
version_norma: "v05 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, ciberseguridad, eucc, common-criteria, niveles-garantia, ens, es]
capa: curado
id: ccn-stic-2022-eval-ciberseguridad
node_type: Proceso
in_force: true
provenance: { instrumento: "CCN-STIC-2022 v05 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: ccn-stic-2020-certificacion-eudiw }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2023-objeto-ciberseguridad }
  - { tipo: referencia, destino: rd-311-2022-ens }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: implementing-acts-mapa }
requisitos:
  - { id: "2.2", en_vigor: true, enunciado: "la evaluación la hace un OEC acreditado ISO/IEC 17065 y aprobado por la ANCC; el informe de ciberseguridad solo es positivo si todos los subesquemas son conformes" }
  - { id: "2.3", en_vigor: true, enunciado: "la Cartera es un medio de identificación electrónica de nivel Alto (eIDAS art. 5a/8); sus componentes aplican controles de nivel alto salvo los no críticos" }
  - { id: "2.3.2.1", en_vigor: true, enunciado: "productos críticos (WSCA, WSCD): nivel Alto con resistencia a potencial de ataque alto (AVA_VAN.5)" }
  - { id: "2.3.2.2", en_vigor: true, enunciado: "productos no críticos (aplicación de cartera, plataforma/dispositivo): nivel Sustancial (CSA art. 52.6)" }
  - { id: "2.3.3.1", en_vigor: true, enunciado: "servicios TIC críticos (subesquemas Cartera e eID): nivel Alto, operados desde sistemas certificados ENS categoría Alta" }
  - { id: "2.3.4", en_vigor: true, enunciado: "el nivel bajo (CSA art. 52.5) y la autoevaluación de conformidad (art. 53) NO están autorizados; toda evaluación la hace una tercera parte independiente" }
  - { id: "3.2", en_vigor: true, enunciado: "metodologías admitidas: CC/EUCC (ISO/IEC 15408+18045) para productos críticos; LINCE para menor criticidad; ENS (RD 311/2022) para servicios TIC" }
  - { id: "3.3.1", en_vigor: true, enunciado: "ciclo de vida y cadena de suministro: desarrollo seguro, gestión de vulnerabilidades (ISO/IEC 30111/29147) y SBOM actualizado" }
  - { id: "2.4", en_vigor: true, enunciado: "el esquema NO evalúa el cumplimiento del RGPD; lo toma como hipótesis de partida, fuera de alcance" }
---

# CCN-STIC-2022 — Evaluación de la Conformidad de Ciberseguridad de la EUDI Wallet

## En una frase
Define **cómo se evalúa la dimensión de ciberseguridad** de la cartera: quién evalúa (OEC), con qué metodologías (CC/EUCC, LINCE, ENS), con qué **niveles de garantía** y cómo se integran los informes en el certificado único.

## Por qué importa al ecosistema EUDI
- Es la pieza que fija el **listón de seguridad** de cada componente del ecosistema y las reglas de reconocimiento de certificaciones base (EUCC, LINCE, ENS). Lo que aquí se decide (p. ej. **AVA_VAN.5** para WSCA/WSCD, **ENS Alta** para servicios) condiciona directamente el diseño de un despliegue.

## Qué cubre (estructura)
- **§1** disposiciones generales (objeto/ámbito, regulaciones, normas técnicas, perfiles CC/EUCC, OWASP).
- **§2** estructura del esquema: objeto de la evaluación, proceso del OEC (análisis de subesquemas, informes, integración, independencia), **niveles de garantía**, protección de datos, firmas/sellos cualificados.
- **§3** normas y requisitos específicos: **metodologías** (producto vs. servicio TIC), ciclo de vida, cadena de suministro y desarrollo seguro.
- **§4** gestión y divulgación de vulnerabilidades. **Anexos 1‑5**: informe de subesquema, informe global, actividades del OEC, criterios de aceptabilidad de evidencias, composición/equivalencias (Tabla 1).

## Puntos clave
- **Evaluación independiente** por OEC (ISO/IEC 17065 + aprobación ANCC). Informe único **positivo solo si todos los subesquemas son conformes**.
- **Niveles de garantía**:
  - Cartera = medio eID de **nivel Alto** (eIDAS art. 5a/8).
  - **Críticos** (WSCA, WSCD): **Alto**, **AVA_VAN.5**.
  - **No críticos** (App, plataforma): **Sustancial**.
  - **Servicios TIC**: **ENS categoría Alta** con SGSI.
  - **Prohibidos**: nivel **bajo** (CSA art. 52.5) y **autoevaluación** (art. 53).
- **Metodologías**: CC/EUCC (ISO/IEC 15408‑1..5 + 18045) para productos críticos; **LINCE** para menor criticidad; **ENS** para servicios TIC. Apps móviles: EUCC/CC o LINCE/FiT CEM + OWASP MASVS/MSTG.
- **Ciclo de vida y cadena de suministro**: desarrollo seguro, **SBOM**, gestión de vulnerabilidades (ISO/IEC 30111/29147), distribución autenticada.
- **Fuera de alcance explícito**: el **RGPD** (hipótesis de partida) y el régimen de **firmas/sellos cualificados** (lo cubre eIDAS 2 y su normativa; no se modifica).
- **Equivalencias (Anexo 5, Tabla 1)**: EUCC/CC nacional → Sustancial/Alto (productos); LINCE → Sustancial; ENS Alta → servicios TIC; ETSI EN 319 403‑1 + TS 119 461 → registro; FprCEN/TS 18098 → PID.

## Relación con la serie
Es el "cómo se evalúa la ciberseguridad". Se apoya en [[ccn-stic-2021-alcance-certificacion]] (subesquemas), remite a [[ccn-stic-2023-objeto-ciberseguridad]] (el **qué** se evalúa: TOE, SFR, evidencias) y a [[ccn-stic-2024-registro-riesgos]] (criticidad de componentes), e integra su resultado en el certificado único de [[ccn-stic-2020-certificacion-eudiw]].

## Enganche con el corpus
- Seguridad: [[rd-311-2022-ens]] (ENS Alta), [[ccn-stic-esquema-nacional]].
- Base legal: [[eidas2-reglamento]], [[implementing-acts-mapa]] (RE 2024/2981, CSA 2019/881, EUCC 2024/482, CRA 2024/2847).

## Procedencia
CCN‑STIC‑2022 v05 (noviembre de 2026), CCN, **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)**; doctrina del CCN que desarrolla eIDAS 2 + RE (UE) 2024/2981 + Cybersecurity Act. Verificar la versión vigente del CCN antes de citar.

---
tema: CCN-STIC-2025 — Evaluación de la Conformidad Funcional de la EUDI Wallet
estado: revisado
fuente: "CCN-STIC-2025 «Esquema Nacional de Evaluación de la Conformidad Funcional de la Cartera Europea de Identidad Digital» (CCN)"
version_norma: "v01 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, conformidad-funcional, fcaf, casos-de-prueba, interoperabilidad, es]
capa: curado
id: ccn-stic-2025-eval-funcional
node_type: Proceso
in_force: true
provenance: { instrumento: "CCN-STIC-2025 v01 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: ccn-stic-2020-certificacion-eudiw }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2022-eval-ciberseguridad }
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: arf-roles-ecosistema }
requisitos:
  - { id: "1.1", en_vigor: true, enunciado: "la evaluación funcional la realiza un OEC acreditado ISO/IEC 17065 (17025 para ensayos); acreditación según el Anexo 9 de CCN-STIC-2020" }
  - { id: "2.2.3", en_vigor: true, enunciado: "el informe global funcional es la base documental de la dimensión funcional del certificado único (junto con la de ciberseguridad)" }
  - { id: "2.3", en_vigor: true, enunciado: "no hay niveles de garantía: un incumplimiento Crítico impide 'Conforme'; los Mayores obligan a subsanar; los Menores solo son compatibles con Conforme si están resueltos o con plan validado" }
  - { id: "2.3.1", en_vigor: true, enunciado: "el solicitante diseña y ejecuta las pruebas y aporta casos y resultados; no es una declaración de conformidad: el OEC verifica adecuación, autenticidad y suficiencia y puede reproducirlas" }
  - { id: "3.2.3.1", en_vigor: true, enunciado: "los objetivos de requisitos incondicionales siempre aplican y no admiten declaración de no aplicabilidad; la no aplicabilidad de opcionales debe justificarse y trazarse" }
  - { id: "3.2.3.2", en_vigor: true, enunciado: "la clasificación Crítico/Mayor/Menor es una propiedad fija del objetivo, no depende del resultado de la evaluación concreta" }
  - { id: "3.2.4", en_vigor: true, enunciado: "[condicional] FCAF (Functional Conformance Assessment Framework) es referencia opcional; se admiten métodos alternativos justificados, identificando método y versión" }
  - { id: "2.4", en_vigor: true, enunciado: "no es una evaluación del RGPD ni certificación de QTSP/QSCD; solo se evalúan los requisitos funcionales (consentimiento, divulgación selectiva, control del usuario, funciones de firma)" }
---

# CCN-STIC-2025 — Evaluación de la Conformidad Funcional de la EUDI Wallet

## En una frase
Define **cómo se evalúa la dimensión funcional** de la cartera (qué debe *hacer*, no su seguridad): la cadena requisito → objetivo → **caso de prueba** → evidencia → resultado, con el marco **FCAF** como referencia. Es el **gemelo funcional** de CCN‑STIC‑2022.

## Por qué importa al ecosistema EUDI
- Es la otra mitad del **certificado único**: sin un informe funcional **Conforme** no hay certificado, por buena que sea la ciberseguridad. Fija cómo se prueba la interoperabilidad y el comportamiento de la wallet (presentación, PID, EAA, firma), clave para un fabricante que quiera certificar.
- Es la pieza **más nueva (v01)** de la serie; las demás van por v05.

## Qué cubre (estructura)
- **§1‑§2**: objeto/ámbito, subesquemas (Cartera + eID), proceso del OEC (análisis de subesquemas, informes, integración, independencia), resultado y **ejecución de pruebas por el solicitante**, protección de datos, firmas/sellos.
- **§3 Metodología**: componentes sujetos, requisitos funcionales, objetivos de evaluación, **casos de prueba**, evidencias, resultado, inspección, dependencias externas, **mantenimiento** de la conformidad.
- **§4**: impacto de las vulnerabilidades sobre la conformidad funcional (breve).
- **Anexos 1‑5** (prosa): informe de subesquema, informe global, actividades del OEC, criterios de aceptabilidad de evidencias, composición/reutilización.
- **Anexos 6‑8 (catálogos)**: ~75 **requisitos funcionales** (dominios WALLET, PRESENT, PID, SIGN, EAA), ~284 **objetivos de evaluación** (`OC-<DOM>-nnn`, ~211 Críticos) y ~62 **casos de prueba** (`TC-<DOM>-nnn`).

## Puntos clave
- **Cadena de trazabilidad (§3.2)**: requisito normativo (910/2014+2024/1183, CIR, ARF) → requisito funcional (Anexo 6) → objetivo de evaluación (Anexo 7) → caso de prueba (Anexo 8) → evidencias → resultado.
- **Sin niveles de garantía** (a diferencia de ciberseguridad): el veredicto es **Conforme/No conforme** por objetivo. Clasificación **Crítico/Mayor/Menor** fijada de antemano.
- **El solicitante ejecuta las pruebas** y aporta casos+resultados; el OEC **no** lo acepta por declaración: verifica, y puede reproducir, presenciar o usar un entorno cualificado.
- **FCAF** es referencia **opcional**; se admiten métodos alternativos justificados.
- **No reevalúa ciberseguridad**: una certificación de WSCA/WSCD **no** sustituye las pruebas funcionales; y esto **no** es certificación RGPD ni de QTSP/QSCD.
- **Mantenimiento (§3.4)**: los cambios (incluidos los derivados de corregir vulnerabilidades) exigen **análisis de impacto funcional** y reevaluación dirigida de los objetivos afectados.

## Relación con la serie
Dimensión **funcional** del certificado único de [[ccn-stic-2020-certificacion-eudiw]]; alcance en [[ccn-stic-2021-alcance-certificacion]]; complementa —sin solaparse— a [[ccn-stic-2022-eval-ciberseguridad]] (dimensión de ciberseguridad).

## Enganche con el corpus
- Base legal: [[implementing-acts-mapa]] (RE 2024/2979 y 2024/2982 son los más anclados; 2024/1183, 2024/2977, 2025/848).
- Arquitectura/roles: [[arf-roles-ecosistema]]. Formatos/protocolos funcionales citados: SD‑JWT VC, OpenID4VCI/VP (HAIP), mdoc ISO/IEC 18013‑5/‑7.

## Procedencia
CCN‑STIC‑2025 **v01** (noviembre de 2026), CCN, **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)**, versión **v01** (más temprana que el resto de la serie). Los conteos de los catálogos (Anexos 6‑8) son aproximados. Verificar el texto vigente del CCN antes de citar un requisito o caso de prueba concreto.

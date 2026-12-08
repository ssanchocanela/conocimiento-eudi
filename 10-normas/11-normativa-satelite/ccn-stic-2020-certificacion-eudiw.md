---
tema: CCN-STIC-2020 — Esquema Nacional de Certificación de la EUDI Wallet (documento marco)
estado: revisado
fuente: "CCN-STIC-2020 «Esquema Nacional de Certificación de la Cartera Europea de Identidad Digital» (Centro Criptológico Nacional)"
version_norma: "v05 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, esquema-nacional, ancc, oec, es]
capa: curado
id: ccn-stic-2020-certificacion-eudiw
node_type: Proceso
in_force: true
provenance: { instrumento: "CCN-STIC-2020 v05 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: catalogo-normativa-satelite }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: rd-311-2022-ens }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2022-eval-ciberseguridad }
  - { tipo: referencia, destino: ccn-stic-2023-objeto-ciberseguridad }
  - { tipo: referencia, destino: ccn-stic-2024-registro-riesgos }
  - { tipo: referencia, destino: ccn-stic-2025-eval-funcional }
requisitos:
  - { id: "1.9.1", en_vigor: true, enunciado: "certificado único global: solo se emite si ambas dimensiones (funcional y ciberseguridad) tienen veredicto positivo en sus informes" }
  - { id: "2.2.2", en_vigor: true, enunciado: "criterios de aceptación: todos los informes de subesquema 'Conforme', sin no conformidades mayores ni vulnerabilidades críticas activas, con certificados base vigentes" }
  - { id: "2.5.2", en_vigor: true, enunciado: "validez estándar del certificado = 4 años; evaluación de vulnerabilidades cada 2 años; vigilancia anual; recertificación en el año 4" }
  - { id: "2.5.3", en_vigor: true, enunciado: "extensión excepcional de validez hasta 5 años, solo con autorización expresa de la ANCC" }
  - { id: "2.7", en_vigor: true, enunciado: "suspensión: medida temporal, máx. 42 días; prórrogas de la ANCC hasta 1 año acumulado" }
  - { id: "2.8", en_vigor: true, enunciado: "retirada: definitiva e irreversible; baja en el eIDAS Dashboard; conservación de datos ≥10 años" }
  - { id: "3.1", en_vigor: true, enunciado: "la evaluación la realiza un OEC acreditado ISO/IEC 17065 (por ENAC) y aprobado por la ANCC, con este esquema en su alcance" }
  - { id: "5.4.2", en_vigor: true, enunciado: "informe preliminar de una vulnerabilidad explotada en un máximo de 3 días desde su identificación" }
---

# CCN-STIC-2020 — Esquema Nacional de Certificación de la EUDI Wallet (marco)

## En una frase
Documento **cabecera** del esquema español de certificación de la Cartera Europea de Identidad Digital: define el **proceso nacional de certificación integrada** (funcional + ciberseguridad), los actores, la acreditación de los OEC, la gestión de vulnerabilidades, la vigilancia y el mantenimiento, y el **certificado único** de la cartera.

## Por qué importa al ecosistema EUDI
- Es la pieza que convierte las obligaciones del **Reglamento de Ejecución (UE) 2024/2981** (certificación de wallets) y de **eIDAS 2** en un procedimiento operable en España: quién solicita, quién evalúa, qué se emite, cómo se mantiene y cuándo se suspende o retira un certificado de wallet.
- Marca la frontera entre lo certificable (la **Wallet Solution** del Wallet Provider) y lo que queda fuera (prestadores de attestation, proveedores de atributos).

## Qué cubre (estructura)
- **§1 Disposiciones generales**: órgano responsable, objeto/ámbito, estructura documental de la serie (2020‑2025), definiciones (art. 2 del RE 2024/2981), regulaciones, normas técnicas, subesquemas, certificado único, independencia/trazabilidad.
- **§2 Emisión, renovación, suspensión y retirada** de certificados: información de la solicitud, criterios de aceptación, contenido del certificado, **marca/etiqueta**, periodo de validez, revisión, suspensión, retirada, no conformidades.
- **§3 OEC**: acreditación y requisitos adicionales (Anexo 9).
- **§4 Conformidad**: consecuencias de la no conformidad del producto/servicio, del titular y del OEC.
- **§5‑§6 Vulnerabilidades**: gestión (ISO/IEC 30111) y divulgación coordinada (ISO/IEC 29147), con requisitos del CRA cuando aplican.
- **§7 Conservación y protección de la información**.
- **Anexos 1‑11**: registro de riesgos (→ CCN‑STIC‑2024), vigilancia (ciclo de 4 años), mantenimiento/cambios, información pública, solicitud, formato del certificado, informes de evaluación (→ 2022/2025), informe de certificación, acreditación de OEC, marcas, mantenimiento del esquema.

## Puntos clave
- **Certificado único (§1.9, Anexo 8)**: un solo certificado global de la Wallet Solution; requiere veredicto positivo **tanto** funcional (CCN‑STIC‑2025) **como** de ciberseguridad (CCN‑STIC‑2022/2023). Nivel de garantía **Alto**.
- **Órgano responsable**: la **ANCC** (Autoridad Nacional de Certificación de la Ciberseguridad, adscrita al CCN‑CNI) es la **propietaria del esquema**; aprueba a los OEC, supervisa, es dueña de la marca y gestiona los registros.
- **OEC (CAB)**: organismo de evaluación acreditado **ISO/IEC 17065** (por ENAC) y aprobado por la ANCC; emite el certificado y vigila su mantenimiento; principio de **no duplicación** (reutiliza certificados EUCC/CC/LINCE/ENS).
- **Solicitante/titular**: el **Wallet Provider**. Aporta evidencia de operar desde sistema **ENS** con SGSI, **SBOM**, plan de vulnerabilidades y análisis de riesgos.
- **Ciclo de vida**: validez **4 años** ("four‑year approach"), evaluación de vulnerabilidades **bienal**, vigilancia **anual**, recertificación en el año 4; extensión excepcional a **5 años** con autorización de la ANCC.
- **Suspensión/retirada**: suspensión ≤42 días (prórrogas hasta 1 año); retirada definitiva con baja en el **eIDAS Dashboard**.
- **Marca/etiqueta** nacional, propiedad de la ANCC, sin perjuicio de la etiqueta de confianza de la UE.

## Actores
- **ANCC** (propietaria del esquema) · **OEC/CAB** (evalúa y certifica) · **ENAC** (acredita al OEC) · **Wallet Provider** (titular) · **PID Provider** (subesquema eID) · **EUDICG, ENISA, supervisor eIDAS, autoridades de vigilancia de mercado** (cooperación). Prestadores de **attestation** y **proveedores de atributos**: fuera del objeto de certificación.

## Relación con la serie CCN-STIC 2020-2025
Es el marco. Remite a [[ccn-stic-2021-alcance-certificacion]] (alcance/entidades), [[ccn-stic-2022-eval-ciberseguridad]] y [[ccn-stic-2023-objeto-ciberseguridad]] (dimensión ciberseguridad), [[ccn-stic-2024-registro-riesgos]] (riesgos) y [[ccn-stic-2025-eval-funcional]] (dimensión funcional).

## Enganche con el corpus
- Base UE: [[eidas2-reglamento]], [[implementing-acts-mapa]] (RE 2024/2981, 2024/2977, 2024/2979, 2025/848…).
- Seguridad nacional: [[rd-311-2022-ens]] (ENS categoría Alta para los servicios), [[ccn-stic-esquema-nacional]].
- Contexto: [[catalogo-normativa-satelite]].

## Procedencia
CCN‑STIC‑2020 v05 (noviembre de 2026), Centro Criptológico Nacional, licencia **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado (no reproducido) el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)** de certificación; desarrolla eIDAS 2 + RE (UE) 2024/2981 pero es doctrina del CCN, no texto de la UE. Para citar en una entrega, verificar la versión vigente publicada por el CCN (puede haber revisiones posteriores; estos documentos llevan NIPO "pendiente de asignación").

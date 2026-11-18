---
tema: Mapa acto→especificación citada (eIDAS references search engine, peppelinux) — fuente de corroboración
estado: revisado
fuente: "herramienta externa: eIDAS technical references report (Giuseppe De Marco / peppelinux), extracción automática de citas desde el texto oficial de los actos"
version_norma: "Snapshot del report a 2026-11-18 (28 actos, 152 citas acto→spec)"
actualizado: 2026-11-18
responsable: (por asignar)
tags: [eidas2, implementing-acts, citas, estandares, versiones, celex, peppelinux, corroboracion, mapa-ley-tecnica, auditoria]
capa: curado
id: referencias-tecnicas-eidas-peppelinux
node_type: Lista
in_force: true
provenance: { instrumento: "eIDAS technical references report — peppelinux.github.io/eidas-references-search-engine", version: "snapshot 2026-11-18", fecha_consulta: 2026-11-18 }
relations:
  - { tipo: referencia, destino: referencias-normativas-desde-ias }
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: _tracker-eur-lex }
  - { tipo: referencia, destino: reg-2024-2977 }
  - { tipo: referencia, destino: reg-2024-2979 }
  - { tipo: referencia, destino: reg-2024-2980 }
  - { tipo: referencia, destino: reg-2024-2982 }
  - { tipo: referencia, destino: reg-2025-848 }
  - { tipo: referencia, destino: reg-2026-1730 }
  - { tipo: referencia, destino: reg-2026-1731 }
---

# Mapa acto→especificación citada — eIDAS references search engine (peppelinux)

## En una frase
Volcado de la **herramienta externa de Giuseppe De Marco (peppelinux)** que rastrea cada acto de ejecución de eIDAS 2 y extrae automáticamente, del texto oficial, **qué especificación técnica cita y en qué versión**. Lo usamos como **fuente de corroboración independiente** del mapa propio [[referencias-normativas-desde-ias]] (que advierte de que sus versiones deben verificarse) y como **auditoría de cobertura** (qué actos/normas cita que aún no son nodos del grafo).

## Qué es la fuente
- **Nombre:** eIDAS technical references report / search engine.
- **Autor:** Giuseppe De Marco (peppelinux) — editor de varias specs OpenID4VC/SD-JWT VC.
- **URL report:** https://peppelinux.github.io/eidas-references-search-engine/report/index.html
- **Citas acto→spec:** https://peppelinux.github.io/eidas-references-search-engine/report/legal-links.html
- **Naturaleza:** herramienta de terceros, extracción automática. **No es fuente autoritativa**: EUR-Lex (texto oficial) manda. Útil para cruzar y detectar huecos, no para citar como norma.
- **Volumen del report (snapshot 2026-11-18):** 6717 referencias totales (5847 descargadas, 869 no disponibles); 152 enlaces legal→spec; 66284 enlaces spec→spec; 6745 nodos de grafo. Por cuerpo: ARF 15, CEN 3, ETSI 62, IEEE 122, IETF 5788, ISO-IEC 474, ITU-T 248, OpenID 4, W3C 1.
- **Qué indexamos aquí:** los **152 enlaces legal→spec** (el dato curado y valioso). El resto (miles de RFC/ISO auto-rastreados, y los spec→spec) son ruido ya cubierto por nuestras fichas IETF/ISO/ETSI; no se vuelca.

## Las 152 citas, por acto
Formato: `CELEX` · título del acto · especificaciones citadas (con la versión tal como la extrae el report). `★` = el acto ya es nodo del grafo; `○` = aún no es nodo (ver auditoría abajo).

### Núcleo EUDI Wallet
- **2024-2977** ★ `32024R2977` — *PID y atestaciones electrónicas de atributos (ciclo de vida)*
  IETF RFC 5322 · ISO 19794-5 · ISO 3166 · ISO 3166-1 (2006) · ISO 3166-2 (2020) · ISO 39794 · ISO/IEC 18013-5 (2021) · ISO/IEC 5218 · W3C vc-data-model 1.1
- **2024-2979** ★ `32024R2979` — *Integridad y funciones núcleo de las EUDI Wallets*
  ETSI EN 319 132-1 v1.3.1 · EN 319 142-1 v1.2.1 · EN 319 162-1 v1.1.1 · EN 319 162-2 v1.1.1 · EN 319 122-1 v1.3.1 · TS 119 182-1 v1.2.1 · W3C vc-data-model 1.1
- **2024-2980** ★ `32024R2980` — *Marco de confianza y sistema de notificación electrónica*
  IETF RFC 3647
- **2024-2981** ○ `32024R2981` — *Certificación de EUDI Wallets*
  ISO/IEC 15408-3 (2022) · 17000 (2020) · 17020 (2012) · 17021-1 (2015) · 17025 (2017) · 17029 (2019) · 17065 (2012) · 17067 (2013) · 27001 (2022) · 30111 (2019)
- **2024-2982** ★ `32024R2982` — *Protocolos e interfaces de las EUDI Wallets*
  ISO/IEC 18013-5 (2021)
- **2025-848** ★ `32025R0848` — *Registro de relying parties de wallet*
  IETF RFC 7519 · RFC 8392 · ISO 3166-1 (2006)

### Enmiendas 2026
- **2026-1730** ★ `32026R1730` — *Enmienda a CIR 2025/848 — registro de RP*
  ETSI TS 119 411-8 v1.1.1 · TS 119 475 v1.2.1
- **2026-1731** ★ `32026R1731` — *Enmienda a CIR 2024/2977, 2979, 2980, 2982 — estándares y specs de referencia*
  ETSI EN 319 142-1 v1.2.1 · EN 319 412-2 v2.4.1 · EN 319 412-3 v1.3.1 · TS 119 432 v1.3.1 · TS 119 472-1 v1.2.1 · TS 119 472-2 v1.2.1 · TS 119 472-3 v1.1.1 · IETF RFC 3339 · 5322 · 7515 · 7519 · 7800 · 8610 · 8943 · 8949 · 9360 · SD-JWT · SD-JWT VC · ISO 3166 / 3166-1 (2006) / 3166-2 (2020) · ISO 639 · ISO 8601-1 · ISO/IEC 18013 / 18013-5 (2021) / 18013-7 (2025) · ISO/IEC 19794-5 · 39794-5 · 5218 · OpenID4VC-HAIP v1.0 · OpenID4VCI v1.0 · OpenID4VP v1.0
- **2026-1735** ○ `32026R1735` — *Enmienda a CIR 2025/1569 — EAA*
  ETSI EN 319 401 v3.2.1 · TS 119 471 v1.1.1 · TS 119 478 v1.1.1 · ISO/IEC 15408 (2022)
- **2026-248** ○ `32026R0248` — *Formatos de firmas y sellos electrónicos avanzados*
  IETF RFC 7515
- **2026-798** ○ `32026R0798` — *Onboarding remoto a EUDI Wallets (eID sustancial)*
  ETSI TS 119 461 v2.1.1

### Servicios de confianza (rama QTSP / eIDAS)
- **2025-1566** ○ `32025R1566` — *Identidad y destinatarios de certificados cualificados*
  ETSI EN 319 401 v3.2.1 · TS 119 461 v2.1.1
- **2025-1567** ○ `32025R1567` — *Dispositivos remotos de creación de firma/sello cualificados*
  ETSI EN 319 401 v3.2.1 · TS 119 431-1 v1.3.1
- **2025-1568** ○ `32025R1568` — *Revisión por pares de esquemas de identificación electrónica*
  ISO/IEC 27001 (2022)
- **2025-1569** ○ `32025R1569` — *Verificación de atestaciones electrónicas de atributos*
  ETSI EN 319 401 v3.2.1
- **2025-1929** ○ `32025R1929` — *Sellos de tiempo electrónicos cualificados*
  ETSI EN 319 401 v3.2.1 · EN 319 421 v1.3.1 · EN 319 422 v1.1.1 · IETF RFC 3161 · 3739 · 9110 · ISO/IEC 15408 (2022)
- **2025-1942** ○ `32025R1942` — *Reconocimiento de servicios de validación cualificados*
  ETSI EN 319 102-1 v1.4.1 · EN 319 401 v3.2.1 · TS 119 101 v1.1.1 · TS 119 102-2 v1.4.1 · TS 119 172-4 v1.1.1 · TS 119 441 v1.2.1 · TS 119 612 v2.4.1 · ISO/IEC 15408 (2022) · 15408-1 (2022)
- **2025-1943** ○ `32025R1943` — *Normas de referencia y procedimientos de validación (QTSP)*
  CEN/TS 419261 (2015) · ETSI EN 319 401 v3.2.1 · EN 319 411-1 v1.5.1 · EN 319 411-2 v2.6.1 · EN 319 412-2 v2.4.1 · EN 319 412-3 v1.3.1 · IETF RFC 5280 · ISO/IEC 15408 (2022)
- **2025-1944** ○ `32025R1944` — *Servicios cualificados de entrega electrónica certificada (ERDS)*
  ETSI EN 319 401 v3.2.1 · EN 319 411-1 v1.5.1 · EN 319 521 v1.1.1 · EN 319 522-1 v1.2.1 · EN 319 522-2 v1.2.1 · EN 319 522-3 v1.2.1 · ISO/IEC 15408 (2022) · 15408-1 (2022)
- **2025-1945** ○ `32025R1945` — *Certificados cualificados para firmas y sellos*
  ETSI EN 319 102-1 v1.4.1 · TS 119 101 v1.1.1 · TS 119 102-2 v1.4.1 · TS 119 172-4 v1.1.1 · TS 119 612 v2.4.1
- **2025-1946** ○ `32025R1946` — *Servicios cualificados de conservación de firmas/sellos*
  ETSI EN 319 102-1 v1.4.1 · EN 319 401 v3.2.1 · TS 119 101 v1.1.1 · TS 119 172-4 v1.1.1 · TS 119 511 v1.1.1 · ISO/IEC 15408 (2022)
- **2025-2160** ○ `32025R2160` — *Gestión de riesgos para TSP no cualificados*
  ETSI EN 319 401 v3.2.1
- **2025-2162** ○ `32025R2162` — *Acreditación de organismos de evaluación de la conformidad*
  CEN/TS 18170 (2025) · ETSI EN 319 403-1 v2.3.1 · TS 119 612 v2.4.1 · IETF RFC 5280 · ISO 14641 · ISO 14721 (2025) · ISO 23257 (2022) · ISO/IEC 17011 (2017) · 17020 (2012) · 17021-1 (2015) · 17025 (2017) · 17065 (2012) · 17067 (2013)
- **2025-2164** ○ `32025D2164` *(Decisión)* — *Listas de confianza de prestadores de servicios de confianza*
  ETSI TS 119 612 v2.4.1 · ISO 3166-1 (2006)
- **2025-2527** ○ `32025R2527` — *Certificados cualificados para autenticación de sitios web*
  ETSI EN 319 411-2 v2.6.1 · TS 119 411-5 v2.1.1 · TS 119 495 v1.7.1
- **2025-2531** ○ `32025R2531` — *Libros mayores electrónicos cualificados (ledgers)*
  ETSI EN 319 122-1 v1.3.1 · EN 319 132-1 v1.3.1 · EN 319 401 v3.2.1 · TS 119 182-1 v1.2.1 · IETF RFC 7515 · ISO 23257 (2022) · ISO/IEC 15408 (2022)
- **2025-2532** ○ `32025R2532` — *Servicios cualificados de archivo electrónico*
  CEN/TS 18170 (2025) · ETSI EN 319 401 v3.2.1 · EN 319 421 v1.3.1 · ISO 14721 (2025) · ISO/IEC 15408 (2022)

## Auditoría de cobertura vs. corpus/grafo

### Actos citados que YA son nodos (7)
`reg-2024-2977`, `reg-2024-2979`, `reg-2024-2980`, `reg-2024-2982`, `reg-2025-848`, `reg-2026-1730`, `reg-2026-1731`.

### Actos citados que AÚN NO son nodos del grafo (21) — candidatos a alta
Núcleo/EUDI: **2024-2981** (certificación), **2026-1735** (EAA), **2026-248** (formatos firma), **2026-798** (onboarding remoto).
Servicios de confianza: **2025-1566, 1567, 1568, 1569, 1929, 1942, 1943, 1944, 1945, 1946, 2160, 2162, 2527, 2531, 2532** y la Decisión **2025-2164** (trusted lists).
> Casi todos están ya en [[_tracker-eur-lex]] / [[implementing-acts-mapa]] como texto, pero no como `InstrumentoLegal` con aristas `mandata`. Altas pendientes de **verificar en EUR-Lex** antes de crear el nodo (política del corpus: EUR-Lex manda, no la extracción automática).

### Especificaciones citadas que podrían no tener ficha propia (revisar)
- **ETSI TS 119 411-5** (website auth, cita 2025-2527) — no hay nodo.
- **ETSI TS 119 495** (certs PSD2/website, cita 2025-2527) — no hay nodo.
- **ETSI EN 319 403-1** (requisitos CAB, cita 2025-2162) — no hay nodo.
- **CEN/TS 419261** (cita 2025-1943) y **CEN/TS 18170** (cita 2025-2162, 2532) — rama CEN, sin nodo.
- **ISO 14641** (archivado electrónico), **ISO 14721** (OAIS), **ISO 23257** (blockchain ref. arch.) — citados por ledgers/archivo/CAB, sin nodo.
> El grueso de IETF/ISO/ETSI citados **sí** tiene ficha (familias 05/06/07/08/09). La lista de arriba es el delta real.

### Discrepancias de versión a vigilar
El report corrobora en general nuestras versiones (p. ej. TS 119 612 v2.4.1, EN 319 412-2 v2.4.1, TS 119 475 v1.2.1, TS 119 472-3 v1.1.1, OpenID4VP/VCI/HAIP v1.0 por 2026/1731). Si alguna versión de [[referencias-normativas-desde-ias]] no cuadra con la de aquí, **gana EUR-Lex**; esta tabla solo señala dónde mirar.

## Para qué sirve (uso)
- **Verificar** una cita de versión del mapa propio contra una segunda fuente antes de una entrega.
- **Priorizar** qué actos de la rama de servicios de confianza convertir en nodos del grafo.
- **Encontrar** rápidamente qué acto introduce/actualiza una spec concreta (p. ej. quién cita ETSI TS 119 495).

## Procedencia
Extraído con el navegador de la app desde `legal-links.html` del report (2026-11-18); los 152 pares acto→spec se leyeron del DOM ya renderizado. La herramienta enlaza cada acto a su ELI en data.europa.eu y cada spec a su fuente (rfc-editor, etsi.org/deliver, iso.org, w3.org).

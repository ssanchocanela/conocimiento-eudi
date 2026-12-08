---
tema: Catálogo de normativa satélite (capa jurídica nacional/UE adyacente al ecosistema EUDI)
estado: revisado
fuente: "selección 'Normas satélite con impacto' (carpeta NTT DATA); textos oficiales BOE/EUR-Lex"
actualizado: 2026-11-18
responsable: (por asignar)
tags: [normativa-satelite, es, ue, admin-e, identidad, servicios-confianza, ens, eni, accesibilidad, proteccion-datos, ia, lssi, catalogo]
capa: curado
id: catalogo-normativa-satelite
node_type: Concepto
in_force: true
provenance: { instrumento: "Carpeta 'Normas satelite_con impacto_Cartera' (NTT DATA) — 21 PDF + guías CCN", fecha_consulta: 2026-11-18 }
relations:
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: ley-39-2015-procedimiento-administrativo }
  - { tipo: referencia, destino: ley-40-2015-regimen-juridico-sector-publico }
  - { tipo: referencia, destino: rd-203-2021-administracion-electronica }
  - { tipo: referencia, destino: codigo-civil-menores-representacion }
  - { tipo: referencia, destino: lo-4-2015-seguridad-ciudadana-dni }
  - { tipo: referencia, destino: rd-255-2025-dni }
  - { tipo: referencia, destino: ley-6-2020-servicios-confianza }
  - { tipo: referencia, destino: rd-311-2022-ens }
  - { tipo: referencia, destino: ccn-stic-800-glosario-ens }
  - { tipo: referencia, destino: rd-4-2010-eni }
  - { tipo: referencia, destino: rd-1112-2018-accesibilidad }
  - { tipo: referencia, destino: rgpd-2016-679 }
  - { tipo: referencia, destino: lopdgdd-3-2018 }
  - { tipo: referencia, destino: aepd-gestion-riesgo-eipd }
  - { tipo: referencia, destino: aepd-guia-brechas-datos }
  - { tipo: referencia, destino: aepd-lista-tratamientos-eipd }
  - { tipo: referencia, destino: reg-2024-1689-ia }
  - { tipo: referencia, destino: ley-34-2002-lssi }
  - { tipo: referencia, destino: guia-cookies-aepd }
  - { tipo: referencia, destino: ccn-stic-esquema-nacional }
  - { tipo: referencia, destino: guia-privacidad-seguridad-internet }
  - { tipo: referencia, destino: diseno-hoja-ruta-tratamiento }
  - { tipo: referencia, destino: ccn-stic-2020-certificacion-eudiw }
  - { tipo: referencia, destino: ccn-stic-2021-alcance-certificacion }
  - { tipo: referencia, destino: ccn-stic-2022-eval-ciberseguridad }
  - { tipo: referencia, destino: ccn-stic-2023-objeto-ciberseguridad }
  - { tipo: referencia, destino: ccn-stic-2024-registro-riesgos }
  - { tipo: referencia, destino: ccn-stic-2025-eval-funcional }
---

# Catálogo de normativa satélite del ecosistema EUDI

## En una frase
Capa **jurídica nacional (ES) y de la UE adyacente** que rodea a la EUDI Wallet: no son especificaciones técnicas del núcleo (eso está en las familias 01–10), sino el **marco legal de contexto** —administración electrónica, identidad/DNI, servicios de confianza nacionales, seguridad e interoperabilidad del sector público, accesibilidad, protección de datos, IA y servicios de la sociedad de la información— que condiciona cómo se despliega y usa el ecosistema en España.

## Por qué existe esta familia
El corpus técnico (ETSI/ISO/IETF/OpenID + actos UE) dice **cómo** construir wallet, emisores y verificadores. Esta familia aporta el **dónde encaja legalmente** en España: qué valor jurídico tiene una identificación con la wallet ante una AAPP, qué ley nacional complementa eIDAS, qué régimen de seguridad (ENS) y de protección de datos (RGPD/LOPDGDD) se exige, y qué normas de accesibilidad, IA o comercio electrónico aplican al front del ecosistema.

## Índice por tema

| Tema | Norma | Ficha | Relevancia EUDI |
|---|---|---|---|
| Admin-e | Ley 39/2015 (Procedimiento) | [[ley-39-2015-procedimiento-administrativo]] | Medios de identificación/firma y apoderamientos ante AAPP |
| Admin-e | Ley 40/2015 (Sector Público) | [[ley-40-2015-regimen-juridico-sector-publico]] | Sede, firma/sello de la Administración, archivo |
| Admin-e | RD 203/2021 (Reglamento) | [[rd-203-2021-administracion-electronica]] | Desarrollo de identificación/firma y representación |
| Identidad | Código Civil (menores/repr.) | [[codigo-civil-menores-representacion]] | Capacidad y representación legal (guardianship) |
| Identidad | LO 4/2015 (DNI) | [[lo-4-2015-seguridad-ciudadana-dni]] | Naturaleza jurídica del DNI |
| Identidad | **RD 255/2025 (DNI físico+digital)** | [[rd-255-2025-dni]] | **Base nacional del PID; cita 910/2014 + 2024/1183** |
| Servicios confianza | Ley 6/2020 | [[ley-6-2020-servicios-confianza]] | Complemento ES de eIDAS; lista de confianza; supervisión |
| Seguridad | RD 311/2022 (ENS) | [[rd-311-2022-ens]] | Seguridad obligatoria de sistemas del sector público |
| Seguridad | CCN-STIC 800 (glosario) | [[ccn-stic-800-glosario-ens]] | Terminología ENS |
| Interoperabilidad | RD 4/2010 (ENI) | [[rd-4-2010-eni]] | Política de firma/certificados y validación |
| Accesibilidad | RD 1112/2018 | [[rd-1112-2018-accesibilidad]] | Accesibilidad de webs/apps públicas (EN 301 549) |
| Protección datos | RGPD 2016/679 | [[rgpd-2016-679]] | Minimización, privacy by design, EIPD |
| Protección datos | LOPDGDD 3/2018 | [[lopdgdd-3-2018]] | Desarrollo ES; consentimiento de menores |
| Protección datos | AEPD — gestión riesgo/EIPD | [[aepd-gestion-riesgo-eipd]] | Metodología de la EIPD |
| Protección datos | AEPD — brechas | [[aepd-guia-brechas-datos]] | Notificación de brechas (72 h) |
| Protección datos | AEPD — lista EIPD | [[aepd-lista-tratamientos-eipd]] | Cuándo la EIPD es obligatoria |
| IA | Reglamento UE 2024/1689 | [[reg-2024-1689-ia]] | IA en verificación de identidad/biometría |
| Portal web | Ley 34/2002 (LSSI) | [[ley-34-2002-lssi]] | Info al usuario, contratación, cookies |
| Portal web | AEPD — cookies | [[guia-cookies-aepd]] | Consentimiento de cookies |
| Seguridad | CCN-STIC (guías ENS) | [[ccn-stic-esquema-nacional]] | Implantación/auditoría del ENS |
| Divulgación | AEPD/INCIBE — privacidad | [[guia-privacidad-seguridad-internet]] | Buenas prácticas usuario |
| Protección datos | Guía — hoja de ruta | [[diseno-hoja-ruta-tratamiento]] | Plantilla de cumplimiento |

### Certificación nacional de la EUDI Wallet (serie CCN-STIC 2020-2025)

Esquema español para **certificar la cartera**, que desarrolla eIDAS 2 + Reglamento de Ejecución (UE) 2024/2981. Cabecera en [[ccn-stic-2020-certificacion-eudiw]].

| Pieza | Papel | Ficha |
|---|---|---|
| CCN-STIC-2020 | Marco: proceso, actores (ANCC/OEC), certificado único, validez | [[ccn-stic-2020-certificacion-eudiw]] |
| CCN-STIC-2021 | Alcance: subesquemas (Cartera/eID) y entidades certificables | [[ccn-stic-2021-alcance-certificacion]] |
| CCN-STIC-2022 | Evaluación de **ciberseguridad**: metodologías y niveles de garantía | [[ccn-stic-2022-eval-ciberseguridad]] |
| CCN-STIC-2023 | **Objeto/TOE**: WSCA, WSCD, Wallet Instance, plataforma | [[ccn-stic-2023-objeto-ciberseguridad]] |
| CCN-STIC-2024 | Registro de **riesgos** y amenazas (R1-R14, TT, TR) | [[ccn-stic-2024-registro-riesgos]] |
| CCN-STIC-2025 | Evaluación **funcional** (v01): objetivos y casos de prueba | [[ccn-stic-2025-eval-funcional]] |

## Cómo se relaciona con el núcleo
- **Identidad/PID:** [[rd-255-2025-dni]] + [[lo-4-2015-seguridad-ciudadana-dni]] ↔ [[arf-rulebook-pid]], [[caso-pid-identificacion]], [[eidas2-reglamento]].
- **Confianza:** [[ley-6-2020-servicios-confianza]] ↔ [[modelo-confianza-eudi]], [[etsi-119-612-trusted-lists]].
- **Privacidad:** [[rgpd-2016-679]]/[[lopdgdd-3-2018]] ↔ divulgación selectiva [[sd-jwt-vc]], [[etsi-tr-119-476-seleccion-disclosure-zkp]].
- **Despliegue público:** [[rd-311-2022-ens]] (seguridad) + [[rd-4-2010-eni]] (interop) + [[rd-1112-2018-accesibilidad]].

## Procedencia
Selección curada de la carpeta **'Normas satélite_con impacto_Cartera' (NTT DATA)**: 21 PDF oficiales (BOE/EUR-Lex) + guías CCN/AEPD, extraídos con pypdf para fundamentar las fichas. Los textos oficiales son públicos; en el corpus se indexan como **fichas de referencia** (no se copian los PDF). Fecha de consulta 2026-11-18.

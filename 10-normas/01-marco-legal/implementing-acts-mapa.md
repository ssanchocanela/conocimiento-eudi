---
tema: Implementing/Delegated Acts de eIDAS 2 — mapa (qué acto aplica a qué)
estado: borrador          # borrador | revisado | curado
fuente: "norma: Implementing Regulations bajo Reglamento (UE) nº 910/2014 (mod. 2024/1183)"
version_norma: 1er paquete 2024/2977–2982; paquete 2025 (846–849, 1569...); enmiendas 2026/1730–1731, 2026/1735
actualizado: 2026-11-12
responsable: (por asignar)
tags: [eidas2, implementing-acts, marco-legal, mapa, certificacion, trust, registro-rp, protocolos]
capa: curado             # interno | curado
id: implementing-acts-mapa
node_type: Lista
in_force: true
provenance: { instrumento: "1er paquete 2024/2977–2982; paquete 2025 (846–849, 1569...); enmiendas 2026/1730–1731, 2026/1735", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: referencias-normativas-desde-ias }
---

# Implementing/Delegated Acts de eIDAS 2 — mapa

## En una frase
Inventario de los **actos de ejecución** (Commission Implementing Regulations) que desarrollan la EUDI Wallet bajo eIDAS 2: para cada uno, número, a qué aspecto aplica, estado y fecha; es el índice desde el que saltar al detalle técnico.

## Contexto / dónde encaja
Cuelga de [[eidas2-reglamento]] (el Reglamento solo habilita; el "qué" técnico está aquí). El cruce acto↔estándar concreto (ISO/ETSI/OpenID/IETF) está en [[referencias-normativas-desde-ias]]. Los PID/EAA, protocolos, trust y certificación de cada acto se desarrollan en las fichas de `03-formatos`, `04-protocolos`, `05-confianza-pki` y `06-firma-etsi`.

Nota de base jurídica: casi todos se adoptan "en virtud del Reglamento (UE) nº 910/2014" (texto consolidado por 2024/1183), citando los apartados habilitantes del art. 5a/5b.

## Cómo funciona (lo real, no la teoría)

### Primer paquete — "core wallet" (adoptados 28-nov-2024, DOUE 4-dic-2024, en vigor 24-dic-2024)
| Nº | Aspecto | Estado | Fecha |
|----|---------|--------|-------|
| **(UE) 2024/2977** | **PID y EAA** emitidos a la wallet: datos de identidad de la persona y atestaciones electrónicas de atributos (contenido, formatos, atributos mínimos) | Adoptado (enmendado por 2026/1731) | 28-nov-2024 |
| **(UE) 2024/2979** | **Integridad y funciones núcleo** de la wallet: elementos seguros, formatos de atributo, formatos de firma/sello, seudónimos, WUA | Adoptado (enmendado por 2026/1731) | 28-nov-2024 |
| **(UE) 2024/2980** | **Notificaciones a la Comisión** / marco de confianza: sistema de notificación y listas publicadas (registrars, registros, proveedores de wallet y de PID) | Adoptado (enmendado por 2026/1731) | 28-nov-2024 |
| **(UE) 2024/2981** | **Certificación** de las wallets: esquema y requisitos de evaluación de conformidad | Adoptado | 28-nov-2024 |
| **(UE) 2024/2982** | **Protocolos e interfaces** que la wallet debe soportar (emisión/presentación) | Adoptado (enmendado por 2026/1731) | 28-nov-2024 |

### Segundo paquete — 2025 (wallet, adoptados ~6-may-2025)
| Nº | Aspecto | Estado | Fecha |
|----|---------|--------|-------|
| **(UE) 2025/846** | **Identity matching** transfronterizo (cotejo de identidad en autenticación cross-border) | Adoptado | ~6-may-2025 |
| **(UE) 2025/847** | **Brechas de seguridad** / suspensión y retirada de wallets | Adoptado | ~6-may-2025 |
| **(UE) 2025/848** | **Registro de Relying Parties** (registro de partes usuarias, certificados de acceso y de registro) | Adoptado; aplica desde 24-dic-2026 | 6-may-2025 |
| **(UE) 2025/849** | **Lista legible por máquina de wallets certificadas** | Adoptado | ~6-may-2025 |
| **(UE) 2025/1569** | **EAA** (atestaciones de atributos) — detalle de emisión por QTSP/no-QTSP *(enmendado por acto 2026)* | Adoptado | 2025 |

> Nota: a lo largo de 2025 se adopta además una amplia tanda de IAs de **servicios de confianza** (certificados cualificados, sellos de tiempo, listas de confianza 2025/2164, archivo/ledgers, firma/sello remotos, etc.: series 2025/15xx, 19xx, 21xx, 25xx). Son eIDAS 2 pero **no** son "core wallet"; se inventarían aparte si el proyecto los necesita. **2025/2164 (Trusted Lists)** es relevante para la capa de confianza.

### Tercer paquete / enmiendas — 2026
| Nº | Aspecto | Estado | Fecha |
|----|---------|--------|-------|
| **(UE) 2026/1730** | **Actualización del registro de Relying Parties** (modifica 2025/848; emisión automática de certificados de registro) | Adoptado | 2026 |
| **(UE) 2026/1731** | **Actualización de estándares y especificaciones** de los 4 actos núcleo: modifica 2024/2977, 2024/2979, 2024/2980 y 2024/2982 | Adoptado | 15-jul-2026 |
| **(UE) 2026/1735** | **Verificación de EAA** (atestaciones de atributos) | Adoptado | 2026 |
| **(UE) 2026/248** | Formatos de firmas/sellos electrónicos avanzados (trust services) | Adoptado | 2026 |
| **(UE) 2026/798** | Normas de referencia para **onboarding remoto** de usuarios | Adoptado | 2026 |

### Borradores / en tramitación (feedback 2026)
- Actualización de estándares (PLAN/2025/2856, art. 5a(23)) → origen de **2026/1731**.
- Actualización de EAA (PLAN/2025/2863, arts. 45d–45f) → modifica 2025/1569.
- Actualización del registro de RP (PLAN/2025/2854, art. 5b(11)) → modifica 2025/848.

## Qué dice la norma vs qué hacemos nosotros
- Los que **más nos atan** en el stack actual: **2024/2979** (formatos de atributo y firma), **2024/2982** (protocolos: ISO 18013-5/7 y, tras 2026/1731, OpenID4VP/HAIP), **2025/848 + 2026/1730** (registro y certificados de RP, que tocan directamente WRPAC/WRPRC del trust) y **2024/2980 / 2025/2164** (listas de confianza).
- **2026/1731 es el acto que "pone fecha" al stack técnico moderno**: mueve los anexos de estándares (añade SD-JWT VC, mdoc ISO, OpenID4VP/HAIP, Token Status List; retira el W3C VC Data Model 1.1 del texto operativo). Lo que el proyecto implementa hoy refleja el texto **enmendado**, no el de noviembre 2024.
- La certificación (**2024/2981**) todavía no nos toca operativamente (se basa en EUCC / ISO 17065 y familia), pero condiciona qué significa una wallet "certificada" en 2025/849.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El número DOUE no lleva "/2024R..." sino ELI**: para citar, usar `data.europa.eu/eli/reg_impl/2024/2982/oj`. Las páginas HTML de EUR-Lex a veces no se dejan scrapear; el PDF oficial (`.../oj/eng/pdf`) es el texto bueno.
- **Cuidado con "adoptado" vs "en vigor" vs "aplica"**: 2025/848 se adopta en mayo-2025 pero **aplica desde 24-dic-2026**. La fecha que importa para cumplir no es la de adopción.
- **Hay dos actos distintos sobre registro de RP** (2025/848 original y 2026/1730 que lo actualiza): no confundirlos; el comportamiento de "emisión automática de certificado de registro" es de la versión 2026.
- Los IAs de **servicios de confianza** de 2025 (15xx–25xx) comparten numeración y época pero NO son wallet: fácil meterlos por error en el inventario "core".
- La numeración 5a(23) / 5b(11) que aparece en los borradores es el **apartado habilitante** del 910/2014 consolidado, no un artículo del acto.

## Preguntas abiertas / sin confirmar
- Fechas de adopción/publicación exactas del paquete 2025 (846/847/849) y de los actos 2026 (1730/1735/248/798): verificadas como "~2025/2026" vía fuentes secundarias; confirmar día exacto en EUR-Lex.
- ¿2025/1569 es el acto de EAA definitivo o hay renumeración tras el borrador PLAN/2025/2863? Confirmar.
- Inventario cerrado de los IAs de servicios de confianza relevantes para nuestra capa de confianza (¿solo 2025/2164 Trusted Lists, o también los de certificados/validación?).
- Estado real (adoptado vs borrador) de los actos 2026 a fecha de hoy: algunas etiquetas proceden de un tracker con "last updated" jul-2026.

## Referencias
- Fuente oficial: EUR-Lex por ELI, p.ej. `data.europa.eu/eli/reg_impl/2024/2977/oj` ... `/2982/oj`; `/2025/848/oj`; `/2026/1731/oj`.
- Página de la Comisión (building blocks) "The European Digital Identity Regulation": `https://ec.europa.eu/digital-building-blocks/sites/display/EUDIGITALIDENTITYWALLET/The+European+Digital+Identity+Regulation` (lista viva de actos y borradores).
- Tracker regulatorio secundario (resúmenes por acto): `https://docs.igrant.io/regulations/` (verificar siempre contra EUR-Lex).
- Material interno relacionado: [[eidas2-reglamento]], [[referencias-normativas-desde-ias]].
- Personas que saben de esto: (por asignar).

---
tema: Catálogo oficial de casos de uso de la EUDI Wallet (Use case manuals de la Comisión Europea)
estado: borrador          # borrador | revisado | curado
fuente: "portal CE: EU Digital Identity Wallet Home + Use case manuals (digital-building-blocks)"
version_norma: Instantánea del wiki 2026-11-16 (no es norma; es portal divulgativo/manuales)
actualizado: 2026-11-16
responsable: (por asignar)
tags: [casos-de-uso, use-case, manuales, comision-europea, portal, eudi, catalogo]
capa: curado             # interno | curado
id: catalogo-casos-de-uso
node_type: Concepto
in_force: true
provenance: { instrumento: "CE — EU Digital Identity Wallet / Use case manuals (digital-building-blocks, Confluence público)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: ancla-en, destino: reg-2024-1183 }
  - { tipo: referencia, destino: caso-pid-identificacion }
  - { tipo: referencia, destino: caso-esignature }
  - { tipo: referencia, destino: caso-mdl }
  - { tipo: referencia, destino: caso-identificacion-proximidad }
  - { tipo: referencia, destino: caso-payment-authentication }
  - { tipo: referencia, destino: caso-age-verification }
  - { tipo: referencia, destino: caso-dtc-travel }
  - { tipo: referencia, destino: caso-eprescription }
  - { tipo: referencia, destino: caso-ehic }
---

# Catálogo de casos de uso de la EUDI Wallet (Use case manuals)

## En una frase
Es el **catálogo oficial de la Comisión Europea** de casos de uso de la EUDI Wallet: la capa
"**qué se hace con la cartera**" (identificación, firma, mDL, pagos, edad, viaje, salud…), cada uno con
un *use case manual* que enlaza atestación, especificaciones técnicas, base legal y gobernanza. Es el
puente entre la pila normativa del corpus (actos, ARF, ETSI/ISO/OpenID) y la aplicación real.

## Qué es un "use case manual" (según la CE)
> Descripción de un caso de uso concreto: introducción + *user journey*, estado de desarrollo, y
> referencias a las especificaciones técnicas e infraestructuras, legislación y estructuras de gobernanza
> relevantes. **No** pretende ser la especificación técnica completa; enlaza a ella cuando existe.

Audiencia: **wallet providers**, **issuers**, **verifiers/service providers** y **Estados miembros**.

## Fuente (procedencia)
- Portal raíz: **EU Digital Identity Wallet Home** —
  `https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/694487738/EU+Digital+Identity+Wallet+Home`
- Catálogo: **Use case manuals** —
  `https://ec.europa.eu/digital-building-blocks/sites/spaces/EUDIGITALIDENTITYWALLET/pages/896827987/Use+case+manuals`
- Consultado: **2026-11-16**. Es un wiki vivo; revisar periódicamente (los "coming soon" se van publicando).

## Catálogo completo (20 casos; 9 con manual publicado a 2026-11-16)

| # | Caso de uso | Tema | Estado | Atestación principal | Ficha / norma en el corpus |
|---|---|---|---|---|---|
| 1 | **PID-based identification** en servicios online | Core | ✅ publicado | PID | [[caso-pid-identificacion]] · [[arf-rulebook-pid]], reg 2024/2977 |
| 2 | **Uso de pseudónimo** en servicios online | Core | ⏳ coming soon | Pseudónimo (wallet) | — (sin manual) |
| 3 | **eSignature** (firma electrónica cualificada) | Core | ✅ publicado | QES vía (Q)SCD remoto | [[caso-esignature]] · [[jades-119-182-1]] |
| 4 | **Mobile Driving Licence (mDL)** | Travel | ✅ publicado | mDL (ISO 18013-5) | [[caso-mdl]] · [[iso-18013-5-mdoc-mdl]], [[permiso-conduccion-movil-mdl]] |
| 5 | **Identificación en proximidad** | Identification | ✅ publicado | PID / (Q)EAA en proximidad | [[caso-identificacion-proximidad]] · [[iso-18013-5-mdoc-mdl]] |
| 6 | **Payment authentication** | Banking & payment | ✅ publicado | Atestación de autenticación de pago | [[caso-payment-authentication]] |
| 7 | **Age verification** (>16/18/21) | Consumer | ✅ publicado | Atestación de edad (age attestation) | [[caso-age-verification]] |
| 8 | **Digital Travel Credential (DTC)** | Travel | ✅ publicado | DTC (ICAO) | [[caso-dtc-travel]] · [[iso-18013-7-presentacion-online]] |
| 9 | **European Parking Card (EPC)** | Travel | ⏳ coming soon | EAA de aparcamiento | — |
| 10 | **European Disability Card** | Health & social | ⏳ coming soon | EAA de discapacidad | — |
| 11 | **Educational credentials** (diplomas) | Education | ⏳ coming soon | (Q)EAA educativa | — |
| 12 | **e-Prescription** | Health & social | ✅ publicado | Identificación + receta electrónica | [[caso-eprescription]] |
| 13 | **European Health Insurance Card (EHIC)** | Health & social | ✅ publicado | EHIC como (Pub-)EAA | [[caso-ehic]] |
| 14 | **Representación** (persona física/jurídica) | Legal representation | ⏳ coming soon | Mandato / power of representation | — (ver proyecto: POR/PDI) |
| 15 | **Ticket o pase** (boarding, eventos) | Consumer | ⏳ coming soon | EAA de billete | — |
| 16 | **Vehicle Registration Certificate (VRC)** | Travel | ⏳ coming soon | VRC EAA | — |
| 17 | **Public warnings** (alertas) | Health & social | ⏳ coming soon | — | — |
| 18 | **European student card** | Education | ⏳ coming soon | EAA de estudiante | — |
| 19 | **Open bank account** | Banking & payment | ⏳ coming soon | PID + (Q)EAA | — |
| 20 | — *(pseudónimo listado como #2)* | — | — | — | — |

> Las atestaciones y normas de la última columna para los casos **publicados** se precisan en cada ficha
> propia (con la procedencia exacta del manual). Para los "coming soon" la columna es orientativa: aún no
> hay manual del que extraer.

## Cómo se conecta con el resto del corpus
- Cada caso de uso **usa** una o varias **atestaciones** (PID, mDL, (Q)EAA, Pub-EAA) que a su vez se rigen
  por los **actos** y las **especificaciones** ya fichadas (ARF, ISO 18013-5/-7, ETSI TS 119 4xx/182-1,
  OpenID4VCI/VP, HAIP). Ver [[00-indice-y-mapa-referencias]].
- **Ancla legal común**: Reglamento (UE) 2024/1183 (eIDAS 2). Cada caso puede tener además base **sectorial**
  (p. ej. permiso de conducción, salud transfronteriza, servicios de pago) citada en su ficha.

## Mantenimiento
Wiki vivo. Al revisar: comprobar nuevos manuales publicados (mover de "coming soon" a ficha propia),
cambios de estado y de referencias técnicas/legales. No es norma: es la **lectura oficial de la CE** de
cómo se aplican las normas; cuando un manual y una norma discrepen, **manda la norma** (y se anota la
discrepancia).

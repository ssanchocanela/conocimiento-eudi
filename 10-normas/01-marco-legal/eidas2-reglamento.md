---
tema: Reglamento (UE) 2024/1183 (eIDAS 2) — marco base de la EUDI Wallet
estado: borrador          # borrador | revisado | curado
fuente: "norma: Reglamento (UE) 2024/1183"
version_norma: Reglamento (UE) 2024/1183, de 11 de abril de 2024 (DOUE 30-04-2024, serie L)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [eidas2, marco-legal, eudi-wallet, reglamento, 2024-1183, articulo-5a, implementing-acts]
capa: curado             # interno | curado
id: eidas2-reglamento
node_type: InstrumentoLegal
in_force: true
provenance: { instrumento: "Reglamento (UE) 2024/1183, de 11 de abril de 2024 (DOUE 30-04-2024, serie L)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: referencias-normativas-desde-ias }
---

# Reglamento (UE) 2024/1183 (eIDAS 2) — marco base de la EUDI Wallet

## En una frase
Es la reforma del Reglamento eIDAS (910/2014) que crea el **Marco Europeo de Identidad Digital** y obliga a cada Estado miembro a ofrecer al menos una **Cartera de Identidad Digital Europea (EUDI Wallet)**; fija los principios (voluntariedad, gratuidad para personas físicas, control del usuario sobre sus datos) y delega el detalle técnico en una batería de actos de ejecución.

## Contexto / dónde encaja
Es la **capa 0** de todo el corpus: no contiene specs técnicas, sino el mandato legal y las habilitaciones (empowerments) que después rellenan los Implementing/Delegated Acts. Todo lo técnico que manejamos (ISO 18013-5, OpenID4VP, ETSI, Token Status List...) cuelga de aquí a través de esos actos.
- El mapa de actos de ejecución está en [[implementing-acts-mapa]].
- El cruce ley↔estándar técnico está en [[referencias-normativas-desde-ias]].
- Reforma, no sustituye: eIDAS 2 **modifica** el Reglamento (UE) nº 910/2014; el texto consolidado es "910/2014 tal como lo modifica 2024/1183".

## Cómo funciona (lo real, no la teoría)

### Identificación y fechas
- **Título**: Reglamento (UE) 2024/1183 del Parlamento Europeo y del Consejo, de 11 de abril de 2024, por el que se modifica el Reglamento (UE) nº 910/2014 en lo que respecta al establecimiento del **Marco Europeo de Identidad Digital**.
- **Publicación DOUE**: 30 de abril de 2024 (serie L, identificador ELI `reg/2024/1183`).
- **Entrada en vigor**: 20 de mayo de 2024 (a los 20 días de la publicación).
- **Naturaleza**: Reglamento (directamente aplicable, no requiere transposición), pero su aplicación efectiva depende de los actos de ejecución.

### Qué introduce (estructura nueva en el 910/2014)
El grueso del régimen de la wallet entra como **artículos "5a" y siguientes** insertados en el 910/2014:
- **Art. 5a — European Digital Identity Wallets**: obligación de los Estados de proveer wallet(s); requisitos funcionales de alto nivel; voluntariedad de uso para el ciudadano (art. 5a(15): nadie puede ser discriminado por no usarla); gratuidad para personas físicas; habilitación a la Comisión para adoptar actos de ejecución sobre funciones núcleo, protocolos, certificación, etc.
- **Art. 5b — Relying Parties (partes usuarias)**: obligaciones de quien pide datos a la wallet; registro de relying parties; principio de minimización (solo pueden pedir lo registrado).
- **Art. 5c / 5d / 5f y conexos — Atestaciones electrónicas de atributos (EAA), certificación y reconocimiento transfronterizo** *(numeración exacta de cada epígrafe sin confirmar contra el consolidado)*.
- Extiende además los **servicios de confianza** (libros de registro electrónicos / ledgers, dispositivos remotos de creación de firma/sello cualificada, etc.).

### Calendario operativo (derivado, atado a los actos de ejecución)
La fecha clave del art. 5a **no cuelga de la entrada en vigor del Reglamento**, sino de la de los actos de ejecución del primer paquete:
- Primer paquete de IAs: en vigor **24 de diciembre de 2024**.
- **Provisión de wallet por los Estados**: ~**24 de diciembre de 2026** (24 meses). *(La fecha exacta varía según la fuente: algunas citan 6-dic-2026 midiendo desde la adopción; sin confirmar contra el texto.)*
- **Aceptación obligatoria por sectores privados regulados** (banca, telecos...): ~**24 de diciembre de 2027** (36 meses). *(Sin confirmar la fecha exacta.)*

## Qué dice la norma vs qué hacemos nosotros
- El Reglamento es **tecnológicamente neutro**: no nombra ISO/ETSI/OpenID. Esos nombres viven en los anexos de los actos de ejecución (ver [[referencias-normativas-desde-ias]]). Por eso en el proyecto la trazabilidad real "qué nos obliga técnicamente" pasa SIEMPRE por el acto de ejecución, no por 2024/1183.
- Principios que sí nos atan directamente y se reflejan en diseño: **control del usuario / minimización de datos** (solo se comparte lo pedido y registrado), **voluntariedad**, **selective disclosure** (habilita el uso de SD-JWT VC / mdoc con divulgación selectiva), y la obligación de **código abierto** de los componentes de la wallet.
- La **ARF** (Architecture and Reference Framework) no es este Reglamento: es la Recomendación (UE) 2021/946 + el documento técnico del repo oficial. El Reglamento la cita como marco de referencia pero no la hace vinculante palabra por palabra (ver ficha de ARF).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **No se cita "910/2014" por casualidad**: casi todos los actos de ejecución se habilitan "en virtud del Reglamento (UE) nº 910/2014" (el texto base modificado), no "en virtud de 2024/1183". Al buscar la base jurídica de un IA verás el 910/2014, no el 1183.
- **La fecha de "wallet obligatoria 2026" baila entre fuentes** (24-dic vs 6-dic) según se mida desde adopción (28-nov-2024) o entrada en vigor (24-dic-2024) de los IAs. Para comprometer una fecha, verificar el art. 5a consolidado, no los blogs.
- El Reglamento **entra en vigor en mayo de 2024 pero "no pasa nada operativo"** hasta que salen los actos de ejecución: todo el calendario real se cuenta desde diciembre de 2024.
- "eIDAS 2" / "eIDAS 2.0" es nombre coloquial; el instrumento jurídico es **2024/1183**, y lo que se aplica es el **910/2014 consolidado**.

## Preguntas abiertas / sin confirmar
- Numeración y alcance exactos de los artículos 5c/5d/5f (EAA, certificación, reconocimiento) contra el texto consolidado de EUR-Lex — verificar antes de citar epígrafes concretos.
- Fecha exacta y literal de la obligación de provisión de wallet (24-dic-2026 vs 6-dic-2026) y de la aceptación por el sector privado (24-dic-2027): confirmar en el articulado del art. 5a consolidado.
- Lista cerrada de todas las habilitaciones (empowerments) para actos de ejecución/delegados que contiene el Reglamento, para cruzarla con el inventario real de IAs publicados (ver [[implementing-acts-mapa]]).

## Referencias
- Fuente oficial: Reglamento (UE) 2024/1183 — EUR-Lex ELI `http://data.europa.eu/eli/reg/2024/1183/oj` (DOUE serie L, 30-04-2024).
- Página de política de la Comisión: `https://digital-strategy.ec.europa.eu/en/policies/eudi-regulation`.
- Reglamento base modificado: Reglamento (UE) nº 910/2014 (eIDAS) — ELI `http://data.europa.eu/eli/reg/2014/910/oj`.
- Material interno relacionado: [[implementing-acts-mapa]], [[referencias-normativas-desde-ias]]; `../AGENTE.md` (indexación RAG de los PDFs completos).
- Personas que saben de esto: (por asignar).

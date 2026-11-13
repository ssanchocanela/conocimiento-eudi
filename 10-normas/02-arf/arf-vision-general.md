---
tema: ARF — Architecture and Reference Framework (visión general)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF (repo oficial eu-digital-identity-wallet)"
version_norma: ARF v3.0.0 (2026-07-23)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, eidas2, wallet, trust, overview]
capa: curado             # interno | curado
id: arf-vision-general
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF v3.0.0 (2026-07-23)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-referencias-normativas }
---

# ARF — Architecture and Reference Framework (visión general)

## En una frase
El ARF es el documento marco oficial de la Comisión Europea que define la arquitectura, los requisitos y los estándares técnicos que debe cumplir la EUDI Wallet (cartera de identidad digital europea) para ser interoperable y conforme con el Reglamento eIDAS 2.

## Contexto / dónde encaja
- Es la "biblia" técnica común de la EUDI Wallet: no es ley en sí, sino el instrumento que traduce el Reglamento (UE) 2024/1183 (eIDAS 2) y sus actos de ejecución (Commission Implementing Regulations, CIR) en requisitos concretos y en una lista de estándares normativos.
- Lo mantiene la Comisión junto con el *European Digital Identity Cooperation Group* y las organizaciones europeas de normalización (ESO: CEN, ETSI...).
- Todo el corpus técnico del proyecto se cuelga de aquí: formatos de credencial (PID/mDL), protocolos de emisión y presentación (OpenID4VCI/VP), confianza (trusted lists ETSI) y firma. Ver la ficha hermana [[arf-referencias-normativas]] para el detalle de estándares.

## Cómo funciona (lo real, no la teoría)
**Versión vigente confirmada: v3.0.0, publicada el 2026-07-23** (release "Latest" en el repo oficial; verificado vía GitHub Releases y la API). Novedad principal de la rama v3: un *Conformance Framework* con casos de prueba reutilizables para evaluar requisitos funcionales de las wallets, y alineación con los CIR adoptados en 2024–2025.

Historial reciente de versiones (para datar material antiguo del corpus): v2.9.0 (may-2026), v2.8.0 (feb-2026), v2.7.x (nov-2025), v2.6.0 (oct-2025), v2.5.0 (sep-2025); la rama 1.x (1.4, 1.5) es de 2024–inicios 2025. El esquema de numeración ha sido inconsistente entre PDFs y tags, así que conviene fiarse del tag del repo, no de la etiqueta embebida en el PDF.

**Estructura del ARF (documento principal + anexos):**
- **Main Document** — 11 secciones (1 Introducción ... 10 Referencias, 11 remite a los anexos). Da el contexto, la arquitectura y el modelo de confianza.
- **Annex 1 — Definitions**: terminología.
- **Annex 2 — High-Level Requirements (HLRs)**: los requisitos de alto nivel, en tres vistas: 2.01 (lista), 2.02 (por tema), 2.03 (por categoría). Es el núcleo "obligacional" del ARF.
- **Annex 3 — Rulebooks**: 3.01 PID Rulebook, 3.02 mDL Rulebook (reglas de cada tipo de credencial: atributos, formatos, codificación).
- **Annex 5 — Design Guides**: 5.01 Design Guide, 5.02 Design Guide – Data Sharing Scenarios. (No hay Annex 4 en la navegación actual.)

Además, fuera del ARF pero coordinadas con él, están las **Technical Specifications (TS1–TS14)** (Trust Mark, WUA, ZKP, registro de Relying Parties, portabilidad de datos, wallet-to-wallet, SCA...), atribuidas a la Comisión + Cooperation Group + ESO.

## Qué dice la norma vs qué hacemos nosotros
El ARF define el *qué* obligatorio (requisitos y estándares); nuestra plataforma implementa el *cómo*. Pendiente de cruzar nuestras implementaciones (EUDIPLO, CEBSI, issuer) contra la versión v3.0.0 para detectar desviaciones; gran parte del código existente se construyó contra versiones 1.x–2.x del ARF, así que puede haber *drift* respecto a la vigente.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- La versión que importa es el **tag del repo GitHub**, no la etiqueta dentro del PDF (que a veces no cuadra). v3.0.0 = 2026-07-23.
- El sitio oficial de documentación redirige de `eu-digital-identity-wallet.github.io/...` a **`eudi.dev/latest/`** (301). Usar `eudi.dev` para la versión viva.
- "Annex 4" no existe en la navegación actual; contenido que antes estaba en anexos (p.ej. Trust Mark) se movió a las Technical Specifications.
- El ARF no es jurídicamente vinculante por sí mismo; la obligatoriedad viene de los actos de ejecución (CIR) que el ARF implementa.

## Preguntas abiertas / sin confirmar
- Fecha exacta del deadline a ciudadanos: la mayoría de fuentes (secundarias) apuntan a **~24 de diciembre de 2026** (24 meses desde la entrada en vigor de los actos de ejecución, Art. 5a del Reglamento 2024/1183); verificar contra el texto del Reglamento. (sin confirmar)
- Si existe ya alguna v3.0.x posterior a v3.0.0 en el momento de usar esta ficha (revisar releases).
- Mapa exacto de qué versión de ARF cumplió cada componente nuestro (pendiente de cruce).

## Referencias
- Fuente oficial (repo): https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework
- Releases (verificación de versión): https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/releases
- Documentación viva: https://eudi.dev/latest/
- Reglamento (UE) 2024/1183 (eIDAS 2): https://eur-lex.europa.eu/eli/reg/2024/1183/oj
- Material interno relacionado: [[arf-referencias-normativas]]
- Personas que saben de esto: "(por asignar)"

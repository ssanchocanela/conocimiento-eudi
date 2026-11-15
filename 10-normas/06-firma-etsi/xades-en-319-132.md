---
tema: XAdES — ETSI EN 319 132-1 (firmas XML avanzadas)
estado: revisado
fuente: norma
version_norma: ETSI EN 319 132-1 V1.3.1 (2024-07)  # Part 1: "Building blocks and XAdES baseline signatures" (texto fuente citado verbatim; ver "Cambios vs versión anterior")
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [firma, etsi, ades, xades, xml, xmldsig, qes, eudi]
capa: curado
id: xades-en-319-132
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI EN 319 132-1 V1.3.1 (2024-07)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cades-en-319-122 }
  - { tipo: referencia, destino: pades-en-319-142 }
  - { tipo: referencia, destino: jades-119-182-1 }
  - { tipo: referencia, destino: creacion-validacion-en-319-102-1 }
  - { tipo: referencia, destino: asic-en-319-162 }
  - { tipo: mandatado-por, destino: reg-2024-2979 }
---

# XAdES — ETSI EN 319 132-1 (XAdES, firmas XML avanzadas)

> Ficha verificada contra el **texto real** de ETSI EN 319 132-1 **V1.3.1 (2024-07)** (versión vigente).
> Todas las citas verbatim de esta ficha (4.1, Scope, 4.3, 6.1 y niveles B-B/B-T/B-LT/B-LTA) se han
> confirmado sin cambios en V1.3.1. Ver "Cambios vs versión anterior".

## Cambios vs versión anterior (V1.2.1 → V1.3.1)
- **Modelo, sintaxis `QualifyingProperties` y los cuatro niveles baseline sin cambios normativos
  relevantes**: las citas (4.1 "shall build on XMLDSIG…", Scope "out of scope and specified in ETSI EN
  319 102-1", 4.3 contenedor, 6.1 "four levels", y las descripciones de B-B/B-T/B-LT/B-LTA) son idénticas.
- El cambio técnico principal afecta al **`ArchiveTimeStamp`** (cl. 5.5.2.1 / 5.5.2.2): se flexibilizan las
  reglas de incorporación del material de validación — para el **primer** `ArchiveTimeStamp` la
  incorporación de datos de validación pasa a ser **opcional**; para el **N+1** sigue siendo **obligatorio**
  incorporar todo el material faltante necesario para validar lo sellado por el `ArchiveTimeStamp` anterior.
  La norma recalca que **los requisitos del nivel B-LTA no han cambiado desde v1.1.1**.
- Resto: cambios editoriales y de redacción. Namespace de `ArchiveTimeStamp` sigue siendo
  `http://uri.etsi.org/01903/v1.4.1#`.

## En una frase
XAdES es el perfil ETSI de firma electrónica avanzada construido sobre **XML Signature (XMLDSIG, W3C)**: la firma XML enriquecida con "qualifying properties" firmadas y no firmadas (sello de tiempo, material de validación, archivo) para dar longevidad y encaje eIDAS.

> Verbatim (4.1): "XAdES signatures shall build on XMLDSIG as specified in [1] by incorporation of XML [5] signed and unsigned [qualifying properties]..."

## Contexto / dónde encaja
Miembro "XML" de la familia AdES, junto a [[cades-en-319-122]] (CMS), [[pades-en-319-142]] (PDF) y [[jades-119-182-1]] (JSON). Históricamente muy usado en administración electrónica y facturación (Facturae, documentos firmados XML). Procedimientos de creación/augmentación/validación **fuera de alcance**, en [[creacion-validacion-en-319-102-1]].

> Verbatim (Scope): "Procedures for creation, augmentation, and validation of XAdES digital signatures are out of scope and specified in ETSI EN 319 102-1 [i.6]."

**Uso en EUDI (Annex IV del Reg. de Ejecución (UE) 2024/2979):** para la firma/sello de la propia wallet, **PAdES es obligatorio**; **XAdES**, JAdES y CAdES **opcionales**. En EUDI su papel es menor (el ecosistema es JSON/CBOR), pero sigue siendo relevante para **interoperar con sistemas legados de e-Administración** y con contenedores [[asic-en-319-162]].

## Estructura de la norma (multiparte)
- **EN 319 132-1** — *Building blocks and XAdES baseline signatures* (esta ficha).
- **EN 319 132-2** — *Extended XAdES signatures*.

## Cómo funciona (lo real, no la teoría)
- **Base**: el elemento `ds:Signature` de XMLDSIG. XAdES cuelga un árbol `QualifyingProperties` con dos ramas:
  > Verbatim (4.3): "The QualifyingProperties element shall act as a container element for all the qualifying information..."; su atributo `Target` "shall refer to the Id attribute of the corresponding ds:Signature."
  - **`SignedProperties`** — "shall contain qualifying properties that are collectively signed by the XML signature" (se garantiza que contribuyen al cálculo de la firma). Contiene a su vez `SignedSignatureProperties` (cualifican la firma: `SigningTime`, `SigningCertificateV2`, `SignaturePolicyIdentifier`...) y `SignedDataObjectProperties` (cualifican los datos firmados).
  - **`UnsignedProperties`** → `UnsignedSignatureProperties`: `SignatureTimeStamp`, referencias/valores de validación, `ArchiveTimeStamp`...
- **Certificado firmante**: `SigningCertificateV2` (las v1 `SigningCertificate`, `SignatureProductionPlace`, `SignerRole` quedan obsoletas en baseline).
- **Modos de empaquetado**: enveloped (dentro del XML firmado), enveloping (la firma envuelve los datos) o detached.
- **Niveles baseline** — exactamente cuatro, incrementales (cada uno cubre lo de los inferiores):
  > Verbatim (6.1): "Clause 6 defines four levels of XAdES baseline signatures ... namely:"
  - **XAdES-B-B** — "B-B level provides requirements for the incorporation of signed and some unsigned qualifying properties when the signature is generated."
  - **XAdES-B-T** — "B-T level provides requirements for the generation and inclusion, for an existing signature, of a trusted token proving that the signature itself actually existed at a certain date and time." (`SignatureTimeStamp`)
  - **XAdES-B-LT** — "B-LT level provides requirements for the incorporation of all the material required for validating the signature ... This level aims to tackle the long term availability of the validation material."
  - **XAdES-B-LTA** — "B-LTA level provides requirements for the incorporation of electronic time-stamps that allow validation of the signature long time after its generation." (`ArchiveTimeStamp`, namespace http://uri.etsi.org/01903/v1.4.1#)

## Qué dice la norma vs qué hacemos nosotros
- (Por completar). Probablemente no se use en el core EUDI; documentar si aparece al interoperar con e-Administración o ASiC.

## Gotchas / cadáveres
- **Versión del texto fuente de esta ficha: V1.3.1 (2024-07)** (vigente; citada verbatim). Historial: V1.0.1 (2015, retirada), V1.1.1 (2016), V1.2.1 (2022-02), V1.3.0 (2024-04, aprobación EN) y V1.3.1 (2024-07, publicación).
- **Canonicalización (C14N)** es la fuente clásica de errores de validación XAdES: cualquier diferencia de serialización del XML rompe la firma. Las `SignedProperties` deben referenciarse e incluirse en el cálculo (`Reference` dedicada).
- `SigningCertificateV2` es la propiedad de baseline; las v1 están obsoletas. No mezclar namespaces de `ArchiveTimeStamp` (el baseline usa v1.4.1#).
- Part 2 (Extended) aparece como V1.1.1 (2016) en fuentes secundarias; confirmar en ETSI. "(sin confirmar)".

## Preguntas abiertas / sin confirmar
- Versión vigente de EN 319 132-2 (Extended); Part 1 ya actualizada a V1.3.1 en esta ficha. "(sin confirmar)" la de Part 2.
- ¿Hay algún flujo del proyecto que consuma/produzca XAdES? Verificar.

## Referencias
- Fuente oficial (citada verbatim): ETSI EN 319 132-1 V1.3.1 (2024-07) — Part 1: "Building blocks and XAdES baseline signatures"; y EN 319 132-2 (Extended). Portal ETSI, búsqueda "319 132".
- Base técnica: W3C XML Signature (XMLDSIG) 1.1.
- Marco EUDI: Reg. de Ejecución (UE) 2024/2979, Annex IV (formatos de firma de la wallet).
- Relacionadas: [[asic-en-319-162]], [[creacion-validacion-en-319-102-1]], [[cades-en-319-122]], [[jades-119-182-1]], [[pades-en-319-142]]

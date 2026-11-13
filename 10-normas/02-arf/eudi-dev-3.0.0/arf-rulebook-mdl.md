---
tema: ARF Annex 3.02 — mDL Rulebook (reglas del mobile Driving Licence)
estado: borrador
fuente: "norma: ARF v3.0.0 Annex 3.02 (mDL Rulebook, working draft)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: (por asignar)
tags: [arf, rulebook, mdl, mdoc, iso-18013-5, iso-18013-7, atributos, driving-licence]
capa: curado
id: arf-rulebook-mdl
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-rulebook-pid }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: iso-18013-7-presentacion-online }
  - { tipo: referencia, destino: arf-vision-general }
  - { tipo: referencia, destino: arf-referencias-normativas }
---

# ARF Annex 3.02 — mDL Rulebook

## En una frase
El mDL Rulebook dice, en esencia, que el **permiso de conducir móvil (mDL) de la EUDI Wallet se codifica exactamente como un mDL ISO/IEC 18013-5 estándar, sin cambios y sin SD-JWT VC** — delegando todo el esquema de atributos en la propia norma ISO.

## Contexto / dónde encaja
- Es el **Annex 3.02** del ARF, hermano del [[arf-rulebook-pid]] (3.01). Son los únicos dos rulebooks que existen en ARF **3.0.0** (no hay rulebook (Q)EAA genérico en este anexo).
- El esquema de atributos del mDL **no lo define el ARF**: lo define ISO/IEC 18013-5. Ver [[iso-18013-5-mdoc-mdl]] para el namespace, los data elements y el modelo de confianza IACA.
- La base legal es la **propuesta de Reglamento 2023/127 (4ª Directiva/Reglamento de permisos de conducir)**, que exige cumplimiento de ISO/IEC 18013-5 y no menciona otros estándares.

## Cómo funciona (lo real, no la teoría)

### Alcance del Rulebook
El documento es **deliberadamente mínimo**. Solo tiene:
- **Capítulo 1 (Introducción)**: define el mDL como atestación específica dentro del ecosistema.
- **Capítulo 2 (mDL attribute schema)**: estructura, tipo, identificadores de data element y organización lógica de atributos obligatorios/opcionales, más cómo los Estados miembros definen atributos nacionales.

> *"This Regulation specifies that mDLs shall comply with the ISO/IEC 18013-5 standard... mDLs issued to a Wallet Unit SHALL NOT be implemented as [SD-JWT VC]-compliant attestations."*

### Formato y encoding
- **Solo mdoc ISO/IEC 18013-5**. Nada de SD-JWT VC (diferencia clave frente al PID, que exige ambos).
- *"No changes need to be made to this data model for an mDL attestation within the EUDI Wallet ecosystem."* — se adopta el modelo de datos ISO **tal cual**.
- **Namespace** (definido en ISO 18013-5, no en el Rulebook): `org.iso.18013.5.1`, con doctype `org.iso.18013.5.1.mDL`. Atributos típicos obligatorios: `family_name`, `given_name`, `birth_date`, `issue_date`, `expiry_date`, `issuing_country`, `issuing_authority`, `document_number`, `portrait`, `driving_privileges`, `un_distinguishing_sign`. Detalle y codificación CBOR en [[iso-18013-5-mdoc-mdl]] y [[cbor-cose-base]].
- Atributos nacionales: los Estados miembros pueden definir namespaces propios por encima del ISO base.

### Firma, device binding y estado
- El Rulebook no añade nada: se aplica el modelo de ISO/IEC 18013-5 — cadena **IACA → Document Signer**, **MSO (Mobile Security Object)** firmado con COSE, y **device key** en el MSO para device binding. Ver [[iso-18013-5-mdoc-mdl]].
- Presentación online: la mecánica add-on va por ISO/IEC 18013-7, no por este Rulebook.

## Qué dice la norma vs qué hacemos nosotros
- (Por asignar) — contrastar con la emisión real de mDL del proyecto (CEBSI): alias de firma por credencial, cadena x5c, namespace y data elements realmente emitidos. Ver notas internas de firma mdoc por credencial.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El Rulebook es casi vacío a propósito**: no lista los atributos; apunta a ISO/IEC 18013-5. Si buscas el namespace o la tabla de data elements, **están en la norma ISO, no aquí**.
- **mDL ≠ PID en formato**: el PID va en mdoc **y** SD-JWT VC; el mDL va **solo** en mdoc. Un mDL emitido como SD-JWT VC es no conforme por diseño.
- Igual que el PID, el texto real se **movió fuera de eudi.dev** al repo `eudi-doc-attestation-rulebooks-catalog` (`rulebooks/mdl/mdl-rulebook.md`). La página `eudi.dev/3.0.0/.../annex-3.02-mDL-rulebook/` solo redirige.
- Es un **working draft sin valor legal** (aviso explícito en cabecera) y el Capítulo 2 remite su lista de referencias a ARF Chapter 10. Numeración irregular (salta de 2.2 a "4 References").
- La base legal no es eIDAS sino el **Reglamento de permisos de conducir 2023/127** — ojo al cruzar competencias.

## Preguntas abiertas / sin confirmar
- Lista exacta de atributos obligatorios/opcionales en el ecosistema EUDI: el Rulebook la delega a ISO 18013-5; confirmar si hay perfil UE que restrinja o amplíe.
- Relación con ISO/IEC 18013-7 para presentación online del mDL (no aparece citada en el Rulebook, pero sí en el stack general del ARF).
- Cómo se gestiona el estado/revocación del mDL (el Rulebook no lo trata).

## Referencias
- Fuente oficial (redirección): https://eudi.dev/3.0.0/annexes/annex-3/annex-3.02-mDL-rulebook/
- Texto real del Rulebook: https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/mdl/mdl-rulebook.md
- Estándares referenciados: ISO/IEC 18013-5 (modelo de datos y namespace mDL) → [[iso-18013-5-mdoc-mdl]]; CBOR/COSE → [[cbor-cose-base]]; (presentación online) ISO/IEC 18013-7 → [[iso-18013-7-presentacion-online]]; base legal: propuesta de Reglamento (UE) 2023/127 (4º de permisos de conducir).
- Fichas relacionadas: [[arf-rulebook-pid]], [[arf-vision-general]], [[arf-referencias-normativas]]
- Personas que saben de esto: (por asignar)

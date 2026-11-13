---
tema: ARF Annex 3.01 — PID Rulebook (reglas del Person Identification Data)
estado: borrador
fuente: "norma: ARF v3.0.0 Annex 3.01 (PID Rulebook v1.7, 2026-07-17)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: (por asignar)
tags: [arf, rulebook, pid, sd-jwt-vc, mdoc, iso-18013-5, atributos, device-binding, revocacion]
capa: curado
id: arf-rulebook-pid
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: 00-indice-y-mapa-referencias }
  - { tipo: referencia, destino: arf-referencias-normativas }
  - { tipo: referencia, destino: arf-rulebook-mdl }
  - { tipo: referencia, destino: token-status-list }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF Annex 3.01 — PID Rulebook

## En una frase
El PID Rulebook fija **qué atributos lleva el Person Identification Data (PID) y en qué dos formatos se codifica** — SD-JWT VC e ISO/IEC 18013-5 (mdoc) — para que cualquier emisor de PID de la UE produzca credenciales interoperables en la EUDI Wallet.

## Contexto / dónde encaja
- Es el **Annex 3.01** del ARF. El PID es la credencial de identidad base sobre la que se apoya el resto del ecosistema (emisión de (Q)EAA, matching de identidad, login).
- Da la capa de "esquema de datos" sobre los formatos genéricos: para mdoc remite a [[iso-18013-5-mdoc-mdl]] y para SD-JWT VC a [[sd-jwt-vc]]; la serialización binaria descansa en [[cbor-cose-base]].
- Las obligaciones legales de atributos vienen del **CIR (UE) 2024/2977** (atributos de PID y EAA); el Rulebook las traduce a identificadores concretos. Ver mapa en [[00-indice-y-mapa-referencias]] y [[arf-referencias-normativas]].
- Complementa a [[arf-rulebook-mdl]] (Annex 3.02), que a diferencia del PID **solo** admite mdoc.

## Cómo funciona (lo real, no la teoría)

### Dos formatos obligatorios en paralelo
El PID se emite en **ambos** formatos (Capítulo 3 = mdoc; Capítulo 4 = SD-JWT VC). Cada formato tiene su propio juego de identificadores de atributo y su propia codificación.

### Identificadores de tipo y namespace
- **mdoc (ISO/IEC 18013-5)**: el *doctype* y el *namespace* son ambos `eu.europa.ec.eudi.pid.1`.
- **SD-JWT VC**: tipo base `urn:eudi:pid:1` (regla PID_14); todos los PID usan el prefijo de namespace `urn:eudi:pid:`. El valor concreto de `vct` se define en ARF Annex 2, Topic 3; el ejemplo doméstico usa `urn:eudi:pid:de:1`.

### Atributos obligatorios (CIR 2.2 y 2.4)
| Data identifier | Atributo ISO (mdoc) | Claim SD-JWT | Codificación mdoc |
|---|---|---|---|
| family_name | family_name | `family_name` | `tstr` |
| given_name | given_name | `given_name` | `tstr` |
| birth_date | birth_date | `birthdate` | `full-date` |
| birth_place | place_of_birth | `place_of_birth` | map (country/region/locality) |
| nationality | nationality | `nationalities` | array alpha-2 |
| portrait | portrait | `picture` | `bstr` / data URL (JPEG) |
| issuing_authority | issuing_authority | `issuing_authority` | `tstr` |
| issuing_country | issuing_country | `issuing_country` | `tstr` |

- `portrait` pasa a obligatorio **24 meses** tras la entrada en vigor del reglamento modificativo, salvo que el usuario opte por no incluirlo (en cuyo caso va vacío).

### Atributos opcionales (CIR 2.3, 2.5, 2.6)
`resident_address` (`address.formatted`), `resident_country` (`address.country`), `resident_state` (`address.region`), `resident_city` (`address.locality`), `resident_postal_code` (`address.postal_code`), `resident_street` (`address.street_address`), `resident_house_number` (`address.house_number`), `personal_administrative_number`, `family_name_birth` (`birth_family_name`), `given_name_birth` (`birth_given_name`), `sex` (numérico, `uint`), `email_address` (`email`), `mobile_phone_number` (`phone_number`), `expiry_date` (`date_of_expiry`), `issuance_date` (`date_of_issuance`), `document_number`, `issuing_jurisdiction`, `trust_anchor` (URL a ancla de confianza legible por máquina), `attestation_legal_category` (indica que la atestación es un PID).

### Reglas de codificación
- **mdoc `place_of_birth`**: map con claves opcionales `country` (alpha-2), `region`, `locality`; al menos una presente.
- **mdoc `nationalities`**: array de códigos alpha-2; nacionalidad desconocida = `QU`, sin nacionalidad = `QS`.
- **`tstr`**: UTF-8, rango Unicode completo, máximo **150 caracteres**.
- **Fechas mdoc**: `full-date` con tag 1004; `tdate` según RFC 3339, sin fracciones de segundo y con offset `Z`.
- **CBOR canónico**: enteros/longitudes mínimos, ítems de longitud definida (RFC 8949). Ver [[cbor-cose-base]].
- **SD-JWT**: cadenas UTF-8, claims anidados con notación `parent.child`; fechas `YYYY-MM-DD` (ISO 8601-1); `sex` numérico (no se usa el `gender` de OIDC).

### Firma y device binding
- **Restricción de clave (v1.7)**: *"Wallet Units SHALL NOT use a PID private key to sign transactional data"* (Sección 5) — la clave privada del PID no puede firmar datos transaccionales.
- **Device binding (SD-JWT VC)**: la clave pública del holder va en el claim `cnf` (JWK) para key binding.
- **mdoc**: el Rulebook no añade mecánica de binding; se aplica la de ISO/IEC 18013-5 (device key en el MSO). Ver [[iso-18013-5-mdoc-mdl]].

### Validez, revocación y confianza
- **Validez técnica (SD-JWT)**: claims `nbf`/`exp`; típicamente corta (días/semanas).
- **Validez administrativa**: `issuance_date`/`expiry_date` del PID lógico; típicamente años.
- **Revocación**: los PID Providers revocan según CIR 2024/2977 y ARF Annex 2, Topic 7. El Rulebook **no fija el mecanismo de estado** (en el ARF general se usa [[token-status-list]]).
- **Confianza**: los Estados miembros notifican a los PID Providers a la Comisión, que publica sus anclas de confianza en una Trusted List pública.

## Qué dice la norma vs qué hacemos nosotros
- (Por asignar) — contrastar contra la implementación EUDIPLO/CEBSI del proyecto: valor real de `vct`, atributos realmente emitidos, y si el PID se emite en ambos formatos o solo uno.
- Pendiente verificar qué mecanismo de estado se usa para el PID en nuestra emisión (Token Status List draft-N).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **El Rulebook se movió de sitio en ARF 3.0.0**: la página `eudi.dev/3.0.0/annexes/annex-3/annex-3.01-pid-rulebook/` ya **no contiene el texto**, solo redirige al repo dedicado `eudi-doc-attestation-rulebooks-catalog` (`rulebooks/pid/pid-rulebook.md`). El contenido real vive ahí.
- Versión del documento PID Rulebook: **v1.7 (2026-07-17)**, cuyo cambio estrella es justo la prohibición de firmar datos transaccionales con la clave del PID.
- `doctype` y `namespace` mdoc son **la misma cadena** (`eu.europa.ec.eudi.pid.1`); no confundir con el `vct` de SD-JWT (`urn:eudi:pid:*`).
- El `vct` concreto **no está en el Rulebook**: se define en ARF Annex 2, Topic 3. El ejemplo `urn:eudi:pid:de:1` es doméstico (alemán), no el valor UE genérico.
- `sex` va como **número** (no texto), y el claim OIDC `gender` explícitamente **no se usa**.
- Códigos de nacionalidad especiales: `QU` (desconocida), `QS` (sin nacionalidad).

## Preguntas abiertas / sin confirmar
- Valor exacto del `vct` UE genérico (fuera del Rulebook, en Annex 2 Topic 3).
- Mecanismo de estado/revocación concreto exigido al PID (el Rulebook lo deja abierto).
- `resident_house_number` aparece en reglas SD-JWT pero no en las tablas del Capítulo 2 — confirmar su estatus.

## Referencias
- Fuente oficial (redirección): https://eudi.dev/3.0.0/annexes/annex-3/annex-3.01-pid-rulebook/
- Texto real del Rulebook: https://github.com/eu-digital-identity-wallet/eudi-doc-attestation-rulebooks-catalog/blob/main/rulebooks/pid/pid-rulebook.md
- Estándares referenciados: ISO/IEC 18013-5 (mdoc) → [[iso-18013-5-mdoc-mdl]]; SD-JWT VC → [[sd-jwt-vc]]; CBOR/COSE (RFC 8610 CDDL, RFC 8949 CBOR, RFC 8943 full-date, RFC 3339) → [[cbor-cose-base]]; CIR (UE) 2024/2977 (atributos) y 2024/2980 (notificación de PID Providers); ISO 3166-1/-2, ISO 8601-1; definiciones de claims OIDC/EKYC.
- Fichas relacionadas: [[arf-rulebook-mdl]], [[arf-vision-general]], [[arf-referencias-normativas]], [[token-status-list]]
- Personas que saben de esto: (por asignar)

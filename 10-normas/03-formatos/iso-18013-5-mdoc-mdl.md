---
tema: ISO/IEC 18013-5 — mdoc / mDL (mso_mdoc)
estado: borrador          # borrador | revisado | curado
fuente: "norma: ISO/IEC 18013-5:2021"
version_norma: ISO/IEC 18013-5:2021
actualizado: 2026-11-12
responsable: (por asignar)
tags: [mdoc, mdl, mso_mdoc, iso18013-5, formatos, cbor, cose]
capa: curado             # interno | curado
id: iso-18013-5-mdoc-mdl
node_type: Estandar
in_force: true
provenance: { instrumento: "ISO/IEC 18013-5:2021", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: usa, destino: cbor-cose-base }
  - { tipo: referencia, destino: iso-18013-7-presentacion-online }
  - { tipo: mandatado-por, destino: reg-2024-2982 }
---

# ISO/IEC 18013-5 — mdoc / mDL (mso_mdoc)

## En una frase
ISO/IEC 18013-5:2021 es la norma que define el **permiso de conducir móvil (mDL)** y, con él, el formato genérico de credencial **mdoc** (`mso_mdoc`) basado en CBOR/COSE: una de las dos familias de formato de credencial soportadas por la EUDI Wallet (la otra es SD-JWT VC).

## Contexto / dónde encaja
- En la EUDI Wallet, el ARF admite dos formatos de credencial: **mdoc** (ISO/IEC 18013-5) y **SD-JWT VC** (ver [[sd-jwt-vc]]). El PID y los atestados tipo documento de identidad/mDL suelen emitirse en mdoc.
- mdoc se apoya directamente en las bases **CBOR y COSE** (ver [[cbor-cose-base]]): la codificación es CBOR y las firmas son estructuras COSE_Sign1.
- La presentación remota/online de un mdoc la añade **ISO/IEC 18013-7** (ver [[iso-18013-7-presentacion-online]]); 18013-5 se centra en la presentación de proximidad (NFC/BLE/QR) y define el modelo de datos reutilizado online.
- La generalización del modelo de 18013-5 a cualquier documento de identidad se recoge en la serie **ISO/IEC 23220** (sin confirmar en detalle aquí).

## Cómo funciona (lo real, no la teoría)
Elementos de la estructura mdoc, tal como se usan en nuestro stack:

- **doctype**: identificador del tipo de documento. El mDL canónico es `org.iso.18013.5.1.mDL`. Para el PID europeo se usan otros doctypes definidos fuera de 18013-5.
- **namespaces**: los elementos de datos (claims) se agrupan por namespace. El namespace del mDL es `org.iso.18013.5.1`. La norma define completamente el doctype y namespace del mDL para interoperabilidad internacional, y **permite namespaces y doctypes domésticos/propios** (así es como el PID y otros atestados reutilizan el contenedor mdoc).
- **IssuerSigned**: la parte firmada por el emisor. Contiene:
  - `nameSpaces`: por cada elemento, un `IssuerSignedItem` con `digestID`, `random` (sal), `elementIdentifier` y `elementValue`. El valor va envuelto para permitir **divulgación selectiva** (el verificador solo recibe los elementos revelados, pero puede comprobar su digest contra el MSO).
  - `issuerAuth`: estructura **COSE_Sign1** que firma el **MSO (Mobile Security Object)**.
- **MSO (MobileSecurityObject)**: objeto que liga la firma del emisor a los **digests por elemento** (`valueDigests` por namespace), al `deviceKeyInfo` (clave pública del dispositivo para device binding), al `docType` y a la validez (`validityInfo`: signed, validFrom, validUntil, expectedUpdate). El certificado del emisor (cadena X.509) viaja en la cabecera COSE `x5chain` (label 33, ver [[cbor-cose-base]]).
- **DeviceSigned**: la parte aportada por el dispositivo del holder en la presentación. Incluye `deviceAuth`, que puede ser **device signature** (COSE_Sign1 con la clave del dispositivo) o **device MAC** (COSE_Mac0, ECDH con el verificador). Esto es el **device binding**: demuestra que quien presenta posee la clave cuya pública está comprometida en el MSO.

Flujo de confianza en la verificación (clause de mecanismos de seguridad de la norma): el verificador (1) valida la cadena del emisor y la firma `issuerAuth` sobre el MSO, (2) recalcula el digest de cada elemento revelado y lo compara con `valueDigests`, (3) comprueba `validityInfo`, y (4) valida `deviceAuth` contra `deviceKey` del MSO.

## Qué dice la norma vs qué hacemos nosotros
- **Transporte**: 18013-5 define la presentación de **proximidad** (device engagement por QR/NFC, data retrieval por BLE/NFC/Wi-Fi Aware). En la EUDI Wallet lo habitual es la presentación **online**, que no está en 18013-5 sino en 18013-7 + OpenID4VP; reutilizamos el *contenedor* mdoc/MSO pero no el transporte de proximidad.
- **doctype/namespace**: usamos los mecanismos de extensión de la norma (doctypes y namespaces propios) para PID y atestados que no son mDL.
- (Completar con las desviaciones concretas de nuestra implementación: emisor, alias de firma por credencial, etc. — ver material interno de CEBSI sobre firma mdoc por credencial.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El valor del elemento (`elementValue`) va dentro de un `IssuerSignedItemBytes` envuelto en un tag CBOR 24 (bstr embebido); el digest se calcula sobre esos **bytes etiquetados**, no sobre el valor "pelado". Un error clásico de interoperabilidad es calcular el digest sobre el payload equivocado.
- El `random`/sal por elemento debe tener entropía suficiente (la norma exige un mínimo); sin él, la divulgación selectiva no protege frente a adivinar valores por el digest.
- La cadena de certificados del emisor va en **`x5chain` (COSE label 33, RFC 9360)**, no en el payload del MSO.
- mdoc es **binario (CBOR)**, no texto como SD-JWT VC: no es legible ni "grepeable" sin un decodificador CBOR.

## Preguntas abiertas / sin confirmar
- Layout exacto campo a campo del MSO y reglas de namespaces: la copia ISO es de pago y con derechos de autor; aquí se resume el alcance y el rol (clause 9, mecanismos de seguridad). (sin confirmar el detalle literal)
- doctypes/namespaces concretos usados para el PID europeo en nuestro despliegue (pendiente de enlazar con la ficha de PID).
- Si existe una edición/corrigendum posterior a 2021 relevante para nosotros. (sin confirmar)

## Referencias
- Fuente oficial: ISO/IEC 18013-5:2021 — "Personal identification — ISO-compliant driving licence — Part 5: Mobile driving licence (mDL) application" — https://www.iso.org/standard/69084.html (texto de pago; no reproducido)
- Serie relacionada: ISO/IEC TS 18013-7 (presentación online) e ISO/IEC 23220 (generalización mdoc)
- Bases técnicas: [[cbor-cose-base]] (CBOR RFC 8949, COSE RFC 9052/9053, x5chain RFC 9360)
- Material interno relacionado: notas CEBSI sobre firma mdoc por credencial (automatic_issuance_key / x5c)
- Personas que saben de esto: (por asignar)

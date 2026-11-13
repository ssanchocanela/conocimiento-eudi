---
tema: Bases CBOR (RFC 8949) y COSE (RFC 9052/9053) para mdoc
estado: borrador          # borrador | revisado | curado
fuente: "norma: RFC 8949 + RFC 9052/9053 (+ RFC 9360)"
version_norma: RFC 8949 (CBOR, STD 94); RFC 9052 (COSE estructuras, STD 96) + RFC 9053 (COSE algoritmos); RFC 9360 (certificados X.509 en COSE)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [cbor, cose, rfc8949, rfc9052, rfc9053, rfc9360, mdoc, formatos, firma]
capa: curado             # interno | curado
id: cbor-cose-base
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 8949 (CBOR, STD 94); RFC 9052 (COSE estructuras, STD 96) + RFC 9053 (COSE algoritmos); RFC 9360 (certificados X.509 en COSE)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: cbor-rfc8949 }
  - { tipo: referencia, destino: cose-rfc9052-9053 }
  - { tipo: referencia, destino: cwt-rfc8392 }
---

# Bases CBOR (RFC 8949) y COSE (RFC 9052/9053) para mdoc

## En una frase
CBOR y COSE son los **cimientos técnicos del formato mdoc**: CBOR es la codificación binaria compacta de los datos, y COSE es cómo se firman/autentican esos datos; sin entenderlos no se depura un mdoc (ver [[iso-18013-5-mdoc-mdl]]).

## Contexto / dónde encaja
- **mdoc** (ISO/IEC 18013-5) **no inventa su propia criptografía**: serializa en CBOR y firma con COSE. El MSO firmado (`issuerAuth`) y la autenticación del dispositivo (`deviceAuth`) son estructuras COSE.
- Es la contrapartida binaria de la pila de SD-JWT VC (ver [[sd-jwt-vc]]), que usa JSON/JWS/JWT (texto).

## Cómo funciona (lo real, no la teoría)
**CBOR — RFC 8949** ("Concise Binary Object Representation"):
- Codificación binaria de datos tipo-JSON pero compacta y sin ambigüedad; es **STD 94** (obsoleta RFC 7049).
- Conceptos que aparecen al depurar mdoc:
  - **Tags**: entre otros, **tag 24** = "bstr que contiene un item CBOR codificado" (se usa para envolver `IssuerSignedItemBytes` y `MobileSecurityObjectBytes`); **tag 0/1** para fechas.
  - **Codificación determinista / canónica**: necesaria para que los **digests sean reproducibles**. Si dos implementaciones codifican el mismo dato de forma distinta, los digests del MSO no cuadran.

**COSE — RFC 9052 (estructuras) + RFC 9053 (algoritmos)** (agosto 2022; ambos obsoletan RFC 8152):
- **RFC 9052**: define las estructuras de firma/MAC/cifrado sobre CBOR. **STD 96**. Es *Standards Track*.
- **RFC 9053**: algoritmos iniciales (ES256, EdDSA, etc.). Es **Informational**, no Standards Track.
- Estructuras usadas en mdoc:
  - **COSE_Sign1**: firma de un único firmante → `issuerAuth` (firma del MSO por el emisor) y la *device signature*.
  - **COSE_Mac0**: MAC de un solo emisor → variante de *device auth* por MAC (ECDH con el verificador).
- En COSE, una clave de mapa se llama **"label"** (para no confundir con "clave" criptográfica); los labels son enteros o strings.

**Certificados X.509 en COSE — RFC 9360**:
- Define cómo transportar/referenciar certificados X.509 en cabeceras COSE. Labels asignados:
  - **x5bag = 32**, **x5chain = 33**, **x5t = 34**, **x5u = 35**.
- En mdoc, la **cadena de certificados del emisor viaja en `x5chain` (label 33)**, en la cabecera (protected/unprotected) del COSE_Sign1 del MSO. Ahí es donde el verificador saca el certificado para validar la firma del emisor contra el trust anchor.

## Qué dice la norma vs qué hacemos nosotros
- mdoc perfila qué algoritmos COSE y qué tipo de device auth (signature vs MAC) se usan; nosotros firmamos el MSO por credencial con el certificado de su clave de emisión (x5c/`x5chain`). (ver notas internas CEBSI de firma mdoc por credencial)
- (Completar con los algoritmos concretos y curvas usados en nuestro emisor.)

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **`x5chain` es label 33 y vive en RFC 9360**, no en RFC 9052/9053. Buscarlo en la spec de COSE "base" lleva a callejón sin salida.
- **tag 24 (bstr envuelto)**: los digests del MSO se calculan sobre los **bytes CBOR etiquetados** (`IssuerSignedItemBytes`), no sobre el valor decodificado. Confundir esto es la causa nº1 de "el digest no coincide".
- **Codificación determinista**: sin canonicalización CBOR consistente, firmas y digests fallan entre implementaciones aunque los datos "sean los mismos".
- RFC 9053 es **Informational**: los algoritmos pueden ampliarse por otros RFCs/registros IANA; no asumir que la lista es cerrada.
- COSE_Sign1 tiene cabeceras **protected** (incluidas en la firma) y **unprotected**; dónde pongas `x5chain`/`alg` importa para la verificación.

## Preguntas abiertas / sin confirmar
- Algoritmos/curvas exactos exigidos por nuestro perfil de emisor (p.ej. ES256 vs ES384) y dónde difieren por credencial. (pendiente)
- Si usamos `x5chain` en cabecera protegida o no protegida en todos los emisores. (verificar)

## Referencias
- CBOR: RFC 8949 — "Concise Binary Object Representation (CBOR)" (STD 94, dic 2020) — https://www.rfc-editor.org/rfc/rfc8949.html
- COSE estructuras: RFC 9052 — "CBOR Object Signing and Encryption (COSE): Structures and Process" (STD 96, ago 2022) — https://www.rfc-editor.org/rfc/rfc9052.html
- COSE algoritmos: RFC 9053 — "COSE: Initial Algorithms" (ago 2022, Informational) — https://www.rfc-editor.org/rfc/rfc9053.html
- Certificados en COSE: RFC 9360 — "COSE: Header Parameters for Carrying and Referencing X.509 Certificates" (x5chain = 33) — https://www.rfc-editor.org/rfc/rfc9360.html
- Consumidor de estas bases: [[iso-18013-5-mdoc-mdl]]
- Fichas IETF por RFC (texto real): [[cbor-rfc8949]], [[cose-rfc9052-9053]], [[cwt-rfc8392]]
- Personas que saben de esto: (por asignar)

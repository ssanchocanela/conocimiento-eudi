---
tema: CBOR (RFC 8949) — codificación binaria base de mdoc
estado: revisado          # borrador | revisado | curado
fuente: "norma: RFC 8949 (IETF, STD 94)"
version_norma: RFC 8949 (STD 94, diciembre 2020; obsoleta RFC 7049)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [cbor, rfc8949, formatos, mdoc, serializacion, deterministic-encoding]
capa: curado             # interno | curado
id: cbor-rfc8949
node_type: Estandar
in_force: true
provenance: { instrumento: "RFC 8949 (STD 94, diciembre 2020; obsoleta RFC 7049)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: cbor-cose-base }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: cose-rfc9052-9053 }
  - { tipo: referencia, destino: cwt-rfc8392 }
  - { tipo: referencia, destino: sd-jwt-vc }
---

# CBOR (RFC 8949) — codificación binaria base de mdoc

## En una frase
CBOR es la **codificación binaria compacta tipo-JSON** sobre la que se serializa mdoc; entender sus tags y su codificación determinista es imprescindible para depurar digests y firmas (ver [[cbor-cose-base]], [[iso-18013-5-mdoc-mdl]]).

## Contexto / dónde encaja
- Es la capa de serialización bajo COSE ([[cose-rfc9052-9053]]) y bajo CWT ([[cwt-rfc8392]]).
- mdoc (ISO 18013-5) codifica todas sus estructuras (`IssuerSigned`, MSO, `DeviceResponse`) en CBOR.
- Contrapartida binaria del mundo JSON/JWT de [[sd-jwt-vc]].

## Cómo funciona (lo real, no la teoría)
Cita verbatim (abstract):
> "The Concise Binary Object Representation (CBOR) is a data format whose design goals include the possibility of extremely small code size, fairly small message size, and extensibility without the need for version negotiation." (RFC 8949, Abstract)

- **STD 94**, Standards Track; obsoleta RFC 7049 manteniendo compatibilidad de formato.
- **Tipos mayores** (major types): 3 bits altos del primer byte seleccionan el tipo (enteros, bstr, tstr, arrays, maps, tags, simples/floats).
- **Tag 24 — item CBOR embebido** (§3.4.5.1, Tabla de tags):
  > "Tag number 24 (CBOR data item) can be used to tag the embedded byte string as a single data item encoded in CBOR format. Contained items that aren't byte strings are invalid." (§3.4.5.1)
  Es el tag que envuelve `IssuerSignedItemBytes` y `MobileSecurityObjectBytes` en mdoc.
- **Tags 32/33/34**: URI, base64url, base64 respectivamente (ojo: el `33` de CBOR es base64url, **no** el `x5chain=33` de COSE — son registros distintos).

## Qué dice la norma vs qué hacemos nosotros
- mdoc exige **codificación determinista** para que los digests del MSO sean reproducibles. Requisitos núcleo (§4.2.1), verbatim:
  > "Preferred serialization MUST be used." / "Indefinite-length items MUST NOT appear." / "The keys in every map MUST be sorted in the bytewise lexicographic order of their deterministic encodings." (§4.2.1)
- Nosotros confiamos en la librería CBOR del stack para cumplir esto; conviene verificar que aplica codificación determinista (preferred + maps ordenados).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **Los digests del MSO se calculan sobre los bytes CBOR del item etiquetado con tag 24** (`...Bytes`), no sobre el valor decodificado. Causa nº1 de "el digest no coincide".
- Sin **codificación determinista** consistente (preferred serialization, sin longitudes indefinidas, maps ordenados bytewise), dos implementaciones producen bytes distintos para "el mismo dato" y las firmas/digests fallan.
- Tag 33 significa cosas distintas en CBOR (base64url) y en COSE (x5chain). No confundir.

## Preguntas abiertas / sin confirmar
- Confirmar que la librería CBOR del emisor aplica *core deterministic encoding* en todas las rutas de firma. (verificar)

## Referencias
- Fuente oficial: RFC 8949 — "Concise Binary Object Representation (CBOR)" (STD 94, dic 2020) — https://www.rfc-editor.org/rfc/rfc8949.html
- Ficha curada relacionada: [[cbor-cose-base]]
- Consumidores: [[cose-rfc9052-9053]], [[cwt-rfc8392]], [[iso-18013-5-mdoc-mdl]]
- Personas que saben de esto: "(por asignar)"

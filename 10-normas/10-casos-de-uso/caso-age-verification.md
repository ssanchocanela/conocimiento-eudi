---
tema: Caso de uso — Verificación de edad (Age Verification)
estado: borrador
fuente: "CE Use case manual: age verification"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, edad, age-verification, selective-disclosure, zkp, mdoc, 23220-2, dsa]
capa: curado
id: caso-age-verification
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — Age Verification Manual (digital-building-blocks, pág. 930450954)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: referencia, destino: etsi-tr-119-476-seleccion-disclosure-zkp }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: usa, destino: openid4vci }
  - { tipo: usa, destino: openid4vp }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Verificación de edad

## En una frase
Probar que se supera un **umbral de edad** (16/18/21) con una credencial verificable en la wallet usando
**selective disclosure** (confirmar la edad **sin revelar la fecha de nacimiento**), más seguro que mostrar
pasaporte o DNI.

## User journey (según el manual)
1. El usuario quiere acceder a un servicio online con contenido para adultos.
2. El servicio solicita verificación de **ser mayor de 18** mediante una interfaz estándar de la wallet.
3. La wallet notifica la solicitud pendiente (incluye nombre e identidad del solicitante).
4. El usuario consiente; la wallet usa una credencial emitida por una **autoridad de confianza** (p. ej.
   registro civil) para generar una **prueba criptográfica** de cumplir el requisito de edad.
5. El servicio la verifica al instante **sin ver datos excedentes**. Acceso concedido.

## Atestación y formato
- **Proof of age attestation**. "The attestation format used is **ISO mDoc**"; modelo de datos basado en los
  esquemas de atributos de **ISO/IEC 18013-5** e **ISO/IEC 23220-2**. Ver [[iso-18013-5-mdoc-mdl]].
- Protocolos: **OpenID4VCI** (emisión, opcional — "los emisores pueden usar protocolos alternativos"),
  **OpenID4VP** (presentación), **W3C Digital Credentials API**. Ver [[openid4vci]], [[openid4vp]].
- **Zero-knowledge proof**: "soporte próximo". Ver el tratamiento de selective disclosure / ZKP en
  [[etsi-tr-119-476-seleccion-disclosure-zkp]].

## Base legal (verbatim del manual)
- **Artículo 28 de la Digital Services Act (DSA)**: medidas apropiadas y proporcionadas para proteger a
  menores. *(La página no cita Implementing Regulations numeradas.)*
- Anclaje general del ecosistema: **Reglamento (UE) 2024/1183** → [[reg-2024-1183]].

## Estado / gobernanza
- "En **octubre de 2025** la Comisión publicó la **segunda versión del *EU age-verification blueprint***", con
  especificaciones técnicas e implementación **open-source**. EM pilotando: Chipre, Dinamarca, Grecia, España,
  Francia, Italia.
- Gobernanza: *trusted list* de proveedores de proof-of-age **desplegada y gestionada por la Comisión**; los
  EM notifican sus emisores acreditados para verificación transfronteriza; los verificadores comprueban que el
  emisor está en la lista.

## Procedencia
CE — *Age Verification Manual*, `.../pages/930450954/...`. Consultado 2026-11-16.

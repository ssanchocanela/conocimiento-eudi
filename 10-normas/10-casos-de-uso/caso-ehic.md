---
tema: Caso de uso — Tarjeta Sanitaria Europea (EHIC) digital
estado: borrador
fuente: "CE Use case manual: European Health Insurance Card (EHIC)"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, ehic, salud, seguridad-social, sd-jwt-vc, w3c-vc, oid4vci, esspass]
capa: curado
id: caso-ehic
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — EHIC Manual (digital-building-blocks, pág. 930453001)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: usa, destino: sd-jwt-vc }
  - { tipo: usa, destino: openid4vci }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Tarjeta Sanitaria Europea (EHIC) digital

## En una frase
La **EHIC** da acceso a asistencia sanitaria estatal médicamente necesaria durante estancias temporales en
otros Estados (UE + Islandia, Liechtenstein, Noruega, Suiza y Reino Unido) en las mismas condiciones que un
residente local; se podrá almacenar una **EHIC digital** en la wallet como prueba de aseguramiento.

## User journey (según el manual)
1. El usuario almacena su **EHIC digital** en la wallet.
2. De viaje, acude a una clínica; en recepción le piden presentar la EHIC digital.
3. El proveedor inicia la verificación mostrando un **QR**.
4. El usuario lo escanea; la wallet **verifica la identidad del proveedor** y pide consentimiento; transmite
   **EHIC + datos PID**.
5. Accede a la asistencia; el proveedor intercambia la información de **reembolso** con las instituciones de
   seguridad social.

## Atestación y formato
- **EHIC attestation**. "DC4EU la ha pilotado usando el formato de credencial **IETF SD-JWT-VC**"; modelo de
  datos basado en el **W3C Verifiable Credentials Data Model**. Prueba: "se usa el *JWT proof type* conforme a
  **OID4VCI**, implementado con **ES256**." Ver [[sd-jwt-vc]], [[openid4vci]].

> La verificación **actual** descrita en la página es la del plástico (OCR); la página no detalla un protocolo
> de presentación digital específico más allá del QR/wallet.

## Base legal (verbatim del manual)
- **Regulation (EC) 883/2004** (coordinación de seguridad social; **arts. 19, 27(1)**).
- **Regulation (EC) 987/2009** (procedimiento de aplicación; **art. 25(A) y (C)**).
- **Decisiones S1 y S2** (jun 2009) y **S11** (dic 2020) de la *Administrative Commission for the coordination
  of social security*.
- "La emisión de EHICs en la EUDI Wallet **no está mandada ni prohibida** por el Derecho de la Unión."
  Anclaje general del ecosistema: **Reglamento (UE) 2024/1183** → [[reg-2024-1183]]. *(Actos de seguridad
  social sin nodo propio.)*

## Estado / gobernanza
- EHIC en plástico/papel desde **2004**. Pilotado por el LSP **DC4EU** (añadió soporte de **revocación** en
  tiempo real sobre la infraestructura existente).
- Próximos pasos: el **Programa de Trabajo 2026** de la Comisión incluye una propuesta legislativa para el
  **European Social Security Pass (ESSPASS)** dentro del *Fair labour mobility package*, prevista para **Q3 2026**.
- Gobernanza: *Administrative Commission for the coordination of social security*; instituciones de seguridad
  social / *liaison bodies*; proveedores sanitarios.

## Procedencia
CE — *EHIC Manual*, `.../pages/930453001/EHIC`. Consultado 2026-11-16.

---
tema: Caso de uso — Receta electrónica (ePrescription) vía Health ID
estado: borrador
fuente: "CE Use case manual: ePrescription"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, ereceta, salud, health-id, myhealth-eu, ehds, mdl-format, pub-eaa]
capa: curado
id: caso-eprescription
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — ePrescription Manual (digital-building-blocks, pág. 930452930)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: usa, destino: iso-18013-7-presentacion-online }
  - { tipo: usa, destino: openid4vci }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Receta electrónica (ePrescription)

## En una frase
El ciudadano presenta su wallet en la farmacia; el farmacéutico identifica, **recupera la receta del sistema
nacional** y dispensa. Clave: la wallet **NO almacena** la receta, sino una **Health ID attestation**
compatible con **MyHealth@EU**; los datos de receta/dispensación viven en el sistema de salud digital.

## User journey (según el manual)
1. El usuario tiene una **Health ID attestation** en su wallet.
2. El médico prescribe y registra los datos en el sistema de receta electrónica conectado a **MyHealth@EU**.
3. En la farmacia elegida, el usuario presenta la Health ID attestation.
4. El farmacéutico la escanea, **recupera la receta** del sistema, y **dispensa**.
5. Envía los datos de **dispensación** de vuelta al sistema.

## Atestación y formato
- **Health ID attestation**: "usa el formato **mDL (ISO/IEC 18013-5)**". Contiene país de afiliación, ID de
  seguro, ID de paciente, ID de institución, nombre, fecha de nacimiento y metadatos según especificaciones
  **MyHealth@EU**. Ver [[iso-18013-5-mdoc-mdl]].
- Presentación remota: **ISO/IEC TS 18013-7** (ver [[iso-18013-7-presentacion-online]]). Emisión: **OpenID4VCI**
  "v1.0 adoptada en septiembre de 2025" (ver [[openid4vci]]).

## Base legal (verbatim del manual)
- **Regulation (UE) 2025/327** sobre el **European Health Data Space (EHDS)**: conexión obligatoria de EM y
  farmacias a MyHealth@EU (**art. 23**); interoperabilidad de recetas **desde el 26 de marzo de 2029**.
- **Directive 2011/24/UE** (derechos de pacientes en asistencia transfronteriza; reconocimiento de recetas).
- El uso de wallets para ePrescription "**no está específicamente mandado legalmente**"; posible definición de
  la Health ID attestation en un **implementing act bajo el EHDS** (p. ej. **art. 16**). El EHDS referencia el
  EU Digital Identity Regulation → [[reg-2024-1183]]. *(Actos sectoriales de salud sin nodo propio.)*

## Estado / gobernanza
- **MyHealth@EU** operativo desde **2019** con 15 países. Pilotado por el LSP **POTENTIAL**. "Algunas
  especificaciones de MyHealth@EU podrían requerir actualización para soportar EUDI."
- Gobernanza: **MyHealth@EU** (infraestructura transfronteriza, art. 23 EHDS), **National Contact Points for
  eHealth**, *trusted list* para proveedores **PuB-EAA** bajo el EUDI Regulation (registro de emisores de
  Health ID), vendors de sistemas de farmacia.

## Procedencia
CE — *ePrescription Manual*, `.../pages/930452930/ePrescription`. Consultado 2026-11-16.

---
tema: Caso de uso — Permiso de conducir móvil (mDL)
estado: borrador
fuente: "CE Use case manual: mobile driving licence (mDL)"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, mdl, permiso-conducir, iso-18013-5, iso-18013-7, proximidad]
capa: curado
id: caso-mdl
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — mobile driving licence Manual (digital-building-blocks, pág. 929202846)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: referencia, destino: permiso-conduccion-movil-mdl }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: usa, destino: iso-18013-7-presentacion-online }
  - { tipo: usa, destino: arf-rulebook-mdl }
  - { tipo: ancla-en, destino: reg-2024-1183 }
---

# Caso de uso — Permiso de conducir móvil (mDL)

## En una frase
La **mDL** es la atestación electrónica que prueba el derecho a conducir cierto tipo de vehículo,
verificable en **alquiler de coches, controles de carretera** e identificación electrónica (remota y en
proximidad) cuando el verificador la acepte.

## User journey (según el manual)
- **Alquiler**: el usuario reserva online; el servicio pide **mDL + prueba de identidad**; comparte PID y
  mDL vía wallet; al recoger el coche, se revalida la reserva y se verifica la identidad en persona.
- **Control de carretera**: la policía pide el permiso; el conductor comparte el **QR de la mDL**; el agente
  verifica escaneando (Bluetooth / Wi-Fi Aware) o por **NFC**, comprobando validez y categorías.

## Atestación y formato
- Atestación: **mDL**. "mDL for EUDI wallets will use the **ISO/IEC 18013-5/7** standard"; modelo de datos
  en **ISO 18013-5** (ver [[iso-18013-5-mdoc-mdl]], [[iso-18013-7-presentacion-online]]).
- **ARF Annex 4**: blueprints de verificación en proximidad (*supervised* / *unsupervised flow*). Ver
  [[arf-rulebook-mdl]] y, para la capa normativa del permiso, [[permiso-conduccion-movil-mdl]].

## Base legal (según el manual)
- Anclaje general: **Reglamento (UE) 2024/1183** (eIDAS 2) → [[reg-2024-1183]].
- La **nueva Directiva de permisos de conducción**: "adopción prevista en el segundo semestre de 2025";
  referenciaría **ISO/IEC 18013-5**, establecería emisión por defecto, reconocimiento mutuo y la obligación
  de emitir/aceptar mDL y de emitirla a las EUDI Wallets. Las **especificaciones técnicas** de la atestación
  se detallarán en un **implementing act**. *(Directiva y acto aún no fichados como nodo.)*

> **Errata de la web oficial**: la sección legal de esta página se rotula "Legislation behind the age
> verification use case" — es un error visible de la propia página, no un dato real.

## Estado / gobernanza
- mDL con otros estándares: Austria, Chipre, Dinamarca, Francia, Grecia, Italia, Polonia, Portugal, Eslovaquia.
- Planificada sin validez legal aún: Bélgica, Chequia, Estonia, Finlandia, Alemania, Irlanda, Letonia,
  Lituania, Países Bajos, Luxemburgo, **España**.
- Pilotado por el LSP **POTENTIAL** (NOBID en proximidad). Los EM notificarían a la Comisión los emisores
  autorizados y la Comisión publicaría la lista.

## Procedencia
CE — *mobile driving licence Manual*, `.../pages/929202846/...`. Consultado 2026-11-16.

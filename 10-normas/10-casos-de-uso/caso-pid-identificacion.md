---
tema: Caso de uso — Identificación basada en PID en servicios online
estado: borrador
fuente: "CE Use case manual: PID-based identification for online services"
version_norma: Manual CE (instantánea 2026-11-16); no es norma
actualizado: 2026-11-16
responsable: (por asignar)
tags: [caso-de-uso, pid, identificacion, online, oid4vci, oid4vp, mdoc, w3c-vc]
capa: curado
id: caso-pid-identificacion
node_type: CasoDeUso
in_force: true
provenance: { instrumento: "CE — PID Identification Manual (digital-building-blocks, pág. 930451131)", fecha_consulta: 2026-11-16 }
relations:
  - { tipo: referencia, destino: catalogo-casos-de-uso }
  - { tipo: usa, destino: arf-rulebook-pid }
  - { tipo: usa, destino: iso-18013-5-mdoc-mdl }
  - { tipo: usa, destino: iso-18013-7-presentacion-online }
  - { tipo: usa, destino: openid4vci }
  - { tipo: usa, destino: openid4vp }
  - { tipo: ancla-en, destino: reg-2024-1183 }
  - { tipo: ancla-en, destino: reg-2024-2977 }
  - { tipo: ancla-en, destino: reg-2024-2979 }
  - { tipo: ancla-en, destino: reg-2024-2982 }
---

# Caso de uso — Identificación basada en PID en servicios online

## En una frase
Un proveedor de servicios online identifica al usuario **verificando su PID** (Person Identification
Data: nombre, fecha de nacimiento, nacionalidad… emitido y firmado por el Estado miembro) presentado
desde la EUDI Wallet, y le da acceso. Es el caso de uso **núcleo** de la cartera.

## User journey (según el manual)
1. **Obtención del PID**: tras configurar la wallet, el usuario se conecta a un *digital ID Issuer*
   designado por su Estado miembro, que autentica su identidad y emite el PID a la wallet.
2. **Uso**: el usuario quiere acceder a la plataforma de un proveedor de servicios.
3. El proveedor **solicita el PID**; el usuario revisa y acepta compartir.
4. El proveedor comprueba **validez y autenticidad** del PID y concede acceso.

## Atestación y formato
- Atestación: **PID**. Dos modos de interoperabilidad perfilados por los Implementing Acts: **modo W3C VC**
  y **modo mdoc ISO/IEC 18013-5/-7**. Ver [[iso-18013-5-mdoc-mdl]], [[iso-18013-7-presentacion-online]].
- Emisión y presentación: **OpenID4VCI** / **OpenID4VP** (ver [[openid4vci]], [[openid4vp]]). Flujo de
  emisión descrito en el **ARF Annex 4** (ver [[arf-rulebook-pid]]).

## Base legal (verbatim del manual)
- Reglamento (UE) 910/2014 (eIDAS) y **Reglamento (UE) 2024/1183** (eIDAS 2), **art. 5f**.
- Implementing Regulation **2024/2977** (emisión/gestión/revocación de PID y EAA) → [[reg-2024-2977]].
- Implementing Regulation **2024/2979** (integridad y funcionalidades núcleo de la wallet) → [[reg-2024-2979]].
- Implementing Regulation **2024/2981** (marco de certificación) — *sin nodo propio en el corpus; citado aquí.*
- Implementing Regulation **2024/2982** (protocolos e interfaces para intercambio seguro de PID/EAA) → [[reg-2024-2982]].
- **GDPR**: minimización de datos.

## Estado / gobernanza
- Pilotado por los LSP **POTENTIAL, EWC, DC4EU**. Sobre OID4VCI, el manual anota "adopción formal esperada
  en el ecosistema en 2025". Reg. 2024/1183 obliga a los EM a emitir al menos una wallet **a finales de 2026**.
- Confianza **federada**: emisores de PID designados por los EM y notificados por los mecanismos oficiales UE;
  infraestructura central de *trust list* sobre la EU trust list; relying parties registradas según procesos
  nacionales. Ver [[modelo-confianza-eudi]].

## Procedencia
CE — *PID Identification Manual*, `.../pages/930451131/PID+Identification+Manual`. Consultado 2026-11-16.
El manual es la lectura oficial de la CE; ante discrepancia con la norma, **manda la norma**.

---
tema: ARF v3.0.0 — Roles del ecosistema EUDI Wallet (Sección 3)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Main Document §3 (eudi.dev/3.0.0)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, roles, actores, wallet-provider, pid-provider, relying-party, trust, registrar]
capa: curado             # interno | curado
id: arf-roles-ecosistema
node_type: Concepto
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-modelo-confianza }
  - { tipo: referencia, destino: arf-flujos-emision-presentacion }
  - { tipo: referencia, destino: arf-main-document }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
---

# ARF v3.0.0 — Roles del ecosistema EUDI Wallet (Sección 3)

## En una frase
La Sección 3 del Main Document define ~20 roles (actores) del ecosistema EUDI Wallet y las relaciones entre ellos; una misma entidad puede desempeñar varios roles si cumple los requisitos de cada uno.

## Contexto / dónde encaja
- Es el vocabulario de actores sobre el que se construyen el modelo de confianza ([[arf-modelo-confianza]]) y los flujos ([[arf-flujos-emision-presentacion]]). Resumen general en [[arf-main-document]].
- Enlaza con el marco legal eIDAS 2 ([[eidas2-reglamento]]): muchos roles (QTSP, QEAA Provider, CAB...) son figuras jurídicas del Reglamento.

## Cómo funciona (lo real, no la teoría)

### Roles principales
| Rol | Qué hace |
|---|---|
| **User** | Controla la Wallet Unit; recibe, guarda y presenta PID y atestaciones; crea firmas y seudónimos. |
| **Wallet Provider** | Pone a disposición una Wallet Solution certificada; responsable de todos los componentes de la Wallet Unit; emite WIA y KA. |
| **PID Provider** | Verifica la identidad del usuario a garantía Alta, emite el PID y ofrece comprobaciones de validez preservando privacidad. |
| **QEAA Provider** | Emite atestaciones cualificadas (QEAA) como QTSP; sus trust anchors van en una **Trusted List**. |
| **PuB-EAA Provider** | Emite atestaciones en nombre de un organismo público responsable de una fuente auténtica; **no** es QTSP; va en un LoTE. |
| **EAA Provider (no cualificado)** | Emite atestaciones no cualificadas, gobernadas sobre todo por reglas sectoriales; no listado por la Comisión. |
| **QESRC Provider** | Ofrece creación remota de firmas/sellos cualificados mediante QSCD remoto. |
| **Authentic Source** | Posee los datos autoritativos de atributos (dirección, estado civil, licencias...) y expone interfaces de verificación a los QEAA Providers. |
| **Relying Party** | Proveedor de servicio que pide y recibe atributos de una Wallet Unit. |
| **Relying Party Service** | Servicio diferenciado dentro de una RP, con identificador propio, para separar datos y certificados de otros servicios. |
| **Relying Party Instance** | El sistema HW/SW concreto que interactúa con las Wallet Units y se autentica con su access certificate. |
| **Intermediary** | Se conecta a Wallet Units por cuenta de otras RP y les traslada los atributos; no almacena el contenido de la transacción. |

### Supervisión, registro e infraestructura de confianza
| Rol | Qué hace |
|---|---|
| **Trusted List / LoTE Provider** | Mantiene y publica Trusted Lists (para QTSPs) o Lists of Trusted Entities (LoTEs, para el resto de providers del ecosistema). Ver [[etsi-119-612-trusted-lists]]. |
| **Registrar** | Registra PID Providers, attestation providers y Relying Parties, y asigna identificadores únicos a nivel UE. |
| **Access Certificate Authority (Access CA)** | Emite los access certificates que permiten a una entidad autenticarse ante las Wallet Units; sus trust anchors se publican en un LoTE. Ver [[access-certificates-y-registros]]. |
| **Provider of Registration Certificates** | Emite registration certificates (JWT) que declaran el alcance registrado de cada entidad, vinculados a su access certificate. Ver [[etsi-119-475-rp-registration]]. |
| **Conformity Assessment Body (CAB)** | Organismo acreditado que certifica Wallet Solutions y audita QTSPs. |
| **National Accreditation Body (NAB)** | Acredita a los CABs y los supervisa bajo regulación UE. |
| **Supervisory Body** | Designado por los Estados Miembros; revisa el funcionamiento de Wallet Providers y otros actores. |
| **Device Manufacturer / Subsystem Provider** | Suministra la plataforma subyacente (HW, OS, secure elements, librerías, app stores) sobre la que corre la Wallet Unit. |
| **Attestation Scheme Provider** | Define tipos de atestación y publica un Rulebook legible + un scheme machine-readable correspondiente. |

### Artefactos (no son roles, pero se definen aquí)
- **Wallet-Relying Party Access Certificate:** certificado X.509 emitido por una Access CA; permite a una Relying Party Instance autenticarse ante la Wallet Unit; ligado a una instancia e identificador de servicio concretos.
- **Key Attestation (KA)** y **Wallet Instance Attestation (WIA):** emitidos por el Wallet Provider a la Wallet Unit; cubren respectivamente el key store y la instancia de la app.

### Relaciones clave
- **Cadena de registro:** el Registrar registra la entidad → recibe access certificates de una Access CA y registration certificates de un *provider of registration certificates*; ambos certificados llevan los mismos identificadores, de modo que la Wallet Unit confirma que pertenecen a la misma entidad.
- **Listas de confianza:** solo los **QEAA Providers** aparecen en Trusted Lists. Wallet Providers, PID Providers, PuB-EAA Providers, Access CAs y providers de registration certificates van en **LoTEs** publicados por la Comisión. Las **Relying Parties no tienen lista**; se confía en ellas vía access certificate.
- **Notificación:** PID y attestation providers son además notificados a la Comisión por su Estado Miembro (proceso distinto del registro ante el Registrar).
- **Jerarquía de RP:** una Relying Party puede tener varios Services e Instances; un intermediary actúa por cuenta de RPs intermediadas.
- **Supervisión:** NAB acredita CABs → CABs certifican wallets y auditan QTSPs → Supervisory Bodies revisan el ecosistema.

## Qué dice la norma vs qué hacemos nosotros
- En nuestra plataforma, EUDIPLO cubre roles de **issuer (PID/attestation provider)** y **verifier (Relying Party)**; conviene mapear explícitamente qué rol ARF juega cada componente y qué certificados (access/registration) necesita cada uno.
- La figura **Intermediary** es relevante si en algún flujo nuestro una RP se conecta a través de otra; el campo `usesIntermediary` del registration cert cambia cómo la Wallet Unit valida identificadores (ver [[arf-modelo-confianza]]).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Una entidad puede acumular roles: p.ej. un Authentic Source puede actuar también como PuB-EAA Provider.
- El **registro no implica autorización** para emitir/recibir un tipo de atestación, ni reconocimiento transfronterizo; esa autorización es externa al ecosistema.
- Distinguir bien **Relying Party** (la entidad) / **Relying Party Service** (servicio con id propio) / **Relying Party Instance** (el sistema que de verdad habla con la wallet y firma con el access cert): los tres niveles tienen identificadores distintos.

## Preguntas abiertas / sin confirmar
- Mapa rol-ARF ↔ componente-nuestro (EUDIPLO issuer/verifier, CEBSI, issuer) pendiente de cerrar.
- Qué Registrar y qué Access CA aplican en España / para nuestro piloto (sin confirmar).

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/main/03-roles-within-the-eudi-wallet-ecosystem/
- Material interno relacionado: [[arf-main-document]], [[arf-modelo-confianza]], [[access-certificates-y-registros]], [[etsi-119-475-rp-registration]], [[etsi-119-612-trusted-lists]]
- Personas que saben de esto: "(por asignar)"

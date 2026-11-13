---
tema: ARF v3.0.0 — Modelo de confianza (Sección 6)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Main Document §6 (eudi.dev/3.0.0)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, trust, pki, trusted-lists, lotes, access-certificate, registration-certificate, wia, ka, revocacion]
capa: curado             # interno | curado
id: arf-modelo-confianza
node_type: Concepto
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-roles-ecosistema }
  - { tipo: referencia, destino: arf-flujos-emision-presentacion }
  - { tipo: referencia, destino: arf-main-document }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: token-status-list }
---

# ARF v3.0.0 — Modelo de confianza (Sección 6)

## En una frase
La Sección 6 describe cómo se establece, mantiene, valida y gestiona la confianza en todo el ecosistema EUDI Wallet, organizada por el **ciclo de vida** de cada entidad (Wallet Provider, PID/Attestation Provider, Relying Party, Wallet Unit) y de las propias PID/atestaciones, apoyándose en PKI X.509, Trusted Lists/LoTEs y un conjunto de certificados y atestaciones.

## Contexto / dónde encaja
- Es el corazón "de confianza" del ARF; usa los roles de [[arf-roles-ecosistema]] y sustenta los flujos de [[arf-flujos-emision-presentacion]]. Resumen en [[arf-main-document]].
- Comparte terreno con la ficha de estándares [[modelo-confianza-eudi]] (esta ficha es la lectura literal de §6 del Main Document v3.0.0). Base PKI en [[perfiles-certificado-etsi]], [[access-certificates-y-registros]], [[etsi-119-612-trusted-lists]] y [[etsi-119-475-rp-registration]].

## Cómo funciona (lo real, no la teoría)

### Estructura de la sección (§6)
- **6.1 Scope** — entidades y relaciones principales.
- **6.2 Wallet Provider lifecycle** — 6.2.1 ciclo de vida; 6.2.2 notificación; 6.2.3 invalidación.
- **6.3 PID Provider / Attestation Provider lifecycle** — registro y notificación (registry data, certificates, trust anchors en Trusted Lists o LoTEs); suspensión/cancelación.
- **6.4 Relying Party lifecycle** — registro; suspensión/cancelación.
- **6.5 Wallet Unit lifecycle** — instalación, activación, gestión (incl. revocación y migración), desinstalación.
- **6.6 PID / attestation lifecycle** — emisión, presentación a RP, presentación a otra Wallet Unit, presentación a intermediary, gestión, borrado.

### Base de confianza
- Interoperabilidad para **PID, QEAA y PuB-EAA** se apoya en **PKI X.509** (RFC 5280 y RFC 3647). Las **EAA no cualificadas** pueden usar otros mecanismos de confianza/verificación.
- La confianza en CABs y trusted list providers descansa sobre todo en autoridad y procedimiento (supervisión, auditorías, políticas publicadas), apoyada en comprobaciones técnicas estándar.
- Los Estados Miembros pueden implementar el modelo con variaciones.

### Trust anchors: Trusted Lists vs LoTEs
- **Wallet Provider:** sus trust anchors los notifica un Estado Miembro tras certificación y registro; la **Comisión** los incluye en el **Wallet Provider LoTE**. PID/attestation providers los usan para verificar WIA, KA y las status lists de revocación.
- **PID Provider y PuB-EAA Provider:** trust anchors incluidos condicionalmente en un **LoTE** por la Comisión tras notificación.
- **QEAA Provider:** trust anchors en una **Trusted List** una vez concedido el estatus cualificado.
- **EAA no cualificada:** ni notificada ni listada por la Comisión; el Rulebook aplicable debe indicar cómo obtiene la RP el trust anchor (puede ser un LoTE).

### Certificados de la Relying Party
El registro de la RP ante un Registrar produce:
- **Access certificates** (emitidos por una **Access CA** a cada Relying Party Instance): la Wallet Unit los usa para autenticar la instancia antes de atender una petición. Obligatorio para RPs registradas.
- **Registration certificates** (emitidos por un *provider of registration certificates*): declaran los atributos que la RP registró para cada uso previsto. La Wallet Unit los usa para comprobar que una petición no excede lo registrado.
- El registro **no autoriza** los atributos pedidos; la autorización ocurre fuera del ecosistema. Ambos certificados comparten identificadores de provider/servicio para poder cruzarlos.

### WIA y KA (atestaciones de la Wallet Unit)
- **Key Attestation (KA):** describe la certificación y propiedades del WSCA/WSCD o keystore y contiene las claves públicas que el Wallet Provider atesta como alojadas en ese dispositivo. Emitida en la activación y renovada según necesidad. La Wallet Unit presenta cada KA **una sola vez**.
- **Wallet Instance Attestation (WIA):** describe la Wallet Instance y su Wallet Solution, incluida su certificación. Validez técnica **corta (<24 h)** con periodo de mantenimiento de revocación más largo.
- KA y WIA se presentan **solo a PID/attestation providers**, nunca a Relying Parties.

### Verificación mutua (resumen; detalle de flujos en [[arf-flujos-emision-presentacion]])
- **Wallet Unit → provider (antes de emitir):** autentica el access cert del provider, verifica el registration cert (presente, firmado por trust anchor del LoTE de registration-cert-providers, no caducado/revocado, identificadores y tipo de atestación coincidentes) y comprueba trust anchors y estado.
- **Provider → Wallet Unit:** verifica firmas de WIA/KA contra el trust anchor del Wallet Provider en la Trusted List, opcionalmente valida propiedades del WSCA/WSCD, confirma el binding de clave (nonce) y comprueba revocación en WIA/KA.
- **Wallet Unit → Relying Party (en presentación):** verifica la cadena del access cert hasta un trust anchor del **Access CA LoTE** + revocación (CRL/OCSP), comprueba el registration cert y el alcance de atributos, y exige aprobación explícita del usuario.
- **Relying Party → atestación:** verifica la firma del emisor contra el trust anchor del LoTE/Trusted List, revocación (recomendado, no obligatorio para no-PID), y **device binding** (ver más abajo).

### Revocación y postura de seguridad
- El Wallet Provider revoca Wallet Units fijando índices en las status lists de las WIA; revoca WSCDs/keystores vía status lists de las KA.
- Disparadores: petición del usuario, petición del PID Provider (p.ej. fallecimiento), brecha de seguridad, retirada/suspensión de la Wallet Solution, invalidación del Wallet Provider.
- Marco de **postura de seguridad en 4 niveles** (Nivel 1 Riesgo Bajo → Nivel 4 Crítico) que mapea indicadores de riesgo a respuestas, desde funcionalidad plena hasta revocación y reinstalación.
- Suspensión/cancelación de un provider o RP revoca sus access certs y (cuando aplica) registration certs; los PID/attestation providers deben revocar las credenciales emitidas.

### Papel de la Comisión
Publica el **Wallet Provider LoTE**, incluye PID/PuB-EAA providers notificados en el LoTE correspondiente y gestiona el contenido dinámico del **Trust Mark** (lista de Wallet Solutions certificadas e información de certificación).

## Qué dice la norma vs qué hacemos nosotros
- La verificación del **registration certificate** por la Wallet Unit solo es exigible **24 meses después** de la entrada en vigor del CIR 2024/2982 modificado (§6.6.2). Implementaciones actuales no deberían bloquear por su ausencia.
- Device binding: **obligatorio** para PID y para atestaciones ISO/IEC 18013-5; **recomendado** para SD-JWT VC (ver [[arf-flujos-emision-presentacion]]).
- La revocación por parte de la RP es **recomendada, no obligatoria** para atestaciones no-PID; la RP debe comprobar si el Attestation Provider ofrece re-chequeo de revocación de la Wallet Unit, porque el CIR no lo exige fuera del PID.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- **WIA/KA** es la nomenclatura v3.0.0 de lo que antes era "Wallet Trust Evidence (WTE)".
- KA se presenta **una vez**; no reutilizar la misma KA en varias emisiones.
- Solo QEAA va en **Trusted List**; todo lo demás (incluido PID Provider) va en **LoTE**. Confundirlo rompe la verificación de trust anchors.
- Las Relying Parties **no están en ninguna lista**: la confianza en ellas es puramente por access certificate validado contra el Access CA LoTE.
- Wallet-to-wallet es **solo proximidad**; la Wallet verificadora está rate-limited y no puede pedir más atributos de los que el Holder ofreció.

## Preguntas abiertas / sin confirmar
- Detalle completo de §6.6.5 (presentación a intermediary) y §6.6.6/6.6.7 (gestión y borrado): el texto es muy largo (233 KB) y no se extrajo íntegro; verificar si hay matices relevantes para nuestros flujos.
- Qué LoTEs/Trusted Lists concretas consumirán nuestros verifiers e issuers (endpoints reales) — pendiente.
- Cómo encaja nuestra gestión actual de revocación (status lists / [[token-status-list]]) con el marco de 4 niveles de postura de seguridad.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/main/06-trust-model/
- Material interno relacionado: [[arf-main-document]], [[arf-roles-ecosistema]], [[arf-flujos-emision-presentacion]], [[modelo-confianza-eudi]], [[access-certificates-y-registros]], [[etsi-119-612-trusted-lists]], [[etsi-119-475-rp-registration]], [[token-status-list]]
- Personas que saben de esto: "(por asignar)"

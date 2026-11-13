---
tema: ETSI TS 119 461 — Identity proofing de sujetos de servicios de confianza
estado: revisado
fuente: norma
version_norma: ETSI TS 119 461 V2.1.1 (2025-02)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [identity-proofing, loip, eidas2, pid, qeaa, onboarding, trust-services, etsi, eudi]
capa: curado
id: etsi-119-461-identity-proofing
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 461 V2.1.1 (2025-02)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-411-1 }
  - { tipo: referencia, destino: etsi-319-411-2 }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-119-412-6-perfil-cert-eudi }
---

# ETSI TS 119 461 V2.1.1 — Identity proofing / componente de confianza

## En una frase
Define los **requisitos de política y seguridad** para el componente que **prueba la identidad**
de un solicitante (natural, jurídico o natural que representa a jurídico) antes de emitir un
servicio de confianza: es el **onboarding/verificación de identidad** detrás de la emisión de
un certificado cualificado, una QEAA o un PID.

## Contexto / dónde encaja
El identity proofing **no es un servicio de confianza propio** sino un *componente*: lo presta
el propio TSP o un **IPSP** (Identity Proofing Service Provider) subcontratado bajo
responsabilidad del TSP. Verbatim (cláusula 1 Scope): *"identity proofing is not considered as
a trust service on its own but as a component of the trust service for which the identity
proofing is done."* Da soporte a [[etsi-319-411-1]] / [[etsi-319-411-2]] y, en EUDI, es la pieza
de verificación de identidad que precede a la emisión de PID y (Q)EAA. Está pensada para ser
**referenciada desde un acto de ejecución** según el **Art. 24.1c** del eIDAS2
([[reglamento-eidas2]]). Encaja con el modelo de confianza ([[modelo-confianza-eudi]]).

## Qué define (alcance, niveles y proceso)
- **Dos niveles de identity proofing (LoIP)**: **Baseline** y **Extended** (cláusula 1). Baseline
  da soporte a certificados cualificados del Art. 24.1 del eIDAS original; Extended a los
  Art. 24.1, 24.1a y 24.1b del eIDAS2 (certificados y atestaciones cualificadas de atributos).
- **Realce de nivel**: permite **elevar de Baseline a Extended** cuando el Baseline se alcanzó
  con un **eID notificado a LoA 'substantial'** (cláusula 9.5).
- **Actores (4.1)**: TSP (solicita y recibe el resultado), IPSP (presta el servicio
  subcontratado), *applicant* (identidad a probar) y *registration officer* (si hay operación
  manual).
- **Proceso en 5 tareas (4.2)**: 1) Initiation; 2) Attribute and evidence collection;
  3) Attribute and evidence validation; 4) Binding to applicant; 5) Issuing of proof.
  Puede ser **síncrono o asíncrono**, presencial o remoto (atendido/no atendido), manual,
  automatizado o híbrido.
- **Requisitos por bloques (cláusula 8)**: 8.1 Initiation, 8.2 colección de atributos/evidencia,
  8.3 validación, 8.4 binding al solicitante, 8.5 emisión del resultado. La cláusula 9 combina
  los bloques en **casos de uso** concretos considerados conformes para cada LoIP.
- **Mapeo regulatorio (Anexo C)**: C.2 eIDAS original, C.3 eIDAS2, C.4 servicios cualificados de
  entrega electrónica certificada (Art. 44).

## Requisitos clave (cita verbatim corta)
- Proceso de 5 tareas — 4.2: *"The identity proofing process is commonly broken down into five
  tasks: 1) Initiation. 2) Attribute and evidence collection. 3) Attribute and evidence
  validation. 4) Binding to applicant. 5) Issuing of identity proofing result."*
- Unicidad de identificación — COL-8.2.1-02: *"The identity attributes collected shall provide
  unique identification of the applicant for the identity proofing context."*
- Evidencia emisora de confianza — COL-8.2.1-05: *"The evidence shall be issued by entities
  trusted in the identity proofing context."*
- Validación contra evidencia autoritativa — COL-8.2.1-03X: *"The identity attributes collected
  shall be validated by use of one or more authoritative evidence..."*
- Binding por biometría facial (natural) — 4.2 (building blocks): el binding *"can be done
  manually by a registration officer, or automated, notably by face biometrics for natural
  persons..."* (otras modalidades biométricas fuera de alcance).

## Qué dice la norma vs qué hacemos nosotros
- EUDI usará esta norma como **base del proofing** para emisión de PID/QEAA. El **acto de
  ejecución del Art. 24.1c** fijará las especificaciones mínimas; esta TS es la candidata a ser
  referenciada. (Verificar el acto concreto cuando se publique.)
- En nuestro stack el proofing lo realizan los emisores (CORPME y otros autoridades/fuentes
  autoritativas). Pendiente mapear qué caso de uso de la cláusula 9 aplica a cada emisor.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- Baseline **sí** admite operación *manual* en remoto no atendido con validación/binding
  diferidos; varios sub-casos *manual only* están **limitados a Baseline** (no valen para
  Extended).
- El realce Baseline→Extended **exige eID a LoA 'substantial'** como punto de partida; un eID de
  menor LoA no sirve de atajo.
- Es una norma de **auditoría/CAB** (base para conformity assessment), no un protocolo técnico:
  no esperes endpoints ni formatos, sino requisitos de política.

## Preguntas abiertas / sin confirmar
- ¿Qué caso de uso de la cláusula 9 declara cada emisor del proyecto (CORPME) en su practice
  statement?
- ¿El acto de ejecución Art. 24.1c referencia exactamente V2.1.1 o una versión posterior?

## Referencias
- Fuente oficial: ETSI TS 119 461 V2.1.1 (2025-02) — *Policy and security requirements for trust
  service components providing identity proofing of trust service subjects*.
- Normas relacionadas: [[etsi-319-411-1]], [[etsi-319-411-2]], [[modelo-confianza-eudi]],
  [[etsi-119-412-6-perfil-cert-eudi]].
- Personas que saben de esto: (por asignar)

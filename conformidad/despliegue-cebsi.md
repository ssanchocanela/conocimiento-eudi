---
tema: Despliegue CEBSI/FNMT — estado de conformidad (ejemplo, capa interna)
estado: borrador
fuente: proyecto
actualizado: 2026-11-15
responsable: (tú)
tags: [conformidad, despliegue, cebsi, fnmt, ejemplo, interno]
capa: interno
id: despliegue-cebsi
node_type: Despliegue
in_force: true
provenance: { instrumento: "Estado del codigo (contraste de la sesion 1, workspace eudi-workspace)", fecha_consulta: 2026-11-15 }
conformidad:
  - { requisito: etsi-119-472-3-emision__gen-req-4.1-04, estado: incumple, nota: "PID AEAD entra por /authorize-challenge, no por PAR: no usa ninguno de los dos flujos OID4VCI que exige la norma" }
  - { requisito: ts-03-wallet-unit-attestation__tr-ka-4, estado: incumple, nota: "la Key Attestation solo admite proof jwt, no attestation" }
  - { requisito: jose-jws-rfc7515__rfc7515-x5c-orden, estado: incumple, nota: "se acepta la cadena x5c desordenada" }
---

# Despliegue CEBSI/FNMT — estado de conformidad (ejemplo)

Nodo `Despliegue` de ejemplo para el **motor de conformidad** (Fase 3, ver
[`../20-decisiones/adr-004-conformidad-shacl.md`](../20-decisiones/adr-004-conformidad-shacl.md)).
Representa, como aristas `incumple`→`Requisito`, los **gaps ya documentados** en el contraste de la
[sesión 1](../00-extraccion-companero/sesion-01-modelo-confianza.md) contra el código real. Es **capa
interna** y **ejemplo**: no es normativa, y el estado real vive en el workspace de código
(`eudi-workspace`), no aquí.

El bloque `conformidad:` del front-matter es la fuente; el motor SHACL
(`_tooling/conformance.py`) lo contrasta contra los requisitos en vigor del grafo y reporta los
incumplimientos. Para cubrir más requisitos, añade filas a `conformidad:` apuntando a requisitos
existentes (o crea el requisito-nodo en su ficha de norma).

> Nota: el PID de **FNMT** por `pre-authorized_code` **sí es conforme** (GEN-REQ-4.1-04); el gap de
> `gen-req-4.1-04` de arriba es del flujo de **AEAD** vía `/authorize-challenge`. Son despliegues
> distintos del mismo requisito; aquí se modela el incumplimiento de AEAD.

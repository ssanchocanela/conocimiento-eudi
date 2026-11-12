---
tema: Temario prioritario de extracción al compañero
estado: borrador
actualizado: 2026-11-12
responsable: (tú)
tags: [extraccion, onboarding, offboarding, prioridad]
---

# Temario prioritario — qué sacarle al compañero antes de que se vaya

Ordenado por **riesgo de pérdida**: arriba lo que *solo* está en su cabeza y nos bloquearía
si desaparece. Marca cada punto conforme lo cubras: `[ ]` pendiente · `[~]` en curso · `[x]` capturado.

> Regla: en cada tema, lo valioso NO es la norma (esa la podemos leer), sino **"por qué lo
> hicimos así", "qué nos costó sangre", "dónde está el cadáver"** (los gotchas no escritos).

## Bloque A — Confianza / Trust (máximo riesgo)

- [ ] **Modelo de confianza end-to-end**: cómo encaja todo — trusted lists (LOTL/LoTL),
      trust anchors, cadenas de certificados, quién confía en quién y por qué. Diagrama mental completo.
- [ ] **Trusted Lists / registros**: qué listas usamos (CE, nacionales), formato, cómo se
      consultan/cachean, caducidades, qué pasa cuando una lista cambia de shape. (ligado a
      `trust_lists shape` roto en verifier-mdoc — ver memoria del proyecto)
- [ ] **PKI y emisión de certificados**: qué CAs, cómo se generan los certs de issuer/verifier/
      wallet provider, aliases en el keystore, `x5c`/`x5chain`, firma **por credencial** (cada
      credencial firma con el cert de su `automatic_issuance_key`).
- [ ] **Status lists** (revocación): token status list, dónde se publican, TLS/CT que las
      bloquea, planes B. (ligado a varios HANDOFF de statuslist)
- [ ] **Registros RP / RPAC / RPRC**: alta de relying parties, access certificates, qué valida
      el wallet contra ellos.

## Bloque B — Formatos de credencial y protocolos

- [ ] **ISO 18013-5 / -7 (mdoc/mDL)**: namespaces, device/issuer signed, device binding,
      cómo generamos el contenido (los `cebsi-MDOC_*-content.json`), firma mdoc.
- [ ] **SD-JWT VC**: disclosures, cómo se construyen, diferencias de uso frente a mdoc.
- [ ] **OpenID4VCI (emisión)**: credential offer, pre-authorized vs authorization code,
      el 401 de credential-offer, PAR, resource, los errores que nos han dado guerra.
- [ ] **OpenID4VP (presentación)**: DCQL/presentation definition, transacción, el
      **AS de presentación** (que se despliega ~2026-10, ver memoria PDI/POR).
- [ ] **PID / POR / mDL — contenido real**: qué atributos, de dónde salen los datos (CORPME,
      FNMT), claims, mapeos.

## Bloque C — Marco legal e interoperabilidad

- [ ] **eIDAS 2 + implementing acts / RTS**: cuáles aplican a qué (emisión, presentación,
      wallet, trust), fechas clave, qué es obligatorio vs recomendado.
- [ ] **ARF (Architecture Reference Framework)**: versión que seguimos, qué partes nos atan.
- [ ] **Eventos de interoperabilidad / conformance**: a qué nos presentamos, qué test suites,
      qué implementaciones de referencia usamos (EUDI RI, EUDIPLO, CEBSI), contactos/foros.
- [ ] **Large Scale Pilots** (si aplica): en cuáles estamos, qué se espera.

## Bloque D — Operación y "mapa del tesoro"

- [ ] **EUDIPLO engine (v7.x)**: gotchas (prefijo `/api`, cliente root sin `tenant_id`,
      esquema por `synchronize` de TypeORM y no migraciones, drift de esquema por bump de versión).
- [ ] **CEBSI**: qué es, cómo se despliega, qué rompe un redeploy, mocks de trust-chain.
- [ ] **Entornos**: dev/staging/prod, dónde está cada cosa, credenciales (dónde, no cuáles),
      despliegues (Jenkins, Docker, DOCKER_CONFIG/DOCKER_HOST workaround).
- [ ] **Contactos clave**: personas de CE, FNMT, CORPME, otros equipos; listas de correo,
      grupos de trabajo, Slack/Teams, quién sabe de qué.
- [ ] **Roadmap y pendientes**: qué está a medias, qué viene (PDI POR → CORPME, AS de
      presentación), riesgos conocidos.
- [ ] **Dónde está la documentación real**: repos, wikis, Confluence, drives, carpetas.

## Preguntas transversales para cerrar cada bloque

1. ¿Qué es lo que *nadie más* sabe de esto?
2. ¿Qué te preguntarías a ti mismo dentro de 6 meses y no sabrías responder sin mirar?
3. ¿Qué parte está "bien" solo porque tú la vigilas? ¿Qué se rompe si nadie la toca?
4. ¿A quién llamarías si esto fallara un viernes a las 18:00?

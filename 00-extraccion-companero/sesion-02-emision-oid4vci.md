---
tema: Sesión 2 de extracción — Emisión OID4VCI, contenido de credenciales y EUDIPLO/FNMT
estado: borrador
fuente: proyecto
actualizado: 2026-11-12
responsable: (tú)
tags: [extraccion, sesion, openid4vci, emision, pid, eudiplo, fnmt, credential-content]
capa: interno
---

# Sesión 2 — Emisión OID4VCI, contenido de credenciales y motor (≈60 min)

Segunda sesión. **Bloque B** del [temario](temario-prioritario.md). Requisito previo: haber hecho la
[sesión 1](sesion-01-modelo-confianza.md) (confianza/firma), porque la emisión se apoya en ella.
Método: él enseña en pantalla el flujo real de emisión, tú grabas y capturas.

> Objetivo: dejar documentado **cómo se emite de verdad una credencial** end-to-end (flujo, grants,
> datos de FNMT/CORPME, contenido mdoc, motor EUDIPLO) y cerrar los huecos de la ingesta. Trae
> abierto un caso concreto: la emisión de un `MDOC_PID` real, de principio a fin.

## Antes de la sesión (tú, 10 min)
- Ten a mano por si los enseña: `HANDOFF-fnmt-credential-offer-401.md`, `preauth-401-registro-cambios.md`,
  `HANDOFF-getByPersonNif-fnmt.md`, `cebsi-MDOC_PID-content.json`, `update-por-content.sql`,
  `seed-*.sql`, `HANDOFF-issuer-kid-extract-y-errordesc.md`.
- Fichas destino para volcar: `30-interno/emision-openid4vci-fnmt.md`,
  `cebsi-despliegue-contenido-mdoc.md`; y de normas `04-protocolos/openid4vci.md`, `haip.md`,
  `etsi-119-472-3-emision.md`.

## Bloque 1 (10 min) — El flujo de emisión, de principio a fin
Que lo recorra en pantalla con un caso real de `MDOC_PID`.
- "Enséñame una emisión completa: credential offer → token → credential endpoint. ¿Qué grant usa y
  por qué? (hoy el PID va por `pre-authorized_code`)."
- "¿De dónde salen los datos del PID? NIF del claim (JSONPath), representante vía CORPME
  (`getByPersonNif`), catálogos en Oracle… Dibuja el recorrido del dato."

## Bloque 2 (20 min) — La saga de los 401 y los cadáveres de integración
Aquí vivió lo más difícil. Que explique causa raíz, no solo el síntoma.
- "El `/credential-offer` daba **401 con cuerpo vacío** disfrazado de error de parseo: era el gateway
  protegiendo un endpoint que debía ser público. ¿Cómo lo descubriste y dónde está el `permitAll`?"
- "El `invalid_client`: el pre-auth code se ligaba a `WALLET_PUBLIC_CLIENT_ID` ignorando el `client_id`
  del cuerpo → alta de `eudiw-abca` en Oracle. ¿Qué cliente OAuth necesita existir y con qué config?
  ¿Dónde están los seeds?"
- "El token endpoint se **colgaba** por un fetch bloqueante del verifier a `int-list-cd.redsara.es`.
  ¿Se resolvió o sigue latente? ¿Qué lo dispara?"
- "`getByPersonNif` con varios NIF: ¿qué semántica tiene que tener y está implementado/desplegado?"
- "El bug del `}` en el JSONPath del NIF: ¿dónde se extrae el NIF del PID y qué más es frágil ahí?"

## Bloque 3 (10 min) — Contenido de credenciales y motor EUDIPLO
- "El contenido de cada credencial (PID/POR/mDL) vive como CLOB en `APPUSER.CREDENTIAL_CONFIGURATION`
  y se actualiza con los SQL que trocean el CLOB. Enséñame el de uno: namespaces, claims, `key_reference`.
  ¿Hay seed versionado o es todo manual tras cada redeploy?"
- "Los JSON committeados (`cebsi-MDOC_*-content.json`) sin `.NEW`: ¿están desactualizados? Parece que
  tienen `pid-provider-chained` para las tres credenciales en vez de la firma por credencial correcta."
- "Gotchas de EUDIPLO que hay que saber sí o sí: el prefijo `/api`, el cliente root sin `tenant_id`, el
  esquema por `synchronize` de TypeORM (no migraciones), y el **drift de esquema (`ddl-validate`)** que
  rompe el arranque al subir versión. ¿Cuál te ha mordido más y cómo se evita?"
- "Wallet Attestation (Appendix E) y Key Attestation (Appendix D): ¿cómo las genera/valida nuestro
  issuer? ¿`x5c`, nonce_endpoint, proof types?"

## Bloque 4 (10 min) — Conformidad y pendientes
- "Dato de la ingesta: la norma (TS 119 472-3) permite al PID provider **un solo grant**, así que
  pre-auth-only **es conforme**. Pero, ¿emitimos el PID de forma remota/online? Si sí, ¿cómo encaja con
  el nivel de garantía alto? (confírmame que no hay un problema de LoA)."
- "`issuerRegistration=null` (RPRC ausente): ¿qué falta para que el issuer esté registrado?"
- "Higiene: ¿qué caduca pronto (certs de proxy, passwords Oracle) y hay que rotar?"
- "¿Qué está **a medias** en emisión ahora mismo (PDI/POR, AS de presentación) y cuál es el siguiente paso?"
- Las 4 transversales de los cadáveres (ver [sesión 1](sesion-01-modelo-confianza.md), Bloque 3).

## Después (tú, 15 min)
- Vuelca a `30-interno/sesion-20261113-emision.md`.
- Lleva respuestas a: `emision-openid4vci-fnmt.md`, `cebsi-despliegue-contenido-mdoc.md`, y a las normas
  `04-protocolos/openid4vci.md` / `haip.md` / `etsi-119-472-3-emision.md` (sección "Qué hacemos nosotros").
- Marca el Bloque B del temario y apunta preguntas para la **sesión 3** (interop/conformance, legal, roadmap).
- Commit + push.

## Checklist de cierre
- [ ] Flujo de emisión del PID documentado end-to-end (grant, endpoints, origen de datos).
- [ ] Causa raíz de los 401 (gateway permitAll + cliente `eudiw-abca`) y estado del cuelgue del token endpoint.
- [ ] Cómo se gestiona el contenido mdoc (CLOB/SQL) y si hay seed versionado tras redeploy.
- [ ] Gotchas de EUDIPLO claros (/api, tenant_id, synchronize, ddl-validate).
- [ ] Confirmado: pre-auth-only del PID vs nivel de garantía alto; estado de `issuerRegistration`.

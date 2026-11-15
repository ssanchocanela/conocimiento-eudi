---
tema: ADR-004 Motor de conformidad con SHACL (Fase 3)
estado: aceptada
actualizado: 2026-11-15
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, shacl, conformidad, validacion, despliegue]
capa: interno
---

# ADR-004 — Motor de conformidad con SHACL (Fase 3)

## Estado
aceptada

## Contexto
Objetivo del "public brain": que *"¿mi implementación cumple la norma?"* sea una consulta
**automática** contra el grafo, no una lectura manual. Las fases previas dejaron el grafo tipado
([F0](adr-001-ontologia-grafo-conocimiento.md)), emitido a RDF ([F1](adr-002-emision-grafo-rdf.md)) y
consultable por el agente ([F2](adr-003-graphrag.md)). Faltaba el motor de **conformidad**.

## Decisión
1. **Modelar el despliegue como nodos `Despliegue`** con aristas de conformidad a requisitos:
   `o:implementa` (cumple) y `o:incumple` (viola), Despliegue → Requisito. La fuente es un bloque
   `conformidad:` en el front-matter de una ficha de capa **interna** (`conformidad/`), que recoge los
   **gaps ya documentados** (contraste de la sesión 1 contra el código). El estado real vive en el
   repo de código; aquí es un **espejo/ejemplo**.
2. **Requisitos como nodos con validez**: cada gap apunta a un `Requisito` (`<ficha>__<clausula>`) con
   `o:enVigor`. Si un requisito no existía como nodo, se añade a su ficha de norma (p.ej. `TR_KA-4` en
   `ts-03`, el orden de `x5c` en `jose-jws-rfc7515`).
3. **SHACL** (`graph/shapes.ttl`, escrita a mano, versionada) con dos familias de shapes:
   - **Integridad del grafo**: todo `Requisito` tiene `o:enVigor` booleano; `o:anulado-por` apunta a
     un `InstrumentoLegal`; estándares/perfiles con procedencia e instrumentos con ELI (avisos).
   - **Conformidad** (SPARQL constraint): un `Requisito` **EN VIGOR** que es objeto de `o:incumple`
     desde un `Despliegue` → **violación**. Los requisitos **anulados** no se chequean (la shape
     filtra por `o:enVigor true`), así no se reporta deuda contra norma caduca.
4. **Runner** `_tooling/conformance.py` con **pyshacl** (sin servidor), que valida
   `graph/eudi-kg.ttl` contra `graph/shapes.ttl` y lista violaciones (conformidad) y avisos (higiene).

## Alternativas consideradas (y por qué se descartaron)
- **Reglas ad-hoc en Python**: descartada — SHACL es declarativo, estándar W3C e interoperable; las
  reglas viven en datos (`shapes.ttl`), no en código, y se razonan sobre el mismo grafo.
- **Meter el estado del código real en el grafo**: aplazado — la fuente autoritativa del despliegue es
  `eudi-workspace`; aquí se mantiene un espejo manual de los gaps conocidos. Un volcado automático
  código→grafo es trabajo futuro (y otra decisión).
- **Validación OWL/razonador**: descartada para esto — SHACL encaja mejor con "restricciones y
  conformidad" que la inferencia OWL.

## Consecuencias
- **Positivas**: el "¿cumple?" es ya una ejecución reproducible; los 3 gaps conocidos (AEAD/PAR,
  proof `attestation`, orden `x5c`) salen como violaciones con su requisito y despliegue; la higiene
  del grafo (ELI/procedencia) sale como avisos. Base para un **informe de conformidad** periódico.
- **Negativas / deuda**: la cobertura depende de cuántos `Requisito`-nodo y filas `conformidad:`
  tengamos (hoy pocas, se amplía incrementalmente); el espejo del despliegue se mantiene a mano
  (riesgo de desfase con el código); el mensaje SHACL muestra el IRI completo del despliegue (cosmético).
- **Revisar si**: se automatiza el volcado código→grafo, o se amplían requisitos/gaps (añadir filas a
  `conformidad/` y requisitos-nodo a las fichas de norma).

## Referencias
- Depende de: [[adr-001-ontologia-grafo-conocimiento]], [[adr-002-emision-grafo-rdf]], [[adr-003-graphrag]].
- Tooling: `_tooling/conformance.py` (pyshacl), `graph/shapes.ttl` (shapes), `_tooling/emit_graph.py`
  (emite las aristas de conformidad), `_tooling/validate_graph.py` (chequea refs de conformidad).
- Datos: `conformidad/despliegue-cebsi.md` (ejemplo), `graph/conformidad.tsv` (índice).

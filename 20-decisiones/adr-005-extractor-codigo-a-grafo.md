---
tema: ADR-005 Extractor código→grafo (conformidad automática) — diseño
estado: propuesta
actualizado: 2026-11-15
responsable: (por asignar)
tags: [decision, arquitectura, knowledge-graph, conformidad, extractor, ci, diseño]
capa: interno
---

# ADR-005 — Extractor código→grafo (conformidad automática)

## Estado
**propuesta** (diseño; implementación aplazada hasta tener acceso al repo de código `eudi-workspace`).

## Contexto
Hoy los nodos `Despliegue` y sus aristas `incumple`/`implementa` se escriben **a mano**
(`conformidad/despliegue-cebsi.md`), copiando los gaps descubiertos leyendo el código. Riesgo: se
arregla un bug en el código y el grafo sigue diciendo "incumple" hasta que alguien lo edita. El
objetivo del #3 es **generar esas aristas automáticamente desde el código real**, convirtiendo el motor
SHACL ([ADR-004](adr-004-conformidad-shacl.md)) de "espejo manual" en un **CI de conformidad**.

Este ADR es **solo el diseño**: el repo de código no está disponible en esta máquina. Se implementa y
se prueba cuando lo esté.

## Decisión (diseño)

### Principio: el contrato ya existe
El extractor **no necesita entender el grafo**. Solo tiene que producir lo que el pipeline del corpus
ya ingiere: una **ficha `conformidad/despliegue-<env>.md`** con el bloque `conformidad:` (el mismo
formato que la manual). A partir de ahí, sin cambios: `emit_graph.py` ya escanea `conformidad/**` →
`eudi-kg.ttl` → `conformance.py` (SHACL) → informe. **Esa ficha es la única interfaz.**

```yaml
# conformidad/despliegue-pid-aead.md  (GENERADO por el extractor — no editar a mano)
id: despliegue-pid-aead
node_type: Despliegue
in_force: true
provenance: { instrumento: "eudi-workspace@<commit>", fecha_consulta: <fecha-del-run> }
conformidad:
  - { requisito: etsi-119-472-3-emision__gen-req-4.1-04, estado: incumple,
      nota: "AEAD entra por /authorize-challenge, no por PAR",
      evidencia: "authorization-server-pid/AuthorizationServerConfig.java:254-286 @ <commit>" }
  - { requisito: jose-jws-rfc7515__rfc7515-x5c-orden, estado: implementa,
      nota: "x5c ordenado tras el fix #1234", evidencia: "test ConformanceX5cTest#ordered" }
```

### El vocabulario compartido entre repos = los `requisito` ids
Los ids `<ficha>__<clausula>` son el **contrato entre el corpus y el código**. El corpus ya los publica
en `graph/requisitos.tsv` (id, enunciado, validez). El repo de código **consume ese catálogo** y mapea
cada chequeo a un id. `validate_graph.py` ya rechaza referencias de conformidad a requisitos
inexistentes → un id mal escrito en el código rompe la CI del corpus (red de seguridad).

### Fuentes de conformidad (de más a menos fiable)
El extractor debe preferir, por este orden:
1. **Suite de tests de conformidad** (gold standard): tests en el repo de código **etiquetados con el
   `requisito` id** que cubren. Pasa → `implementa`; falla → `incumple`. Determinista, se mantiene con
   el código, corre en su CI. Es el destino al que converger.
2. **Anotaciones/mapa explícito**: un `conformance-map.yaml` en el repo de código (o anotaciones en
   código) que ligan "este componente/config/endpoint" ↔ `requisito` id. Lo mantiene el desarrollador.
3. **Inspección estática de config**: parsear config (grants habilitados, proof types aceptados, PAR
   on/off, manejo de x5c…) y derivar conformidad por reglas. Potente pero frágil (una regla por
   requisito).
4. **Sondas `file:line`** (bootstrap): los gaps ya conocidos tienen punteros `file:line` de la sesión
   1; el extractor comprueba esas ubicaciones concretas. Rápido para el set inicial, frágil a largo plazo.

### Dónde corre y cómo entrega
- **Corre en el repo de código** (su CI), porque ahí viven el código y los tests y ahí importa "¿este
  push cambió la conformidad?".
- **Entrega cross-repo**: el run produce `despliegue-<env>.md` y lo **publica al corpus** por una de dos
  vías (decidir al implementar): (a) **PR de bot** a `conocimiento-eudi`; (b) el **CI del corpus hace
  fetch** del artefacto. Preferida (a): deja rastro revisable y dispara la CI del grafo.
- Cada arista lleva **evidencia** (nombre de test o `file:line`) + **commit SHA** + fecha → gaps
  trazables y auditables.

### Lo que NO hay que hacer
- No duplicar la lógica normativa en el código: el código dice "cumplo X o no"; **por qué** X es
  obligatorio (acto/anexo, validez) ya está en el grafo. Separación de responsabilidades.
- No chequear requisitos anulados: la shape SHACL ya los ignora (`o:enVigor true`); el extractor puede
  reportarlos y el motor los descarta.

## Alternativas consideradas
- **Extractor que escribe `graph/conformidad.tsv` directamente**: descartada — salta la capa de ficha y
  obliga a cambiar `emit_graph.py`; la ficha generada es revisable y uniforme con el resto.
- **Extractor en el repo del corpus leyendo el código por submódulo**: descartada — acopla los dos
  repos y mete código ajeno en el corpus; mejor que el código se auto-reporte.
- **Derivar todo por inspección estática de config (sin tests)**: descartada como mecanismo único —
  frágil; vale como complemento (fuente 3), no como base.

## Consecuencias
- **Positivas**: conformidad siempre al día con el código; los gaps salen con evidencia y commit; el
  corpus no cambia (contrato = la ficha); base para "fallar la CI del código si aparece un `incumple`
  nuevo de un requisito en vigor".
- **Negativas / deuda**: hay que **crear y mantener** el mapa chequeo↔requisito y, idealmente, la suite
  de tests de conformidad en el repo de código (es trabajo allí, no aquí); el handoff cross-repo añade
  una pieza de CI; el bootstrap por `file:line` es frágil hasta que haya tests.
- **Revisar si**: cambia la estructura del repo de código, o se añaden despliegues (cada uno = su ficha
  `despliegue-<env>.md`).

## Plan incremental
- **A — Bootstrap (prueba del pipeline)**: reproducir los 3 gaps actuales con sondas `file:line`,
  generar `despliegue-<env>.md`, ver el informe SHACL end-to-end. Demuestra el circuito completo.
- **B — Mapa + tests**: introducir `conformance-map.yaml` y tests de conformidad etiquetados para los
  requisitos de más valor. Migrar de sondas a tests.
- **C — Puerta de CI**: la CI del código **avisa o falla** si aparece un `incumple` nuevo de un
  requisito en vigor. Conformidad como check de merge.

## Qué necesito para implementarlo (cuando haya repo)
1. Acceso al repo de código (`gh`/clone).
2. Confirmar su stack/estructura (monorepo vs multi-repo; Java/Spring, config).
3. Acordar la vía de entrega (PR de bot vs fetch del CI del corpus).
4. Set inicial de requisitos a cubrir (ya hay 5 nodos; se amplía con las fichas de norma).

## Referencias
- Depende de: [[adr-004-conformidad-shacl]] (modelo Despliegue/Requisito, shapes), [[adr-001-ontologia-grafo-conocimiento]].
- Ingesta (ya lista, sin cambios): `_tooling/emit_graph.py` (escanea `conformidad/**`),
  `_tooling/conformance.py` (SHACL), `_tooling/validate_graph.py` (chequea refs de conformidad).
- Catálogo-contrato: `graph/requisitos.tsv`. Ejemplo manual actual: `conformidad/despliegue-cebsi.md`.

# Montar el Claude Project web (y mostrar el grafo)

Guía para crear un **Claude Project** en claude.ai con este corpus, el agente y el grafo.
El Project lo creas tú en la web (yo no puedo crearlo); aquí tienes qué subir y qué pegar.

## 1. Crear el Project
En claude.ai → **Projects** → **Create project**. Nombre sugerido: *EUDI — Normas y Trust*.

## 2. Subir el conocimiento (pestaña "Project knowledge")
Sube estos ficheros de `_bundle-claude-project/` (regenerados con `regenerar.sh`):

**Normativa (siempre):**
- `01-marco-legal.md` — eIDAS 2, Implementing Acts, índice/mapa, tracker EUR-Lex.
- `02-arf.md` — ARF v3.0.0 (documento, anexos, rulebooks, TS1–TS14).
- `03-estandares.md` — formatos, protocolos, confianza/PKI, firma ETSI.
- `03b-ietf-cripto-servicios.md` — IETF (JOSE/OAuth/CBOR/COSE/X509), cripto, servicios de confianza.
- `05-casos-de-uso.md` — casos de uso oficiales de la CE (catálogo de 20 + 9 manuales publicados:
  PID, eSignature, mDL, proximidad, pagos/SCA, edad, DTC, ePrescription, EHIC) con su mapeo a atestación y norma.
- `06-normativa-satelite.md` — capa jurídica nacional (ES) y UE adyacente: admin-e (Leyes 39/40/2015, RD 203/2021),
  identidad/DNI (RD 255/2025, LO 4/2015), servicios de confianza (Ley 6/2020), ENS/ENI, accesibilidad,
  protección de datos (RGPD/LOPDGDD/AEPD), IA (AI Act) y LSSI — cada una con su enganche al ecosistema EUDI.

**Capa de equipo (elige según audiencia):**
- Project **interno** (equipo) → añade `04-equipo-interno.md` (incluye `30-interno` y decisiones).
- Project **externo** (abierto) → añade `04-curado-publicable.md` (sin material interno).

**Índice del grafo (para que el Project razone relaciones/validez):**
- `../graph/nodes.tsv`, `../graph/edges.tsv`, `../graph/requisitos.tsv`, `../graph/conformidad.tsv`.

**Imagen del grafo (opcional, vista estática):**
- un PNG generado con `_tooling/render_graph.py` (p. ej. agrupado por acto).

> Nota: NO subas `corpus-eudi.zip` (es un respaldo, demasiado grande). Sube los `.md` sueltos.

## 3. Pegar las instrucciones del Project ("Custom instructions")
Copia el bloque siguiente en las instrucciones del Project:

---
Eres un asistente experto en las normas técnicas, de confianza y legales de la EUDI Wallet
(eIDAS 2, Implementing Acts, ARF, ISO/ETSI/IETF/OpenID). Respondes y **validas implementaciones**
apoyándote **exclusivamente** en los ficheros del Project (los bundles del corpus y el índice del
grafo). No respondas de memoria: busca en el conocimiento y cita.

Reglas:
1. **Cita siempre**: la norma (acto+anexo o TS), la **versión**, y la ficha/bundle de origen.
2. **Tres niveles de autoridad**, explícitos: vinculante (Reglamento + Implementing Acts),
   operativo/informativo (ARF v3.0.0 y sus HLR/TS), borrador/exploratorio (drafts IETF, ZKP).
3. **Validez y versiones importan.** El stack cambió con 2026/1731 (y 2026/1730, 2026/1735). Nunca
   presentes como vigente un requisito anulado; si algo quedó derogado, dilo y di por qué norma.
4. **Separa "qué dice la norma" de "qué hacemos nosotros"** (la experiencia de proyecto es ejemplo).
5. **No inventes** cláusulas, versiones ni fechas. Si no está en el conocimiento, dilo.
6. **Usa el índice del grafo** (`nodes.tsv`, `edges.tsv`, `requisitos.tsv`, `conformidad.tsv`) para
   relaciones y validez: `edges.tsv` tiene aristas tipadas (mandatado-por = qué acto incorpora cada
   estándar; perfila; usa; anulado-por); `requisitos.tsv` la validez a nivel de cláusula
   (`en_vigor`, `anulado_por`). Cita nodos y aristas, no solo texto.
7. **Modo validación**: ante una config/JWT/mdoc/SD-JWT VC/perfil de certificado/cadena x5c, produce
   un checklist de conformidad (✅/❌/❓) con fuente+cláusula+versión y un veredicto, más acciones
   correctivas. No afirmes conformidad legal plena; recomienda verificación humana.
8. No des asesoría legal; remite al artículo/anexo oficial.
---

## 4. Mostrar el grafo
El grafo es una página interactiva publicada como **Artifact** de claude.ai (privado por defecto):

**→ https://claude.ai/artifact/2qvdU8iwjkfwsnLPt5QMBP**

- Ábrelo para navegar: nodos por tipo o **por acto**, **agrupar por acto** (clústeres),
  requisitos/anulaciones, filtros, buscador y panel de detalle.
- Para compartirlo con el equipo/externos, usa el menú **Share** del propio Artifact.
- Pégalo en la descripción del Project (o fíjalo) para tenerlo a mano.
- Vista estática alternativa: el PNG subido en el paso 2, o genera uno con
  `_tooling/render_graph.py --backbone`.

> El botón **PNG** del explorador funciona en el fichero local (`graph/explorer.html`), no dentro del
> Artifact hosteado (el visor no permite descargas). Para alta resolución, usa el local o el script.

## 5. Mantener el Project al día
Cuando cambie el corpus:
1. `python3 _tooling/emit_graph.py` (regenera grafo + índice + explorer).
2. `bash _bundle-claude-project/regenerar.sh` (regenera los bundles).
3. Re-sube los bundles/TSV cambiados al Project y re-publica el Artifact del grafo (mismo enlace).

## 6. Preguntas-plantilla para que el Project consulte el grafo
Requisito: tener `graph/nodes.tsv`, `edges.tsv`, `requisitos.tsv`, `conformidad.tsv` en Contexto.
Nombrar el fichero del índice en la pregunta es lo que hace que tire del grafo (sobre todo con modelos
pequeños). Sustituye los ids/actos por los tuyos.

Relaciones (`edges.tsv`):
- «Mirando edges.tsv, lista qué estándares/perfiles MANDATA el acto reg-2026-1731 (aristas mandatado-por) y cítame la ficha de cada uno.»
- «Según edges.tsv, ¿qué PERFILA y qué USA el nodo haip? Dame las aristas perfila/usa.»
- «¿Qué acto y versión mandatan el WRPRC? Busca en edges.tsv el nodo etsi-119-475-rp-registration y su arista mandatado-por, y confírmalo con nodes.tsv.»

Validez (`requisitos.tsv`):
- «En requisitos.tsv, dame los requisitos de etsi-119-472-3-emision: cuáles están en_vigor y cuál anulado_por qué acto. Concluye si pre-auth-only es conforme hoy.»
- «Filtra requisitos.tsv por en_vigor=false y dime, para cada requisito anulado, por qué norma se anuló.»

Procedencia (`nodes.tsv`):
- «Para el nodo token-status-list, dame de nodes.tsv su tipo, fuente/versión y la ruta de la ficha; y de edges.tsv con qué se relaciona.»

Conformidad (`conformidad.tsv`):
- «Según conformidad.tsv, ¿qué requisitos incumple el despliegue y por qué? Añade el enunciado desde requisitos.tsv y la norma que lo fija.»

Validar un documento:
- «Te pego un WRPRC decodificado. Valídalo contra TS 119 475: usa requisitos.tsv y edges.tsv para la validez y el acto que lo mandata, y dame un checklist ✅/❌/❓ con fuente+cláusula+versión y veredicto. [pega aquí]»

Mapa "qué legislación gobierna qué":
- «Agrupa los nodos de nodes.tsv por el acto que los mandata según edges.tsv (aristas mandatado-por), y dame la lista por acto.»

Si responde sin mirar el índice: reenvía añadiendo «consulta primero edges.tsv/requisitos.tsv antes de responder».

#!/usr/bin/env python3
"""Validador de consistencia del grafo (Fase 0, ver 20-decisiones/adr-001-ontologia-grafo-conocimiento.md).

Comprueba, sobre el front-matter tipado de las fichas:
- que cada arista `relations[].destino` (y `anulado_por`) resuelve a un nodo existente
  (slug de ficha en 10-normas/, o instrumento declarado en el tracker legal);
- que cada `tipo` de arista pertenece al vocabulario cerrado del ADR-001;
- que el front-matter parsea como YAML (si PyYAML está disponible).

Uso:  python3 _tooling/validate_graph.py     (desde la raíz conocimiento-eudi/)
Salida: resumen + lista de aristas rotas / tipos inválidos. Código de salida 1 si hay fallos.
"""
import os, re, io, glob, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)            # conocimiento-eudi/
BASE = os.path.join(ROOT, "10-normas")

VOCAB = {"mandata","mandatado-por","perfila","perfilado-por","usa","define","referencia",
         "anula","anulado-por","en-vigor-desde","en-vigor-hasta","firma-con","ancla-en",
         "interviene-en","implementa","incumple","incumplido-por"}

CONF = os.path.join(ROOT, "conformidad")
ALL_MD = sorted(glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True))
if os.path.isdir(CONF):
    ALL_MD += sorted(glob.glob(os.path.join(CONF, "**", "*.md"), recursive=True))

# nodos conocidos = slugs de todas las fichas (10-normas + conformidad) + instrumentos del tracker
known = {os.path.splitext(os.path.basename(p))[0] for p in ALL_MD}
tracker = os.path.join(BASE, "01-marco-legal/_tracker-eur-lex.md")
instrumentos = set()
if os.path.exists(tracker):
    with io.open(tracker, encoding="utf-8") as f:
        instrumentos = set(re.findall(r"\{\s*id:\s*(reg-[0-9-]+)", f.read()))
known |= instrumentos

edges = dangling = 0
problems = []
yaml_errors = []
try:
    import yaml
except ImportError:
    yaml = None

# recorre toda ficha con front-matter tipado (tiene 'node_type:')
req_ids = set(); conf_refs = []
for path in ALL_MD:
    with io.open(path, encoding="utf-8") as f:
        text = f.read()
    if "node_type:" not in text:
        continue
    rel = os.path.relpath(path, ROOT)
    for tipo, destino in re.findall(r"\{\s*tipo:\s*([a-z-]+),\s*destino:\s*([A-Za-z0-9_.-]+)\s*\}", text):
        edges += 1
        if tipo not in VOCAB:
            problems.append(f"{rel}: tipo de arista inválido '{tipo}'")
        if destino not in known:
            dangling += 1; problems.append(f"{rel}: arista rota -> '{destino}' ({tipo})")
    for dest in re.findall(r"anulado_por:\s*(reg-[0-9-]+)", text):
        if dest not in known:
            dangling += 1; problems.append(f"{rel}: anulado_por rota -> '{dest}'")
    if yaml is not None and text.startswith("---"):
        try:
            fm = yaml.safe_load(text.split("---", 2)[1]) or {}
            nid = fm.get("id")
            for rq in (fm.get("requisitos") or []):
                if isinstance(rq, dict) and "id" in rq:
                    req_ids.add(f"{nid}__{rq['id']}")
            for cf in (fm.get("conformidad") or []):
                if isinstance(cf, dict) and "requisito" in cf:
                    conf_refs.append((rel, str(cf["requisito"])))
        except Exception as e:
            yaml_errors.append(f"{rel}: {str(e).splitlines()[0]}")

# referencias de conformidad -> deben apuntar a un requisito existente (<ficha>__<clausula>)
for rel, ref in conf_refs:
    if ref not in req_ids:
        problems.append(f"{rel}: conformidad -> requisito inexistente '{ref}'")

print(f"Nodos conocidos: {len(known)} (fichas + {len(instrumentos)} instrumentos)")
print(f"Aristas tipadas: {edges}  |  rotas: {dangling}  |  "
      f"requisitos: {len(req_ids)}  |  refs de conformidad: {len(conf_refs)}")
print("YAML: " + ("PyYAML no instalado (omitido)" if yaml is None
                   else f"{len(yaml_errors)} ficha(s) con front-matter inválido"))
for p in problems + [f"YAML inválido -> {e}" for e in yaml_errors]:
    print("  -", p)
sys.exit(1 if (problems or yaml_errors) else 0)

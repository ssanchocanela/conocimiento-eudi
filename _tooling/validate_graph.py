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
         "interviene-en","implementa","incumplido-por"}

# nodos conocidos = slugs de todas las fichas + instrumentos declarados en el tracker
known = {os.path.splitext(os.path.basename(p))[0]
         for p in glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True)}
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
for path in sorted(glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True)):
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
            yaml.safe_load(text.split("---", 2)[1])
        except Exception as e:
            yaml_errors.append(f"{rel}: {str(e).splitlines()[0]}")

print(f"Nodos conocidos: {len(known)} (fichas + {len(instrumentos)} instrumentos)")
print(f"Aristas tipadas: {edges}  |  rotas: {dangling}")
print("YAML: " + ("PyYAML no instalado (omitido)" if yaml is None
                   else f"{len(yaml_errors)} ficha(s) con front-matter inválido"))
for p in problems + [f"YAML inválido -> {e}" for e in yaml_errors]:
    print("  -", p)
sys.exit(1 if (problems or yaml_errors) else 0)

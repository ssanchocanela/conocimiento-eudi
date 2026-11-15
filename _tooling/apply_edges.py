#!/usr/bin/env python3
"""Aplica aristas tipadas propuestas al front-matter (refinado de aristas, Fase de calidad).

Entrada: un fichero de propuestas, una por línea: `<src> <tipo> <dst>` (texto tras `#` = comentario,
se ignora; líneas vacías o que empiezan por `#` se saltan). Por cada propuesta, en la ficha `src`:
  - si existe `{ tipo: referencia, destino: <dst> }` -> la RETIPA a `<tipo>`;
  - si ya existe una arista a `<dst>` con otro tipo -> la deja (reporta "ya tipada");
  - si no hay arista a `<dst>` -> AÑADE `{ tipo: <tipo>, destino: <dst> }` al bloque relations.
Valida que `tipo` esté en el vocabulario y que `src`/`dst` sean nodos existentes.

Uso:   python3 _tooling/apply_edges.py propuestas.txt            (aplica)
       python3 _tooling/apply_edges.py propuestas.txt --dry-run  (solo informa)
Fuente de verdad = Markdown; luego regenerar con emit_graph.py y validar con validate_graph.py.
"""
import os, re, io, sys, glob, csv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.path.join(ROOT, "10-normas")
VOCAB = {"mandata","mandatado-por","perfila","perfilado-por","usa","define","referencia",
         "anula","anulado-por","firma-con","ancla-en","interviene-en"}

def load_nodes():
    nt = os.path.join(ROOT, "graph", "nodes.tsv")
    if not os.path.exists(nt):
        sys.exit("Falta graph/nodes.tsv. Regenera: python3 _tooling/emit_graph.py")
    rutas, ids = {}, set()
    for r in csv.DictReader(io.open(nt, encoding="utf-8"), delimiter="\t"):
        ids.add(r["id"]); rutas[r["id"]] = r["ruta"]
    return rutas, ids

def apply_one(path, tipo, dst):
    text = io.open(path, encoding="utf-8").read()
    fe = text.find("\n---", 3)
    fm, body = text[:fe], text[fe:]
    # ¿ya hay arista a dst?
    m = re.search(r"(\{\s*tipo:\s*)([a-z-]+)(\s*,\s*destino:\s*" + re.escape(dst) + r"\s*\})", fm)
    if m:
        if m.group(2) == tipo:
            return "sin-cambio"
        if m.group(2) == "referencia":
            fm = fm[:m.start()] + m.group(1) + tipo + m.group(3) + fm[m.end():]
            io.open(path, "w", encoding="utf-8").write(fm + body)
            return "retipada"
        return f"ya-tipada:{m.group(2)}"
    # no existe -> añadir al bloque relations (o crearlo)
    nueva = f"  - {{ tipo: {tipo}, destino: {dst} }}"
    if re.search(r"^relations:\s*$", fm, re.M):
        lines = fm.split("\n"); out = []; inserted = False
        for i, ln in enumerate(lines):
            out.append(ln)
        # insertar tras la última línea del bloque relations
        last = max(i for i, ln in enumerate(lines) if re.match(r"^\s*-\s*\{.*destino:", ln))
        lines.insert(last + 1, nueva)
        fm = "\n".join(lines)
    else:
        fm = fm.rstrip("\n") + "\nrelations:\n" + nueva
    io.open(path, "w", encoding="utf-8").write(fm + body)
    return "añadida"

def main():
    args = [a for a in sys.argv[1:]]
    dry = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    if not args:
        sys.exit("Uso: python3 _tooling/apply_edges.py propuestas.txt [--dry-run]")
    rutas, ids = load_nodes()
    stats = {}
    for raw in io.open(args[0], encoding="utf-8"):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = re.split(r"[\s|]+", line)
        if len(parts) < 3:
            stats.setdefault("mal-formada", []).append(line); continue
        src, tipo, dst = parts[0], parts[1], parts[2]
        if tipo not in VOCAB:
            stats.setdefault("tipo-invalido", []).append(f"{src} {tipo} {dst}"); continue
        if src not in ids or dst not in ids:
            falta = src if src not in ids else dst
            stats.setdefault("id-inexistente", []).append(f"{src} {tipo} {dst} (falta {falta})"); continue
        if dry:
            stats.setdefault("ok-dry", []).append(f"{src} {tipo} {dst}"); continue
        res = apply_one(os.path.join(BASE, rutas[src]) if not rutas[src].startswith("..")
                        else os.path.normpath(os.path.join(BASE, rutas[src])), tipo, dst)
        stats.setdefault(res, []).append(f"{src} -> {dst}")
    for k in sorted(stats):
        print(f"[{k}] {len(stats[k])}")
        for v in stats[k][:40]:
            print("   ", v)

if __name__ == "__main__":
    main()

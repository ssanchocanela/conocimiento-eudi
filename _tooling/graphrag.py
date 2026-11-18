#!/usr/bin/env python3
"""GraphRAG — servicio de recuperación híbrida sobre el corpus.

Combina recuperación LÉXICA (palabras de la consulta sobre el texto de las fichas) con TRAVESÍA del
grafo (índice en graph/*.tsv: aristas tipadas, validez, procedencia). Devuelve un "paquete de contexto"
con las fichas semilla, sus relaciones, la validez a nivel de cláusula y un bloque `citar:` ya montado
—listo para responder citando nodo, arista y versión.

Es la pieza "Recuperación y fusión" de la arquitectura: el agente (y cualquier otro consumidor) la
llama SIEMPRE antes de responder, no como atajo. Para consumo por programa/agente usa --json.

Sin dependencias (solo stdlib). Lee el índice committeado graph/{nodes,edges,requisitos}.tsv,
que se deriva del front-matter. Si el índice parece desfasado, la ficha manda (regenera con emit_graph).
Si falta el índice:  python3 _tooling/emit_graph.py

Uso:
  python3 _tooling/graphrag.py "pre-auth code grant conformidad"
  python3 _tooling/graphrag.py "revocacion wallet provider" --hops 1 --k 5
  python3 _tooling/graphrag.py "jades firma" --json          # salida estructurada (contrato estable)
"""
import os, re, io, sys, csv, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
G = os.path.join(ROOT, "graph")
BASE = os.path.join(ROOT, "10-normas")   # las rutas de nodes.tsv son relativas a 10-normas (usan ../ si salen)
STOP = set("de la el en y a los las del un una que con por para es son se su sus al o segun "
           "the of to and in for a an is are on with que cual como".split())


def load_tsv(name):
    path = os.path.join(G, name)
    if not os.path.exists(path):
        sys.exit(f"Falta {name}. Regenera el índice: python3 _tooling/emit_graph.py")
    with io.open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def tokens(s):
    return {t for t in re.split(r"[^a-z0-9]+", s.lower()) if len(t) > 2 and t not in STOP}


def parse_args(args):
    hops, k, as_json, query_parts = 1, 5, False, []
    i = 0
    while i < len(args):
        if args[i] == "--hops": hops = int(args[i + 1]); i += 2
        elif args[i] == "--k": k = int(args[i + 1]); i += 2
        elif args[i] == "--json": as_json = True; i += 1
        else: query_parts.append(args[i]); i += 1
    return hops, k, as_json, " ".join(query_parts).strip()


def retrieve(query, hops=1, k=5):
    """Devuelve el paquete de contexto como dict (el contrato que consumen --json, el markdown y el agente)."""
    nodes = {n["id"]: n for n in load_tsv("nodes.tsv")}
    edges = load_tsv("edges.tsv")
    reqs = load_tsv("requisitos.tsv")
    qtok = tokens(query)

    # 1) RECUPERACIÓN LÉXICA: puntúa cada nodo (label/id/provenance x3 + texto de la ficha x1)
    scores = {}
    for nid, n in nodes.items():
        meta = tokens(n["id"] + " " + n["label"] + " " + n["provenance_o_eli"])
        s = 3 * len(qtok & meta)
        ruta = n.get("ruta", "")
        fpath = os.path.normpath(os.path.join(BASE, ruta)) if ruta else ""
        if fpath and os.path.exists(fpath):
            with io.open(fpath, encoding="utf-8", errors="ignore") as f:
                body = tokens(f.read())
            s += len(qtok & body)
        if s > 0:
            scores[nid] = s
    seeds = [nid for nid, _ in sorted(scores.items(), key=lambda x: -x[1])[:k]]

    # 2) TRAVESÍA: expande 'hops' saltos por aristas (ambas direcciones)
    out_e, in_e = {}, {}
    for e in edges:
        out_e.setdefault(e["src"], []).append((e["tipo"], e["dst"]))
        in_e.setdefault(e["dst"], []).append((e["tipo"], e["src"]))
    frontier, ctx = set(seeds), set(seeds)
    for _ in range(hops):
        nxt = set()
        for nid in frontier:
            for _t, d in out_e.get(nid, []): nxt.add(d)
            for _t, s in in_e.get(nid, []): nxt.add(s)
        nxt -= ctx; ctx |= nxt; frontier = nxt

    def fuente_de(n):
        return n["provenance_o_eli"] or "(ver ficha)"

    def validez_de(n):
        return "en vigor" if n["in_force"] == "true" else "NO EN VIGOR"

    # Relaciones tipadas de cada semilla (referencia se resume aparte)
    relations = []
    for nid in seeds:
        typed = [{"tipo": t, "dir": "out", "nodo": d} for t, d in out_e.get(nid, []) if t != "referencia"] + \
                [{"tipo": t, "dir": "in", "nodo": s} for t, s in in_e.get(nid, []) if t != "referencia"]
        ref_out = [d for t, d in out_e.get(nid, []) if t == "referencia"]
        ref_in = [s for t, s in in_e.get(nid, []) if t == "referencia"]
        relations.append({"id": nid, "typed": typed,
                          "referencia_out": ref_out, "referencia_in": ref_in})

    # Requisitos (validez a nivel de cláusula) dentro del contexto alcanzado
    seed_req = [{"ficha": r["ficha"], "clausula": r["clausula"],
                 "en_vigor": r["en_vigor"] == "true", "anulado_por": r["anulado_por"],
                 "enunciado": r["enunciado"]}
                for r in reqs if r["ficha"] in ctx]

    # Bloque CITAR: ya montado (ficha+ruta · fuente/ELI · validez) para pegar en la respuesta
    citar = []
    for nid in seeds:
        n = nodes[nid]
        citar.append({"id": nid, "node_type": n["node_type"], "ruta": n["ruta"],
                      "fuente": fuente_de(n), "validez": validez_de(n)})

    return {
        "query": query, "hops": hops, "k": k,
        "empty": not seeds,
        "seeds": [{"id": nid, "node_type": nodes[nid]["node_type"],
                   "in_force": nodes[nid]["in_force"] == "true",
                   "ruta": nodes[nid]["ruta"], "fuente": fuente_de(nodes[nid])}
                  for nid in seeds],
        "relations": relations,
        "requisitos": seed_req,
        "citar": citar,
        "reached_nodes": len(ctx),
        "total_edges": len(edges),
        "hint": None if seeds else
                "Sin coincidencias léxicas: amplía/reformula la consulta o, si el tema no está en el "
                "corpus, dilo y remite a la fuente oficial (no inventes).",
    }


def print_markdown(pkg):
    q = pkg["query"]
    if pkg["empty"]:
        print(f"# GraphRAG — consulta: {q!r}\n")
        print("Sin coincidencias.")
        print(pkg["hint"])
        return
    print(f"# GraphRAG — consulta: {q!r}\n")
    print(f"## Fichas semilla (recuperación léxica, top {len(pkg['seeds'])})")
    for s in pkg["seeds"]:
        vig = "" if s["in_force"] else "  [NO EN VIGOR]"
        print(f"- {s['id']}  ·{s['node_type']}·{vig}")
        print(f"    ruta: {s['ruta']}  |  fuente: {s['fuente']}")

    print("\n## Relaciones de las semillas — aristas TIPADAS primero, `referencia` resumida")
    for r in pkg["relations"]:
        if not (r["typed"] or r["referencia_out"] or r["referencia_in"]):
            continue
        print(f"- {r['id']}:")
        for t in r["typed"]:
            arrow = f"{t['tipo']} -> {t['nodo']}" if t["dir"] == "out" else f"<- {t['tipo']} <- {t['nodo']}"
            print(f"    {arrow}")
        if r["referencia_out"]:
            m = ", ".join(r["referencia_out"][:6]) + (" …" if len(r["referencia_out"]) > 6 else "")
            print(f"    referencia -> ({len(r['referencia_out'])}): {m}")
        if r["referencia_in"]:
            m = ", ".join(r["referencia_in"][:6]) + (" …" if len(r["referencia_in"]) > 6 else "")
            print(f"    <- referencia ({len(r['referencia_in'])}): {m}")

    if pkg["requisitos"]:
        print("\n## Validez — requisitos en el contexto")
        for r in pkg["requisitos"]:
            estado = "EN VIGOR" if r["en_vigor"] else f"ANULADO por {r['anulado_por']}"
            print(f"- {r['ficha']} · {r['clausula']}: {estado}  ({r['enunciado']})")

    print("\n## Citar (ya montado — pégalo por afirmación)")
    for c in pkg["citar"]:
        val = "" if c["validez"] == "en vigor" else f"  ·{c['validez']}·"
        print(f"- {c['id']}  →  ficha: {c['ruta']}  |  fuente: {c['fuente']}{val}")

    print(f"\n## Alcance: nodos por travesía {pkg['reached_nodes']}  |  aristas del grafo {pkg['total_edges']}")
    print("Regla: por cada afirmación cita la ficha (ruta), la fuente (fuente:/ELI) y, si aplica, "
          "la validez (anulado_por). Nunca presentes como vigente algo con validez NO EN VIGOR.")


def main():
    hops, k, as_json, query = parse_args(sys.argv[1:])
    if not query:
        sys.exit('Uso: python3 _tooling/graphrag.py "tu consulta" [--hops N] [--k N] [--json]')
    pkg = retrieve(query, hops=hops, k=k)
    if as_json:
        json.dump(pkg, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        print_markdown(pkg)


if __name__ == "__main__":
    main()

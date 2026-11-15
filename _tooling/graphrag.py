#!/usr/bin/env python3
"""GraphRAG — recuperación híbrida sobre el corpus (Fase 2, ver 20-decisiones/adr-003-graphrag.md).

Combina recuperación LÉXICA (palabras de la consulta sobre el texto de las fichas) con TRAVESÍA del
grafo (índice en graph/*.tsv: aristas tipadas, validez, procedencia). Devuelve un "paquete de contexto"
con las fichas semilla, sus relaciones y la validez — listo para responder citando nodos y aristas.

Sin dependencias (solo stdlib). Lee el índice committeado graph/{nodes,edges,requisitos}.tsv.
Si falta el índice, regénralo con:  python3 _tooling/emit_graph.py

Uso:   python3 _tooling/graphrag.py "pre-auth code grant conformidad"
       python3 _tooling/graphrag.py "revocacion wallet provider"  --hops 1  --k 5
"""
import os, re, io, sys, csv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
G = os.path.join(ROOT, "graph")
BASE = os.path.join(ROOT, "10-normas")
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

def main():
    args = sys.argv[1:]
    hops = 1; k = 5; query_parts = []
    i = 0
    while i < len(args):
        if args[i] == "--hops": hops = int(args[i+1]); i += 2
        elif args[i] == "--k": k = int(args[i+1]); i += 2
        else: query_parts.append(args[i]); i += 1
    query = " ".join(query_parts).strip()
    if not query:
        sys.exit('Uso: python3 _tooling/graphrag.py "tu consulta"')

    nodes = {n["id"]: n for n in load_tsv("nodes.tsv")}
    edges = load_tsv("edges.tsv")
    reqs  = load_tsv("requisitos.tsv")
    qtok = tokens(query)

    # 1) RECUPERACIÓN LÉXICA: puntúa cada nodo (label/id/provenance x3 + texto de la ficha x1)
    scores = {}
    for nid, n in nodes.items():
        meta = tokens(n["id"] + " " + n["label"] + " " + n["provenance_o_eli"])
        s = 3 * len(qtok & meta)
        ruta = n.get("ruta", "")
        fpath = os.path.join(BASE, ruta) if ruta else ""
        if fpath and os.path.exists(fpath):
            with io.open(fpath, encoding="utf-8", errors="ignore") as f:
                body = tokens(f.read())
            s += len(qtok & body)
        if s > 0:
            scores[nid] = s
    seeds = [nid for nid, _ in sorted(scores.items(), key=lambda x: -x[1])[:k]]
    if not seeds:
        print("Sin coincidencias léxicas para:", query); return

    # 2) TRAVESÍA: expande 'hops' saltos por aristas (ambas direcciones)
    out_e = {}; in_e = {}
    for e in edges:
        out_e.setdefault(e["src"], []).append((e["tipo"], e["dst"]))
        in_e.setdefault(e["dst"], []).append((e["tipo"], e["src"]))
    frontier = set(seeds); ctx = set(seeds)
    for _ in range(hops):
        nxt = set()
        for nid in frontier:
            for _t, d in out_e.get(nid, []): nxt.add(d)
            for _t, s in in_e.get(nid, []): nxt.add(s)
        nxt -= ctx; ctx |= nxt; frontier = nxt

    # 3) PAQUETE DE CONTEXTO
    print(f"# GraphRAG — consulta: {query!r}\n")
    print(f"## Fichas semilla (recuperación léxica, top {len(seeds)})")
    for nid in seeds:
        n = nodes[nid]
        vig = "" if n["in_force"] == "true" else "  [NO EN VIGOR]"
        print(f"- {nid}  ·{n['node_type']}·{vig}")
        print(f"    ruta: {n['ruta']}  |  fuente: {n['provenance_o_eli'] or '(ver ficha)'}")

    print(f"\n## Relaciones de las semillas — aristas TIPADAS primero, `referencia` resumida")
    for nid in seeds:
        typed = [f"{t} -> {d}" for t, d in out_e.get(nid, []) if t != "referencia"] + \
                [f"<- {t} <- {s}" for t, s in in_e.get(nid, []) if t != "referencia"]
        ref_out = [d for t, d in out_e.get(nid, []) if t == "referencia"]
        ref_in  = [s for t, s in in_e.get(nid, []) if t == "referencia"]
        if not (typed or ref_out or ref_in):
            continue
        print(f"- {nid}:")
        for r in typed:
            print(f"    {r}")
        if ref_out:
            muestra = ", ".join(ref_out[:6]) + (" …" if len(ref_out) > 6 else "")
            print(f"    referencia -> ({len(ref_out)}): {muestra}")
        if ref_in:
            muestra = ", ".join(ref_in[:6]) + (" …" if len(ref_in) > 6 else "")
            print(f"    <- referencia ({len(ref_in)}): {muestra}")

    anulados = [r for r in reqs if r["anulado_por"]]
    seed_req = [r for r in reqs if r["ficha"] in ctx]
    if seed_req:
        print("\n## Validez — requisitos en el contexto")
        for r in seed_req:
            estado = "EN VIGOR" if r["en_vigor"] == "true" else f"ANULADO por {r['anulado_por']}"
            print(f"- {r['ficha']} · {r['clausula']}: {estado}  ({r['enunciado']})")

    print(f"\n## Nodos alcanzados por travesía: {len(ctx)}  |  aristas totales del grafo: {len(edges)}")
    print("Cómo citar: por cada afirmación, da la ficha (ruta), la fuente (fuente:) y, si aplica, "
          "la arista de validez (anulado_por) del índice.")

if __name__ == "__main__":
    main()

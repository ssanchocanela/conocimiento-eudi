#!/usr/bin/env python3
"""Render del grafo a PNG de alta resolución, agrupado por acto (sin navegador).

Lee el índice graph/{nodes,edges}.tsv, agrupa los estándares por el Implementing Act que los mandata
(aristas mandatado-por), dibuja una caja-clúster por acto con sus estándares dentro (mismos colores
que el explorador) y guarda un PNG. Sin dependencias de binarios externos (solo matplotlib+networkx).

Uso:
  python3 _tooling/render_graph.py                       # agrupado por acto, todo
  python3 _tooling/render_graph.py --backbone            # solo backbone: oculta referencia y 'sin acto'
  python3 _tooling/render_graph.py --dpi 300 --out mi.png
Requiere: matplotlib, networkx (pip install matplotlib networkx).
"""
import os, csv, io, sys, math, argparse

try:
    import networkx as nx
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
except ImportError as e:
    sys.exit(f"Falta dependencia: {e}. Instala con: pip install matplotlib networkx")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
G = os.path.join(ROOT, "graph")

ACTCOL = {"reg-2024-2982": "#378ADD", "reg-2024-2977": "#1D9E75", "reg-2024-2979": "#BA7517",
          "reg-2025-848": "#7F77DD", "reg-2026-1730": "#D4537E", "reg-2026-1731": "#E24B4A",
          "permiso-conduccion-movil-mdl": "#639922"}
ACTLAB = {"permiso-conduccion-movil-mdl": "mDL 2026/2266"}
ECOL = {"referencia": "#d3d8dd", "mandatado-por": "#BA7517", "perfila": "#1D9E75",
        "perfilado-por": "#1D9E75", "usa": "#378ADD", "define": "#7F77DD", "ancla-en": "#D4537E"}
EXTRA = ["#0C447C", "#085041", "#633806", "#3C3489", "#72243E"]

def load(name):
    with io.open(os.path.join(G, name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def act_name(a):
    if a in ACTLAB:
        return ACTLAB[a]
    if a.startswith("reg-"):
        r = a[4:]; i = r.find("-")
        return (r[:i] + "/" + r[i + 1:]) if i > 0 else r
    return a

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(G, "grafo-agrupado-por-acto.png"))
    ap.add_argument("--dpi", type=int, default=220)
    ap.add_argument("--backbone", action="store_true", help="oculta referencia y nodos sin acto")
    args = ap.parse_args()

    nodes = {n["id"]: n for n in load("nodes.tsv")}
    edges = load("edges.tsv")

    # acto que mandata cada nodo (igual que el explorador)
    n2act = {}
    for e in edges:
        if e["tipo"] == "mandatado-por":
            n2act.setdefault(e["src"], e["dst"])
            n2act[e["dst"]] = e["dst"]
    acts = sorted({a for a in n2act.values()})
    pi = 0
    for a in acts:
        if a not in ACTCOL:
            ACTCOL[a] = EXTRA[pi % len(EXTRA)]; pi += 1

    # posiciones: un sub-layout por clúster, colocados en una rejilla
    pos, cluster_members = {}, {}
    cols = max(1, math.ceil(math.sqrt(len(acts))))
    CELLW, CELLH, SCALE = 10.0, 8.0, 3.2
    for i, a in enumerate(acts):
        members = [nid for nid in nodes if n2act.get(nid) == a]
        cluster_members[a] = members
        sub = nx.Graph()
        sub.add_nodes_from(members)
        for e in edges:
            if e["src"] in members and e["dst"] in members:
                sub.add_edge(e["src"], e["dst"])
        p = nx.spring_layout(sub, seed=42, k=1.4, scale=SCALE) if members else {}
        cx, cy = (i % cols) * CELLW, -(i // cols) * CELLH
        for nid, (x, y) in p.items():
            pos[nid] = (cx + x, cy + y)

    # nodos sin acto
    sin = [nid for nid in nodes if nid not in n2act]
    if not args.backbone and sin:
        subG = nx.Graph(); subG.add_nodes_from(sin)
        for e in edges:
            if e["src"] in sin and e["dst"] in sin:
                subG.add_edge(e["src"], e["dst"])
        p = nx.spring_layout(subG, seed=7, k=0.5, scale=max(CELLW * cols, 20) / 2.2)
        rows = math.ceil(len(acts) / cols)
        band_y = -(rows) * CELLH - 5
        cx = (cols - 1) * CELLW / 2
        for nid, (x, y) in p.items():
            pos[nid] = (cx + x, band_y + y * 0.5)

    fig_w = max(14, cols * 4.2)
    fig_h = max(9, (math.ceil(len(acts) / cols) + (1 if (not args.backbone and sin) else 0)) * 4.2)
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.axis("off")

    # aristas
    for e in edges:
        u, v, t = e["src"], e["dst"], e["tipo"]
        if u not in pos or v not in pos:
            continue
        if t == "referencia" and args.backbone:
            continue
        touches_sin = (u in sin or v in sin)
        if touches_sin and args.backbone:
            continue
        col = ECOL.get(t, "#9aa3ab")
        if t == "referencia":
            a_, lw = (0.10 if touches_sin else 0.22), 0.4
        else:
            a_, lw = (0.25 if touches_sin else 0.8), 1.1
        x1, y1 = pos[u]; x2, y2 = pos[v]
        ax.plot([x1, x2], [y1, y2], color=col, alpha=a_, lw=lw, zorder=1)

    # cajas-clúster
    for a in acts:
        ms = [pos[m] for m in cluster_members[a] if m in pos]
        if not ms:
            continue
        xs, ys = [p[0] for p in ms], [p[1] for p in ms]
        x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
        pad = 0.9
        box = FancyBboxPatch((x0 - pad, y0 - pad), (x1 - x0) + 2 * pad, (y1 - y0) + 2 * pad,
                             boxstyle="round,pad=0.3", linewidth=1.4, edgecolor=ACTCOL[a],
                             facecolor=ACTCOL[a], alpha=0.06, zorder=0)
        ax.add_patch(box)
        ax.text(x0 - pad, y1 + pad + 0.3, act_name(a), color=ACTCOL[a], fontsize=12,
                fontweight="bold", va="bottom", zorder=4)

    # nodos
    for nid, n in nodes.items():
        if nid not in pos:
            continue
        a = n2act.get(nid)
        is_sin = nid not in n2act
        col = ACTCOL.get(a, "#c9ced3") if a else "#d0d4d8"
        is_act = n["node_type"] == "InstrumentoLegal"
        size = 90 if is_act else 26
        alpha = 0.18 if is_sin else 0.95
        ax.scatter([pos[nid][0]], [pos[nid][1]], s=size, c=col, alpha=alpha,
                   marker="D" if is_act else "o", edgecolors="white", linewidths=0.4, zorder=3)
        if a and not is_sin:   # etiqueta solo dentro de clúster (pocas)
            lbl = act_name(a) if is_act else nid
            ax.text(pos[nid][0], pos[nid][1] + 0.28, lbl, fontsize=5.0, ha="center",
                    va="bottom", color="#223", zorder=4)

    ax.set_title("Grafo EUDI — estándares agrupados por el acto que los mandata",
                 fontsize=15, color="#1a2b3c", pad=14)
    ax.autoscale(); ax.margins(0.03)
    fig.tight_layout()
    fig.savefig(args.out, dpi=args.dpi, bbox_inches="tight", facecolor="white")
    w, h = fig.get_size_inches() * args.dpi
    print(f"PNG: {os.path.relpath(args.out, ROOT)}  ~{int(w)}x{int(h)} px  ({len(acts)} clústeres, "
          f"{len([n for n in nodes if n in pos])} nodos dibujados)")

if __name__ == "__main__":
    main()

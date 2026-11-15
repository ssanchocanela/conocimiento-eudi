#!/usr/bin/env python3
"""Emisor del grafo de conocimiento (Fase 1-2, ver 20-decisiones/adr-002-emision-grafo-rdf.md
y adr-003-graphrag.md).

Lee el front-matter tipado de las fichas de 10-normas/ (Fase 0) y emite:
  - graph/eudi-kg.ttl          grafo RDF/Turtle (SPARQL con rdflib)            [gitignored]
  - graph/nodes.tsv            indice greppable de nodos                        [commit]
  - graph/edges.tsv            indice greppable de aristas                      [commit]
  - graph/requisitos.tsv       requisitos con validez                           [commit]
Los TSV son el indice que consume el agente eudi-normas (Read/Grep) sin ejecutar nada.
Fuente de verdad = Markdown; estos ficheros NO se editan a mano, se regeneran.

Uso:   python3 _tooling/emit_graph.py
Requiere: PyYAML y rdflib (pip install pyyaml rdflib).
"""
import os, re, io, glob, sys

try:
    import yaml
    from rdflib import Graph, Namespace, Literal, URIRef
    from rdflib.namespace import RDF, RDFS, OWL, DCTERMS, XSD
except ImportError as e:
    sys.exit(f"Falta dependencia: {e}. Instala con: pip install pyyaml rdflib")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.path.join(ROOT, "10-normas")
OUT_DIR = os.path.join(ROOT, "graph")
ELI = "http://data.europa.eu/eli/"

NODE = Namespace("https://w3id.org/eudi-kg/node/")
REQ  = Namespace("https://w3id.org/eudi-kg/req/")
O    = Namespace("https://w3id.org/eudi-kg/onto#")

def frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    return yaml.safe_load(text[3:end])

def clean(s):
    return "" if s is None else str(s).replace("\t", " ").replace("\n", " ").strip()

g = Graph()
g.bind("kg", NODE); g.bind("req", REQ); g.bind("o", O)
g.bind("owl", OWL); g.bind("dcterms", DCTERMS)

node_rows, edge_rows, req_rows, conf_rows = [], [], [], []   # para los TSV
nodes = edges = reqs = confs = 0

# 1) instrumentos legales desde el tracker (ELI + label)
tracker = os.path.join(BASE, "01-marco-legal/_tracker-eur-lex.md")
if os.path.exists(tracker):
    with io.open(tracker, encoding="utf-8") as f:
        fm = frontmatter(f.read()) or {}
    for inst in (fm.get("instrumentos") or []):
        iid = inst["id"]; g.add((NODE[iid], RDF.type, O.InstrumentoLegal))
        nombre = inst.get("nombre", "")
        if nombre: g.add((NODE[iid], RDFS.label, Literal(nombre)))
        eli = inst.get("eli", "")
        if eli and eli != "(por confirmar)":
            g.add((NODE[iid], OWL.sameAs, URIRef(ELI + eli)))
        node_rows.append([iid, "InstrumentoLegal", "true",
                          (eli if eli and eli != "(por confirmar)" else ""),
                          "01-marco-legal/_tracker-eur-lex.md", clean(nombre)])
        nodes += 1

# 2) fichas tipadas de 10-normas/ y, si existe, conformidad/ (nodos Despliegue)
paths = sorted(glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True))
CONF_DIR = os.path.join(ROOT, "conformidad")
if os.path.isdir(CONF_DIR):
    paths += sorted(glob.glob(os.path.join(CONF_DIR, "**", "*.md"), recursive=True))
for path in paths:
    with io.open(path, encoding="utf-8") as f:
        text = f.read()
    if "node_type:" not in text:
        continue
    fm = frontmatter(text)
    if not fm or "id" not in fm:
        continue
    nid = fm["id"]; subj = NODE[nid]
    rel = os.path.relpath(path, BASE)
    nt = fm.get("node_type", "Concepto")
    inforce = bool(fm.get("in_force", True))
    g.add((subj, RDF.type, O[nt]))
    label = clean(fm.get("tema"))
    if label: g.add((subj, RDFS.label, Literal(str(fm["tema"]))))
    g.add((subj, O.inForce, Literal(inforce, datatype=XSD.boolean)))
    prov = fm.get("provenance") or {}
    prov_s = prov.get("instrumento", "") if isinstance(prov, dict) else ""
    if prov_s:
        g.add((subj, DCTERMS.source, Literal(prov_s)))
    node_rows.append([nid, nt, str(inforce).lower(), clean(prov_s), rel, label])
    for r in (fm.get("relations") or []):
        if not isinstance(r, dict) or "tipo" not in r or "destino" not in r:
            continue
        g.add((subj, O[str(r["tipo"])], NODE[str(r["destino"])]))
        edge_rows.append([nid, str(r["tipo"]), str(r["destino"])])
        edges += 1
    for rq in (fm.get("requisitos") or []):
        if not isinstance(rq, dict) or "id" not in rq:
            continue
        rnode = REQ[f"{nid}__{rq['id']}"]
        g.add((subj, O.tieneRequisito, rnode))
        g.add((rnode, RDF.type, O.Requisito))
        enun = clean(rq.get("enunciado"))
        if enun: g.add((rnode, RDFS.label, Literal(rq["enunciado"])))
        env = bool(rq.get("en_vigor", True))
        g.add((rnode, O.enVigor, Literal(env, datatype=XSD.boolean)))
        anul = rq.get("anulado_por", "")
        if anul:
            g.add((rnode, O["anulado-por"], NODE[str(anul)]))
        req_rows.append([nid, str(rq["id"]), str(env).lower(), clean(anul), enun])
        reqs += 1
    for cf in (fm.get("conformidad") or []):
        if not isinstance(cf, dict) or "requisito" not in cf:
            continue
        estado = str(cf.get("estado", "incumple"))
        pred = O.implementa if estado == "implementa" else O.incumple
        g.add((subj, pred, REQ[str(cf["requisito"])]))
        conf_rows.append([nid, estado, str(cf["requisito"]), clean(cf.get("nota"))])
        confs += 1
    nodes += 1

os.makedirs(OUT_DIR, exist_ok=True)
g.serialize(destination=os.path.join(OUT_DIR, "eudi-kg.ttl"), format="turtle")

def write_tsv(name, header, rows):
    with io.open(os.path.join(OUT_DIR, name), "w", encoding="utf-8") as f:
        f.write("\t".join(header) + "\n")
        for r in sorted(rows):
            f.write("\t".join(r) + "\n")

write_tsv("nodes.tsv", ["id", "node_type", "in_force", "provenance_o_eli", "ruta", "label"], node_rows)
write_tsv("edges.tsv", ["src", "tipo", "dst"], edge_rows)
write_tsv("requisitos.tsv", ["ficha", "clausula", "en_vigor", "anulado_por", "enunciado"], req_rows)
write_tsv("conformidad.tsv", ["despliegue", "estado", "requisito", "nota"], conf_rows)

print("Grafo emitido en graph/:")
print(f"  eudi-kg.ttl: {len(g)} tripletas")
print(f"  nodes.tsv: {len(node_rows)}  |  edges.tsv: {len(edge_rows)}  |  "
      f"requisitos.tsv: {len(req_rows)}  |  conformidad.tsv: {len(conf_rows)}")

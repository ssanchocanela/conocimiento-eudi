#!/usr/bin/env python3
"""Emisor del grafo de conocimiento (Fase 1, ver 20-decisiones/adr-002-emision-grafo-rdf.md).

Lee el front-matter tipado de las fichas de 10-normas/ (Fase 0) y emite un grafo RDF/Turtle.
Fuente de verdad = Markdown; este fichero NO se edita a mano, se regenera.

Uso:   python3 _tooling/emit_graph.py            # -> graph/eudi-kg.ttl
Requiere: PyYAML y rdflib (pip install pyyaml rdflib).

Mapeo ontológico (prefijos w3id placeholder, cambiables sin tocar el modelo):
  nodo         kg:<id>            a  o:<NodeType>
  arista        kg:<src>  o:<tipo>  kg:<dst>
  procedencia  kg:<id>  dcterms:source  "<provenance.instrumento>"   (PROV-O ligero)
  validez       o:inForce (bool);  requisitos como nodos req:<id>__<clausula> con o:enVigor / o:anulado-por
  legislación  kg:reg-AAAA-NNNN  owl:sameAs  <ELI de EUR-Lex>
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
OUT = os.path.join(OUT_DIR, "eudi-kg.ttl")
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

g = Graph()
g.bind("kg", NODE); g.bind("req", REQ); g.bind("o", O)
g.bind("owl", OWL); g.bind("dcterms", DCTERMS)

nodes = edges = reqs = 0

# 1) instrumentos legales desde el tracker (ELI + label)
tracker = os.path.join(BASE, "01-marco-legal/_tracker-eur-lex.md")
if os.path.exists(tracker):
    with io.open(tracker, encoding="utf-8") as f:
        fm = frontmatter(f.read()) or {}
    for inst in (fm.get("instrumentos") or []):
        iid = inst["id"]; g.add((NODE[iid], RDF.type, O.InstrumentoLegal))
        if inst.get("nombre"): g.add((NODE[iid], RDFS.label, Literal(inst["nombre"])))
        eli = inst.get("eli", "")
        if eli and eli != "(por confirmar)":
            g.add((NODE[iid], OWL.sameAs, URIRef(ELI + eli)))
        nodes += 1

# 2) fichas tipadas
for path in sorted(glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True)):
    with io.open(path, encoding="utf-8") as f:
        text = f.read()
    if "node_type:" not in text:
        continue
    fm = frontmatter(text)
    if not fm or "id" not in fm:
        continue
    nid = fm["id"]; subj = NODE[nid]
    g.add((subj, RDF.type, O[fm.get("node_type", "Concepto")]))
    if fm.get("tema"):
        g.add((subj, RDFS.label, Literal(str(fm["tema"]))))
    g.add((subj, O.inForce, Literal(bool(fm.get("in_force", True)), datatype=XSD.boolean)))
    prov = fm.get("provenance") or {}
    if isinstance(prov, dict) and prov.get("instrumento"):
        g.add((subj, DCTERMS.source, Literal(prov["instrumento"])))
    for r in (fm.get("relations") or []):
        if not isinstance(r, dict) or "tipo" not in r or "destino" not in r:
            continue
        g.add((subj, O[str(r["tipo"])], NODE[str(r["destino"])]))
        edges += 1
    for rq in (fm.get("requisitos") or []):
        if not isinstance(rq, dict) or "id" not in rq:
            continue
        rnode = REQ[f"{nid}__{rq['id']}"]
        g.add((subj, O.tieneRequisito, rnode))
        g.add((rnode, RDF.type, O.Requisito))
        if rq.get("enunciado"): g.add((rnode, RDFS.label, Literal(rq["enunciado"])))
        g.add((rnode, O.enVigor, Literal(bool(rq.get("en_vigor", True)), datatype=XSD.boolean)))
        if rq.get("anulado_por"):
            g.add((rnode, O["anulado-por"], NODE[str(rq["anulado_por"])]))
        reqs += 1
    nodes += 1

os.makedirs(OUT_DIR, exist_ok=True)
g.serialize(destination=OUT, format="turtle")
print(f"Grafo emitido: {os.path.relpath(OUT, ROOT)}")
print(f"  nodos: {nodes}  |  aristas: {edges}  |  requisitos: {reqs}  |  tripletas: {len(g)}")

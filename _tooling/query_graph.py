#!/usr/bin/env python3
"""Consultas SPARQL de demostración sobre el grafo emitido (graph/eudi-kg.ttl).

Uso:   python3 _tooling/query_graph.py      (requiere rdflib; emite el grafo si falta)
"""
import os, sys, subprocess
try:
    from rdflib import Graph
except ImportError:
    sys.exit("Falta rdflib: pip install rdflib")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TTL = os.path.join(ROOT, "graph", "eudi-kg.ttl")
if not os.path.exists(TTL):
    subprocess.run([sys.executable, os.path.join(HERE, "emit_graph.py")], check=True)

g = Graph(); g.parse(TTL, format="turtle")
PRE = """PREFIX o: <https://w3id.org/eudi-kg/onto#>
PREFIX kg: <https://w3id.org/eudi-kg/node/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX owl: <http://www.w3.org/2002/07/owl#>
"""

def run(title, q):
    print(f"\n### {title}")
    for row in g.query(PRE + q):
        print("  " + " | ".join("" if v is None else str(v).split("/")[-1].split("#")[-1] for v in row))

run("Distribución de tipos de nodo",
    "SELECT ?t (COUNT(?n) AS ?n2) WHERE { ?n rdf:type ?t } GROUP BY ?t ORDER BY DESC(?n2)")

run("¿Es pre-auth-only conforme? — requisitos de grants (TS 119 472-3) y su validez",
    """SELECT ?clausula ?enVigor ?anuladoPor WHERE {
         kg:etsi-119-472-3-emision o:tieneRequisito ?req .
         ?req o:enVigor ?enVigor .
         BIND(REPLACE(STR(?req), '.*__', '') AS ?clausula)
         OPTIONAL { ?req <https://w3id.org/eudi-kg/onto#anulado-por> ?anuladoPor }
       } ORDER BY ?clausula""")

run("Requisitos anulados y por qué instrumento (con ELI si consta)",
    """SELECT ?clausula ?instrumento ?eli WHERE {
         ?req <https://w3id.org/eudi-kg/onto#anulado-por> ?instrumento .
         BIND(REPLACE(STR(?req), '.*__', '') AS ?clausula)
         OPTIONAL { ?instrumento owl:sameAs ?eli }
       }""")

run("Top 5 nodos más referenciados (in-degree de o:referencia)",
    """SELECT ?dst (COUNT(?s) AS ?n) WHERE { ?s o:referencia ?dst }
       GROUP BY ?dst ORDER BY DESC(?n) LIMIT 5""")

print(f"\nTripletas totales: {len(g)}")

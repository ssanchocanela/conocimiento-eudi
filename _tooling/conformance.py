#!/usr/bin/env python3
"""Motor de conformidad SHACL (Fase 3, ver 20-decisiones/adr-004-conformidad-shacl.md).

Valida el grafo (graph/eudi-kg.ttl) contra graph/shapes.ttl con pyshacl:
  - integridad del grafo de conocimiento (requisitos, anulaciones, procedencia, ELI);
  - conformidad: requisitos EN VIGOR incumplidos por algún nodo Despliegue.

Uso:   python3 _tooling/conformance.py
Requiere: pyshacl, rdflib (pip install pyshacl rdflib). Regenera el grafo si falta.
"""
import os, sys, subprocess
try:
    from pyshacl import validate
    from rdflib import Graph
except ImportError as e:
    sys.exit(f"Falta dependencia: {e}. Instala con: pip install pyshacl rdflib")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TTL = os.path.join(ROOT, "graph", "eudi-kg.ttl")
SHAPES = os.path.join(ROOT, "graph", "shapes.ttl")
if not os.path.exists(TTL):
    subprocess.run([sys.executable, os.path.join(HERE, "emit_graph.py")], check=True)

conforms, results_graph, _ = validate(
    TTL, shacl_graph=SHAPES, data_graph_format="turtle", shacl_graph_format="turtle",
    advanced=True, allow_warnings=True, inference="none")

SEV = {"Violation": 0, "Warning": 1, "Info": 2}
def short(u): return str(u).split("#")[-1].split("/")[-1]

q = """PREFIX sh: <http://www.w3.org/ns/shacl#>
SELECT ?sev ?focus ?msg WHERE {
  ?r a sh:ValidationResult ; sh:resultSeverity ?sev ; sh:focusNode ?focus ; sh:resultMessage ?msg .
}"""
rows = [(short(s), short(f), str(m)) for s, f, m in results_graph.query(q)]
rows.sort(key=lambda r: (SEV.get(r[0], 9), r[1]))

viol = sum(1 for r in rows if r[0] == "Violation")
warn = sum(1 for r in rows if r[0] == "Warning")

print("=" * 72)
print(f"CONFORMIDAD DEL GRAFO — ¿conforme?: {'SÍ' if conforms else 'NO'}  "
      f"(violaciones: {viol}, avisos: {warn})")
print("=" * 72)
for sev, focus, msg in rows:
    tag = {"Violation": "✗ VIOLACIÓN", "Warning": "⚠ aviso", "Info": "· info"}.get(sev, sev)
    print(f"[{tag}] {focus}\n      {msg}")
if not rows:
    print("Sin hallazgos: el grafo cumple todas las shapes.")
print("-" * 72)
print("Nota: las violaciones de conformidad son requisitos EN VIGOR incumplidos por un Despliegue; "
      "los avisos son higiene del grafo (procedencia/ELI).")
sys.exit(0)

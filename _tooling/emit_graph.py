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
import os, re, io, glob, sys, json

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

EXPLORER_HTML = r"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Grafo EUDI — explorador</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/cytoscape/3.30.2/cytoscape.min.js"></script>
<style>
  :root{--bg:#f6f7f9;--panel:#fff;--ink:#1a2b3c;--muted:#5f6b78;--line:#e2e6ea}
  *{box-sizing:border-box} html,body{margin:0;height:100%;font-family:-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
  #app{display:flex;flex-direction:column;height:100vh}
  header{padding:8px 12px;border-bottom:1px solid var(--line);display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:var(--panel)}
  header b{font-weight:600} input,button{font:inherit;padding:5px 8px;border:1px solid var(--line);border-radius:6px;background:#fff}
  button{cursor:pointer} #chips{display:flex;gap:6px;flex-wrap:wrap}
  .chip{font-size:12px;padding:3px 8px;border-radius:12px;border:1px solid var(--line);cursor:pointer;user-select:none;display:flex;align-items:center;gap:5px}
  .chip .dot{width:9px;height:9px;border-radius:50%}
  .chip.off{opacity:.35;text-decoration:line-through}
  main{flex:1;display:flex;min-height:0} #cy{flex:1;min-width:0}
  #side{width:320px;border-left:1px solid var(--line);background:var(--panel);padding:14px;overflow:auto}
  #side h2{font-size:15px;margin:0 0 2px} #side .t{font-size:12px;color:var(--muted);margin-bottom:10px}
  #side dl{margin:0;font-size:13px} #side dt{color:var(--muted);margin-top:8px} #side dd{margin:2px 0 0}
  #side .rel{font-size:12.5px;padding:3px 0;border-top:1px solid var(--line)}
  #side .rel b{font-weight:600} .pill{font-size:11px;padding:1px 6px;border-radius:10px;background:#eef1f4;color:#44515e}
  .warn{color:#a3372d;font-weight:600}
  small.hint{color:var(--muted)}
</style></head>
<body><div id="app">
  <header>
    <b>Grafo EUDI</b>
    <input id="q" placeholder="buscar nodo…" size="18">
    <label style="font-size:12px"><input type="checkbox" id="href"> ocultar <code>referencia</code></label>
    <button id="relayout">re-ordenar</button>
    <button id="png" title="descargar la vista como PNG">PNG</button>
    <select id="cmode" style="font-size:12px"><option value="tipo">color: por tipo</option><option value="acto">color: por acto</option></select>
    <label style="font-size:12px"><input type="checkbox" id="grp"> agrupar por acto</label>
    <span id="chips"></span>
    <span id="actlegend" style="display:none;gap:6px;flex-wrap:wrap"></span>
    <small class="hint" id="count"></small>
  </header>
  <main><div id="cy"></div>
    <aside id="side"><h2>Explorador del grafo</h2><div class="t">Pulsa un nodo para ver su ficha y relaciones. Colores = tipo de nodo. Aristas tipadas (mandata/perfila/usa…) en color; <code>referencia</code> en gris.</div></aside>
  </main>
</div>
<script>
const NODES=@@NODES@@, EDGES=@@EDGES@@;
const TCOL={Estandar:"#378ADD",Perfil:"#1D9E75",InstrumentoLegal:"#BA7517",Concepto:"#7F77DD",Lista:"#888780",Proceso:"#D4537E",Despliegue:"#E24B4A",Requisito:"#639922",CasoDeUso:"#2BA6A0"};
const ECOL={"referencia":"#d3d8dd","mandatado-por":"#BA7517","mandata":"#BA7517","perfila":"#1D9E75","perfilado-por":"#1D9E75","usa":"#378ADD","define":"#7F77DD","ancla-en":"#D4537E","tieneRequisito":"#b4b2a9","anulado-por":"#E24B4A","incumple":"#E24B4A","implementa":"#639922"};
const cy=cytoscape({container:document.getElementById("cy"),
  elements:[...NODES,...EDGES],
  style:[
    {selector:"node",style:{"background-color":e=>TCOL[e.data("tipo")]||"#888780","label":"data(disp)","font-size":"6px","color":"#223","text-wrap":"wrap","text-max-width":"80px","width":14,"height":14,"border-width":e=>e.data("inforce")==="false"?2.5:0,"border-color":"#E24B4A"}},
    {selector:'node[tipo="Requisito"]',style:{"shape":"round-rectangle","width":11,"height":11,"font-size":"5px"}},
    {selector:"node[?isgrp]",style:{"background-color":n=>ACTCOL[n.data("act")]||"#ccc","background-opacity":0.07,"border-width":1.2,"border-color":n=>ACTCOL[n.data("act")]||"#ccc","label":"data(label)","text-valign":"top","text-halign":"center","font-size":"11px","font-weight":"bold","color":n=>ACTCOL[n.data("act")]||"#555","shape":"round-rectangle","padding":"12px","text-margin-y":"-2px"}},
    {selector:"edge",style:{"line-color":e=>ECOL[e.data("tipo")]||"#9aa3ab","width":e=>e.data("tipo")==="referencia"?0.6:1.6,"curve-style":"bezier","target-arrow-shape":"triangle","target-arrow-color":e=>ECOL[e.data("tipo")]||"#9aa3ab","arrow-scale":0.6,"opacity":e=>e.data("tipo")==="referencia"?0.5:0.95}},
    {selector:"node.sel",style:{"border-width":3,"border-color":"#111"}},
    {selector:".dim",style:{"opacity":0.08}},
    {selector:".faded",style:{"opacity":0.13}}
  ],
  layout:{name:"cose",animate:false,nodeRepulsion:9000,idealEdgeLength:60,padding:30},
  wheelSensitivity:0.25});

// chips de tipo
const types=[...new Set(NODES.map(n=>n.data.tipo))].sort();
const chips=document.getElementById("chips");
types.forEach(t=>{const c=document.createElement("span");c.className="chip";c.dataset.t=t;
  c.innerHTML=`<span class="dot" style="background:${TCOL[t]||"#888"}"></span>${t}`;
  c.onclick=()=>{c.classList.toggle("off");const on=!c.classList.contains("off");cy.nodes(`[tipo="${t}"]`).style("display",on?"element":"none");};
  chips.appendChild(c);});
document.getElementById("count").textContent=`${NODES.length} nodos · ${EDGES.length} aristas`;

// colorear por el acto que mandata cada estandar (eje "que legislacion gobierna que")
const ACTCOL={"reg-2024-2982":"#378ADD","reg-2024-2977":"#1D9E75","reg-2024-2979":"#BA7517","reg-2025-848":"#7F77DD","reg-2026-1730":"#D4537E","reg-2026-1731":"#E24B4A","permiso-conduccion-movil-mdl":"#639922"};
const ACTLAB={"permiso-conduccion-movil-mdl":"mDL 2026/2266"};
const n2act={};
EDGES.forEach(e=>{if(e.data.tipo==="mandatado-por"){if(!(e.data.source in n2act))n2act[e.data.source]=e.data.target;n2act[e.data.target]=e.data.target;}});
const actlegend=document.getElementById("actlegend");
const actsPresent=[...new Set(Object.values(n2act))].sort();
const extra=["#0C447C","#085041","#633806","#3C3489","#72243E"];let pi=0;
actsPresent.forEach(a=>{if(!ACTCOL[a])ACTCOL[a]=extra[pi++%extra.length];});
const actName=a=>ACTLAB[a]||a.replace("reg-","").replace(/-(?=\d)/,"/");
actlegend.innerHTML=actsPresent.map(a=>`<span class="chip" style="cursor:default"><span class="dot" style="background:${ACTCOL[a]}"></span>${actName(a)}</span>`).join("")+`<span class="chip" style="cursor:default"><span class="dot" style="background:#d0d4d8"></span>sin acto</span>`;
function applyColor(mode){cy.batch(()=>{cy.nodes().forEach(n=>{if(n.data("isgrp"))return;let c;if(mode==="acto"){const a=n2act[n.id()];c=a?ACTCOL[a]:"#d0d4d8";}else{c=TCOL[n.data("tipo")]||"#888780";}n.style("background-color",c);});});actlegend.style.display=mode==="acto"?"flex":"none";}
document.getElementById("cmode").onchange=e=>applyColor(e.target.value);

// agrupar visualmente por acto (nodos compuestos: cada acto = una caja contenedora)
function relayout(){cy.layout({name:"cose",animate:false,nodeRepulsion:9000,idealEdgeLength:55,padding:30,nestingFactor:1.15}).run();}
function cluster(on){cy.batch(()=>{
  if(on){
    actsPresent.forEach(a=>{if(!cy.getElementById("grp-"+a).length)
      cy.add({group:"nodes",data:{id:"grp-"+a,label:actName(a),isgrp:true,act:a}});});
    cy.nodes().forEach(n=>{if(n.data("isgrp"))return;const a=n2act[n.id()];if(a)n.move({parent:"grp-"+a});else n.addClass("faded");});
    cy.edges().forEach(e=>{if(!n2act[e.data("source")]||!n2act[e.data("target")])e.addClass("faded");});
  }else{
    cy.elements().removeClass("faded");
    cy.nodes().forEach(n=>{if(!n.data("isgrp"))n.move({parent:null});});
    cy.remove(cy.nodes("[?isgrp]"));
  }});relayout();}
document.getElementById("grp").onchange=e=>cluster(e.target.checked);

// exportar la vista a PNG en alta resolucion (lado largo ~4000px, apto para impresion)
document.getElementById("png").onclick=()=>{const bb=cy.elements().boundingBox();
  const scale=Math.max(2,Math.min(8,4000/Math.max(bb.w||1200,bb.h||1200)));
  const uri=cy.png({scale:scale,full:true,bg:"#ffffff"});
  const a=document.createElement("a");a.href=uri;a.download="grafo-eudi.png";document.body.appendChild(a);a.click();a.remove();};

document.getElementById("href").onchange=e=>cy.edges('[tipo="referencia"]').style("display",e.target.checked?"none":"element");
document.getElementById("relayout").onclick=()=>cy.layout({name:"cose",animate:false,nodeRepulsion:9000,idealEdgeLength:60}).run();
document.getElementById("q").addEventListener("keydown",e=>{if(e.key!=="Enter")return;const q=e.target.value.trim().toLowerCase();
  cy.nodes().removeClass("dim");if(!q)return;const hit=cy.nodes().filter(n=>n.id().toLowerCase().includes(q));
  if(hit.length){cy.nodes().not(hit).addClass("dim");cy.animate({center:{eles:hit},zoom:1.3},{duration:300});selNode(hit[0]);}});

function selNode(n){cy.nodes().removeClass("sel");n.addClass("sel");const d=n.data();
  const out=cy.edges(`[source="${d.id}"]`).map(e=>[e.data("tipo"),e.data("target"),"→"]);
  const inc=cy.edges(`[target="${d.id}"]`).map(e=>[e.data("tipo"),e.data("source"),"←"]);
  const rel=(arr)=>arr.sort((a,b)=>(a[0]==="referencia")-(b[0]==="referencia")||a[0].localeCompare(b[0]))
     .map(([t,o,dir])=>`<div class="rel"><span class="pill" style="background:${(ECOL[t]||"#9aa3ab")}22;color:${ECOL[t]||"#55606a"}">${t}</span> ${dir} <b>${o}</b></div>`).join("");
  document.getElementById("side").innerHTML=
    `<h2>${d.id} ${d.inforce==="false"?'<span class="warn">· no en vigor</span>':''}</h2>`+
    `<div class="t">${d.tipo}</div><dl>`+
    `<dt>Título</dt><dd>${d.label||"—"}</dd>`+
    `<dt>Fuente / ELI</dt><dd>${d.prov||"—"}</dd>`+
    `<dt>Ficha</dt><dd><code>${d.ruta.charAt(0)==="("?d.ruta:"10-normas/"+d.ruta}</code></dd></dl>`+
    `<dt style="margin-top:12px;font-size:12px;color:var(--muted)">Relaciones salientes</dt>${rel(out)||'<small class="hint">—</small>'}`+
    `<dt style="margin-top:10px;font-size:12px;color:var(--muted)">Relaciones entrantes</dt>${rel(inc)||'<small class="hint">—</small>'}`;}
cy.on("tap","node",ev=>selNode(ev.target));
cy.on("tap",ev=>{if(ev.target===cy)cy.nodes().removeClass("dim sel");});
</script></body></html>
"""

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

# explorador visual autocontenido (se abre en el navegador, sin servidor)
cy_nodes = [{"data": {"id": r[0], "disp": r[0], "tipo": r[1], "inforce": r[2],
                      "prov": r[3], "ruta": r[4], "label": r[5]}} for r in node_rows]
cy_edges = [{"data": {"id": f"e{i}", "source": r[0], "target": r[2], "tipo": r[1]}}
            for i, r in enumerate(edge_rows)]
k = len(cy_edges)
for r in req_rows:                         # [ficha, clausula, en_vigor, anulado_por, enunciado]
    rid = f"{r[0]}__{r[1]}"
    cy_nodes.append({"data": {"id": rid, "disp": r[1], "tipo": "Requisito", "inforce": r[2],
                              "prov": r[0], "ruta": f"(requisito de {r[0]})", "label": r[4]}})
    cy_edges.append({"data": {"id": f"e{k}", "source": r[0], "target": rid, "tipo": "tieneRequisito"}}); k += 1
    if r[3]:
        cy_edges.append({"data": {"id": f"e{k}", "source": rid, "target": r[3], "tipo": "anulado-por"}}); k += 1
for c in conf_rows:                        # [despliegue, estado, requisito, nota]
    cy_edges.append({"data": {"id": f"e{k}", "source": c[0], "target": c[2], "tipo": c[1]}}); k += 1
html = EXPLORER_HTML.replace("@@NODES@@", json.dumps(cy_nodes, ensure_ascii=False)) \
                    .replace("@@EDGES@@", json.dumps(cy_edges, ensure_ascii=False))
with io.open(os.path.join(OUT_DIR, "explorer.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Grafo emitido en graph/:")
print(f"  eudi-kg.ttl: {len(g)} tripletas")
print(f"  nodes.tsv: {len(node_rows)}  |  edges.tsv: {len(edge_rows)}  |  "
      f"requisitos.tsv: {len(req_rows)}  |  conformidad.tsv: {len(conf_rows)}")
print(f"  explorer.html: abre graph/explorer.html en el navegador")

#!/usr/bin/env python3
"""Puertas y políticas — evalúa el contexto recuperado ANTES de emitir una respuesta.

Es la Fase 2 del brain: formaliza las reglas del agente (evidencia, validez, autoridad, confianza,
coste) en un veredicto auditable. Compone sobre graphrag: recupera el paquete de contexto y lo pasa
por las puertas declaradas en politicas/politicas.json.

Sin dependencias (solo stdlib). No decide por el agente: produce un veredicto + etiquetas obligatorias
que el agente debe incluir, marcar o, si se rechaza, respetar (no responder de memoria).

Uso:
  python3 _tooling/politicas.py "pre-auth code grant conformidad"
  python3 _tooling/politicas.py "zkp bbs" --json
  python3 _tooling/politicas.py "jades" --k 5 --hops 1
"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
POL = os.path.join(ROOT, "politicas", "politicas.json")

from graphrag import retrieve  # misma carpeta; stdlib


def load_policy():
    if not os.path.exists(POL):
        sys.exit("Falta politicas/politicas.json")
    with open(POL, encoding="utf-8") as f:
        return json.load(f)


def tier_de(seed, mandatado, pol):
    """Deriva el nivel de autoridad de una semilla. Orden: exploratorio > borrador > vinculante > operativo > tecnico."""
    d = pol["derivacion_autoridad"]
    nid = seed["id"]
    nt = seed.get("node_type", "")
    prov = (seed.get("fuente") or "").lower()
    if nid in d["exploratorio_ids"]:
        return "exploratorio"
    if any(m in prov for m in d["borrador_marcadores"]):
        return "borrador"
    if nt == "InstrumentoLegal" and any(m in prov for m in d["vinculante_marcadores"]):
        return "vinculante"
    if any(m in prov for m in d["operativo_marcadores"]):
        return "operativo"
    # estándar técnico: mandado o no
    return "tecnico-mandado" if nid in mandatado else "tecnico"


def evaluar(query, hops=1, k=5):
    """Recupera y evalúa (camino directo)."""
    pol = load_policy()
    pkg = retrieve(query, hops=hops, k=k)
    return evaluar_paquete(pkg, k=k, hops=hops, pol=pol)


def evaluar_paquete(pkg, k=5, hops=1, pol=None):
    """Evalúa un paquete de contexto YA recuperado. Lo usa contexto.py para no recuperar dos veces."""
    if pol is None:
        pol = load_policy()
    query = pkg.get("query", "")
    puertas = pol["puertas"]

    # qué nodos tienen arista entrante mandatado-por (o saliente mandata) -> respaldo de mandato
    mandatado = set()
    for rel in pkg["relations"]:
        for t in rel["typed"]:
            if t["tipo"] in ("mandatado-por", "mandata"):
                mandatado.add(rel["id"])

    # --- PUERTA evidencia ---
    if pkg["empty"]:
        return {"query": query, "veredicto": "RECHAZAR", "confianza": "n/a",
                "puertas": {"evidencia": {"estado": "FALLA",
                             "detalle": puertas["evidencia"]["mensaje"]}},
                "etiquetas": [puertas["evidencia"]["mensaje"]],
                "paquete": pkg}

    # autoridad por semilla
    tiers = []
    seeds_tier = []
    for s in pkg["seeds"]:
        tr = tier_de(s, mandatado, pol)
        tiers.append(tr)
        seeds_tier.append({"id": s["id"], "tier": tr, "fuente": s["fuente"]})
    tset = set(tiers)

    resultado = {}
    etiquetas = []

    # evidencia OK
    resultado["evidencia"] = {"estado": "OK", "detalle": f"{len(pkg['seeds'])} semillas"}

    # --- PUERTA validez ---
    anulados = [r for r in pkg["requisitos"] if not r["en_vigor"]]
    if anulados:
        det = "; ".join(f"{r['ficha']}·{r['clausula']} anulado_por {r['anulado_por']}" for r in anulados)
        resultado["validez"] = {"estado": "MARCA", "detalle": det}
        etiquetas.append(f"⚠ Validez: hay requisitos anulados en el contexto — no los presentes como "
                         f"vigentes ({det}).")
    else:
        resultado["validez"] = {"estado": "OK", "detalle": "sin requisitos anulados en el contexto"}

    # --- PUERTA autoridad ---
    solo_borrador = tset <= {"borrador", "exploratorio"}
    fuertes = tset & {"vinculante", "tecnico-mandado"}
    if solo_borrador:
        resultado["autoridad"] = {"estado": "MARCA", "tiers": sorted(tset),
                                  "detalle": "el contexto es solo borrador/exploratorio"}
        etiquetas.append("⚠ Autoridad: respuesta basada solo en borrador/exploratorio — márcala como "
                         "no comprometida y avisa de que puede cambiar.")
    else:
        resultado["autoridad"] = {"estado": "OK", "tiers": sorted(tset),
                                  "detalle": "mezcla de niveles; cita el acto que mandata para exigibilidad"}
    if ("tecnico" in tset) and not fuertes:
        etiquetas.append("⚠ Autoridad: hay estándar técnico sin mandato conocido (sin arista "
                         "mandatado-por) — no afirmes exigibilidad legal por sí solo.")

    # --- PUERTA confianza (derivada) ---
    if fuertes and not anulados and not solo_borrador:
        confianza = "ALTA"
    elif solo_borrador or anulados:
        confianza = "BAJA"
    else:
        confianza = "MEDIA"
    resultado["confianza"] = {"estado": confianza,
                              "detalle": f"tiers={sorted(tset)}; anulados={len(anulados)}"}

    # --- PUERTA coste ---
    c = puertas["coste"]
    excede = k > c["max_k"] or hops > c["max_hops"]
    resultado["coste"] = {"estado": "MARCA" if excede else "OK",
                          "detalle": f"k={k}/{c['max_k']}, hops={hops}/{c['max_hops']}" +
                                     ("  → recorta y avisa" if excede else "")}
    if excede:
        etiquetas.append(f"⚠ Coste: amplitud {k}/{hops} excede el tope ({c['max_k']}/{c['max_hops']}).")

    # recordatorio de verificación humana
    etiquetas.append("ℹ No es asesoría legal: para obligaciones concretas, verificación humana + "
                     "artículo/anexo oficial.")

    veredicto = "OK" if all(p.get("estado") in ("OK", confianza) for p in resultado.values()) else "OK_CON_MARCAS"

    return {"query": query, "veredicto": veredicto, "confianza": confianza,
            "autoridad_por_semilla": seeds_tier, "puertas": resultado,
            "etiquetas": etiquetas, "paquete": pkg}


def print_markdown(v):
    print(f"# Puertas — consulta: {v['query']!r}\n")
    print(f"**Veredicto: {v['veredicto']}**  ·  Confianza: **{v['confianza']}**\n")
    if v["veredicto"] == "RECHAZAR":
        print(v["puertas"]["evidencia"]["detalle"])
        return
    print("## Puertas")
    for nombre, p in v["puertas"].items():
        extra = f" · tiers={p['tiers']}" if "tiers" in p else ""
        print(f"- **{nombre}**: {p['estado']} — {p['detalle']}{extra}")
    print("\n## Autoridad por semilla")
    for s in v["autoridad_por_semilla"]:
        print(f"- {s['id']}  →  **{s['tier']}**  ({s['fuente']})")
    print("\n## Etiquetas a incluir en la respuesta")
    for e in v["etiquetas"]:
        print(f"- {e}")
    print(f"\n(Contexto: {len(v['paquete']['seeds'])} semillas, "
          f"{v['paquete']['reached_nodes']} nodos alcanzados. Detalle con graphrag.py --json.)")


def main():
    args = sys.argv[1:]
    hops, k, as_json, qp = 1, 5, False, []
    i = 0
    while i < len(args):
        if args[i] == "--hops": hops = int(args[i + 1]); i += 2
        elif args[i] == "--k": k = int(args[i + 1]); i += 2
        elif args[i] == "--json": as_json = True; i += 1
        else: qp.append(args[i]); i += 1
    query = " ".join(qp).strip()
    if not query:
        sys.exit('Uso: python3 _tooling/politicas.py "tu consulta" [--hops N] [--k N] [--json]')
    v = evaluar(query, hops=hops, k=k)
    if as_json:
        json.dump(v, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        print_markdown(v)


if __name__ == "__main__":
    main()

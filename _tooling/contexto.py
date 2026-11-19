#!/usr/bin/env python3
"""Context Engine (Fase 3) — ensambla contexto gobernado por SITUACIÓN.

Compone Fase 1 (graphrag.retrieve) + Fase 2 (politicas.evaluar_paquete) y añade lo nuevo de Fase 3:
  - situación: intención + rol + paso (nodo Proceso/CasoDeUso) + dominio + restricciones;
  - enrutado de intención por reglas (elige k/hops y, en validación, encadena validar-artefacto);
  - filtrado por rol (exposición: qué ruta/node_type puede ver cada rol);
  - medidor de coste (proxy de recuperación + estimación de tokens) contra el presupuesto declarado;
  - caché local ("optimiza, no define"): key = hash(situación) + versión del corpus; se invalida al
    cambiar el corpus (hash de nodes/edges/requisitos.tsv).

Salida: el **Context Product** empaquetado (JSON) — contexto citado, sellado por las puertas,
presupuestado, listo para que un consumidor decida.

Orquestador transporte-agnóstico (librería + CLI + JSON), sin dependencias (stdlib). El servicio HTTP
que lo exponga es Fase 4; aquí vive el núcleo reutilizable. Ver 20-decisiones/adr-008-context-engine.md.

Uso:
  python3 _tooling/contexto.py "pre-auth grant conformidad"
  python3 _tooling/contexto.py "zkp bbs privacidad" --rol copiloto-ciudadano --json
  python3 _tooling/contexto.py --situacion '{"intencion":"jades firma","rol":"validador","dominio":"firma"}' --json
"""
import os, sys, json, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
G = os.path.join(ROOT, "graph")
BASE = os.path.join(ROOT, "10-normas")
CACHE = os.path.join(ROOT, ".cache", "contexto")

from graphrag import retrieve
from politicas import load_policy, evaluar_paquete

# --- enrutado de intención (reglas; sin LLM) ---
INTENT_RULES = [
    ("validacion", ["valida", "checklist", "conforme", "config", "jwt", "mdoc", "sd-jwt", "x5c",
                    "certificado", "verifier", "issuer", "cadena"]),
    ("validez",    ["anulad", "en vigor", "vigente", "deroga", "sigue valiendo", "ha cambiado", "válid"]),
    ("relacion",   ["mandata", "perfila", " usa ", "relacion", "relación", "qué acto", "que acto", "mandatado"]),
    ("procedencia", ["fuente", "versión", "version", " eli", "procedencia", "de dónde", "de donde"]),
]
PARAMS = {  # (k, hops) por intención
    "validacion": (6, 1), "validez": (5, 1), "relacion": (5, 2),
    "procedencia": (5, 1), "general": (5, 1),
}


def enrutar_intencion(texto):
    low = " " + texto.lower() + " "
    for nombre, kws in INTENT_RULES:
        if any(kw in low for kw in kws):
            return nombre
    return "general"


def corpus_version():
    h = hashlib.sha256()
    for name in ("nodes.tsv", "edges.tsv", "requisitos.tsv"):
        p = os.path.join(G, name)
        if os.path.exists(p):
            with open(p, "rb") as f:
                h.update(f.read())
    return h.hexdigest()[:16]


def filtrar_por_rol(pkg, rol, pol):
    """Quita de las semillas lo que el rol no debe ver (exposición). Devuelve (pkg_filtrado, ocultadas)."""
    exp = pol.get("exposicion", {})
    regla = exp.get(rol, exp.get("_default", {}))
    deny_prefijos = regla.get("deny_rutas", [])
    deny_tipos = regla.get("deny_node_types", [])
    if not (deny_prefijos or deny_tipos):
        return pkg, []
    ocultadas, seeds2 = [], []
    for s in pkg["seeds"]:
        ruta = s.get("ruta", "")
        if any(ruta.startswith(p) for p in deny_prefijos) or s.get("node_type") in deny_tipos:
            ocultadas.append(s["id"])
        else:
            seeds2.append(s)
    if not ocultadas:
        return pkg, []
    keep = {s["id"] for s in seeds2}
    pkg = dict(pkg)
    pkg["seeds"] = seeds2
    pkg["relations"] = [r for r in pkg["relations"] if r["id"] in keep]
    pkg["citar"] = [c for c in pkg["citar"] if c["id"] in keep]
    pkg["empty"] = not seeds2
    return pkg, ocultadas


def estimar_tokens(pkg):
    """Proxy de coste: tamaño de las fichas semilla + paquete serializado, ~4 chars/token."""
    chars = len(json.dumps(pkg, ensure_ascii=False))
    for s in pkg["seeds"]:
        ruta = s.get("ruta", "")
        fp = os.path.normpath(os.path.join(BASE, ruta)) if ruta else ""
        if fp and os.path.exists(fp):
            chars += os.path.getsize(fp)
    return chars // 4


def presupuesto_de(dominio, rol, pol):
    """Tope aplicable; más específico gana: por_dominio > por_rol > default."""
    pr = pol.get("presupuesto", {})
    cap = dict(pr.get("default", {}))
    if rol and rol in pr.get("por_rol", {}):
        cap.update(pr["por_rol"][rol])
    if dominio and dominio in pr.get("por_dominio", {}):
        cap.update(pr["por_dominio"][dominio])
    return cap


def _recortar(pkg):
    """Quita la semilla más débil (última del ranking) y sincroniza relaciones/citas."""
    pkg["seeds"].pop()
    keep = {s["id"] for s in pkg["seeds"]}
    pkg["relations"] = [r for r in pkg["relations"] if r["id"] in keep]
    pkg["citar"] = [c for c in pkg["citar"] if c["id"] in keep]


def ensamblar(situacion, usar_cache=True):
    pol = load_policy()
    intencion_txt = situacion["intencion"]
    rol = situacion.get("rol", "desarrollador")
    dominio = situacion.get("dominio")
    paso = situacion.get("paso")

    # --- CACHÉ: key = hash(situación) + versión del corpus ("optimiza, no define") ---
    cv = corpus_version()
    raw = json.dumps(situacion, sort_keys=True, ensure_ascii=False) + "|" + cv
    key = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:24]
    cpath = os.path.join(CACHE, key + ".json")
    if usar_cache and os.path.exists(cpath):
        try:
            with open(cpath, encoding="utf-8") as f:
                prod = json.load(f)
            if prod.get("cache", {}).get("version_corpus") == cv:
                prod["cache"]["hit"] = True
                return prod
        except Exception:
            pass

    # --- ENRUTADO: intención → parámetros; el paso sesga la consulta ---
    intencion = enrutar_intencion(intencion_txt)
    k, hops = PARAMS[intencion]
    consulta = intencion_txt + (f" {paso}" if paso else "")

    # --- COMPOSICIÓN: recuperar → filtrar por rol → puertas ---
    pkg = retrieve(consulta, hops=hops, k=k)
    pkg, ocultadas = filtrar_por_rol(pkg, rol, pol)
    veredicto = evaluar_paquete(pkg, k=k, hops=hops, pol=pol)

    # --- MEDIDOR: presupuesto en tokens; recorta hasta entrar ---
    cap = presupuesto_de(dominio, rol, pol)
    tope = cap.get("max_tokens")
    max_fichas = cap.get("max_fichas")
    est = estimar_tokens(pkg)
    recortado = False
    while pkg["seeds"] and len(pkg["seeds"]) > 1 and (
            (tope and est > tope) or (max_fichas and len(pkg["seeds"]) > max_fichas)):
        _recortar(pkg)
        est = estimar_tokens(pkg)
        recortado = True
    if recortado:
        veredicto = evaluar_paquete(pkg, k=len(pkg["seeds"]), hops=hops, pol=pol)

    prod = {
        "situacion": situacion,
        "intencion_detectada": intencion,
        "parametros": {"k": k, "hops": hops},
        "contexto": {"seeds": pkg["seeds"], "relations": pkg["relations"],
                     "requisitos": pkg["requisitos"], "citar": pkg["citar"]},
        "puertas": {"veredicto": veredicto["veredicto"], "confianza": veredicto["confianza"],
                    "autoridad_por_semilla": veredicto.get("autoridad_por_semilla", []),
                    "etiquetas": veredicto["etiquetas"]},
        "exposicion": {"rol": rol, "semillas_ocultadas": ocultadas},
        "presupuesto": {"unidad": "tokens(aprox)", "estimado": est, "tope": tope,
                        "dentro": (tope is None or est <= tope), "recortado": recortado},
        "cache": {"hit": False, "version_corpus": cv, "key": key},
    }
    if usar_cache:
        try:
            os.makedirs(CACHE, exist_ok=True)
            with open(cpath, "w", encoding="utf-8") as f:
                json.dump(prod, f, ensure_ascii=False)
        except Exception:
            pass
    return prod


def print_markdown(p):
    pu = p["puertas"]
    print(f"# Context Product — {p['situacion'].get('intencion')!r}  (rol: {p['exposicion']['rol']})\n")
    print(f"**Intención detectada:** {p['intencion_detectada']}  ·  k={p['parametros']['k']} hops={p['parametros']['hops']}")
    print(f"**Puertas:** {pu['veredicto']}  ·  Confianza: **{pu['confianza']}**")
    pr = p["presupuesto"]
    print(f"**Presupuesto:** ~{pr['estimado']} tokens / tope {pr['tope']}  "
          f"({'dentro' if pr['dentro'] else 'EXCEDE'}{'; recortado' if pr['recortado'] else ''})")
    ca = p["cache"]
    print(f"**Caché:** {'HIT' if ca['hit'] else 'miss'}  ·  corpus {ca['version_corpus']}")
    if p["exposicion"]["semillas_ocultadas"]:
        print(f"**Ocultado por rol:** {', '.join(p['exposicion']['semillas_ocultadas'])}")
    print("\n## Contexto (citar)")
    for c in p["contexto"]["citar"]:
        print(f"- {c['id']}  →  {c['ruta']}  |  {c['fuente']}")
    if pu["veredicto"] != "RECHAZAR":
        print("\n## Etiquetas obligatorias")
        for e in pu["etiquetas"]:
            print(f"- {e}")
    else:
        print("\n" + pu["etiquetas"][0])


def _parse(args):
    sit, rol, dominio, paso, as_json, cache, qp = None, None, None, None, False, True, []
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--situacion": sit = json.loads(args[i + 1]); i += 2
        elif a == "--rol": rol = args[i + 1]; i += 2
        elif a == "--dominio": dominio = args[i + 1]; i += 2
        elif a == "--paso": paso = args[i + 1]; i += 2
        elif a == "--json": as_json = True; i += 1
        elif a == "--no-cache": cache = False; i += 1
        else: qp.append(a); i += 1
    if sit is None:
        sit = {"intencion": " ".join(qp).strip()}
    if rol: sit["rol"] = rol
    if dominio: sit["dominio"] = dominio
    if paso: sit["paso"] = paso
    return sit, as_json, cache


def main():
    sit, as_json, cache = _parse(sys.argv[1:])
    if not sit.get("intencion"):
        sys.exit('Uso: python3 _tooling/contexto.py "tu consulta" [--rol R] [--dominio D] [--paso ID] [--json] [--no-cache]')
    prod = ensamblar(sit, usar_cache=cache)
    if as_json:
        json.dump(prod, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        print_markdown(prod)


if __name__ == "__main__":
    main()

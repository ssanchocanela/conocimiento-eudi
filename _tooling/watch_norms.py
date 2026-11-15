#!/usr/bin/env python3
"""Watcher de cambios normativos (automatismo #2, ver 20-decisiones/).

DETECTA y LISTA qué fichas podrían estar desactualizadas respecto a la fuente. NO toca nada:
no edita fichas ni abre PRs; su salida es una lista de revisión para un humano.

- IETF (automático): consulta el datatracker API y marca RFCs obsoletos y drafts con revisión
  más nueva o ya publicados como RFC.
- EUR-Lex (manual): da la URL ELI de cada acto para comprobar corrigenda / versión consolidada
  (EUR-Lex no es consultable de forma fiable por script: responde 202 async).
- ETSI / ISO / OpenID (manual): da nuestro número+versión y una URL de búsqueda para comprobar.

Uso:  python3 _tooling/watch_norms.py            (comprueba IETF online + checklist manual)
      python3 _tooling/watch_norms.py --offline  (solo checklist; sin red)
      python3 _tooling/watch_norms.py --json      (salida JSON para integrarlo en CI)
Requiere: PyYAML (pip install pyyaml). Sin más dependencias (urllib stdlib).
"""
import os, re, io, glob, sys, json, ssl, argparse, urllib.request, urllib.parse

try:
    import yaml
except ImportError:
    sys.exit("Falta PyYAML: pip install pyyaml")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.path.join(ROOT, "10-normas")
DT = "https://datatracker.ietf.org/api/v1/doc/"
_CTX = ssl.create_default_context()

def frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    return yaml.safe_load(text[3:end]) if end != -1 else None

def api(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "eudi-norm-watcher/1.0"})
        with urllib.request.urlopen(req, timeout=15, context=_CTX) as r:
            return json.loads(r.read())
    except Exception:
        return None

def ietf_rfc(n, offline):
    if offline:
        return ("❓", f"RFC {n}: comprobar manual (offline)")
    j = api(DT + "relateddocument/?format=json&relationship__slug=obs&target__name=rfc" + n)
    if j is None:
        return ("❓", f"RFC {n}: datatracker no accesible")
    objs = j.get("objects", [])
    if objs:
        src = ", ".join(o.get("source", "").rstrip("/").split("/")[-1] for o in objs)
        return ("⚠", f"RFC {n} OBSOLETO por {src} → revisar")
    return ("✅", f"RFC {n} vigente (no obsoleto)")

def ietf_draft(name, our_rev, offline):
    if offline:
        return ("❓", f"{name}: comprobar manual (offline)")
    j = api(DT + "document/" + name + "/?format=json")
    if j is None:
        return ("❓", f"{name}: datatracker no accesible")
    if j.get("rfc"):
        return ("⚠", f"{name} ya PUBLICADO como RFC {j['rfc']} → revisar")
    latest = j.get("rev")
    if latest and our_rev and latest.isdigit() and our_rev.isdigit() and int(latest) > int(our_rev):
        return ("⚠", f"{name}: último rev -{latest} (tenemos -{our_rev}) → revisar")
    if latest:
        return ("✅", f"{name} rev -{latest} (al día)")
    return ("❓", f"{name}: sin revisión en datatracker")

def classify_and_check(fichas, instr_eli, offline):
    ietf, eurlex, otros = [], [], []
    for fid, fm in fichas:
        prov = ""
        p = fm.get("provenance")
        if isinstance(p, dict):
            prov = str(p.get("instrumento", ""))
        ver = str(fm.get("version_norma", "")) or prov
        blob = f"{fid} {prov} {ver}".lower()
        nt = fm.get("node_type", "")

        # IETF: RFC SUJETO de la ficha (del slug) para no marcar predecesores citados en prosa;
        # si el slug no trae RFC, se cae a lo que haya en provenance/version.
        id_rfc = re.findall(r"rfc0*(\d{3,5})", fid.lower())
        rfcs = set(id_rfc) if id_rfc else set(re.findall(r"rfc\s*0*(\d{3,5})", blob))
        drafts = re.findall(r"(draft-[a-z0-9-]+?)-(\d{1,3})\b", blob)
        if rfcs or drafts:
            for n in sorted(rfcs):
                m, msg = ietf_rfc(n, offline); ietf.append((m, fid, msg))
            for name, rev in {(d[0], d[1]) for d in drafts}:
                m, msg = ietf_draft(name, rev, offline); ietf.append((m, fid, msg))
            continue

        # EUR-Lex: instrumentos legales
        if nt == "InstrumentoLegal" or fid.startswith("reg-"):
            eli = instr_eli.get(fid)
            url = ("https://eur-lex.europa.eu/" + eli) if eli and eli != "(por confirmar)" else "(ELI por confirmar)"
            eurlex.append(("❓", fid, f"comprobar corrigenda/consolidado → {url}"))
            continue

        # ETSI / ISO / OpenID
        src = "ETSI" if "etsi" in blob else "ISO" if "iso" in blob else "OpenID" if "openid" in blob else None
        if src:
            if src == "ETSI":
                m = re.search(r"((?:TS|EN|TR)\s*\d{3}\s*\d{3}(?:-\d+)*)", ver)
                desig = ("ETSI " + re.sub(r"\s+", " ", m.group(1))) if m else ver[:40]
            elif src == "ISO":
                m = re.search(r"(ISO/IEC(?:\s+TS)?\s+\d+(?:-\d+)*(?::\d{4})?)", ver)
                desig = m.group(1) if m else ver[:40]
            else:
                desig = ver[:40]
            q = urllib.parse.quote(desig)
            url = {"ETSI": "https://www.etsi.org/standards-search#search=" + q,
                   "ISO": "https://www.iso.org/search.html?q=" + q,
                   "OpenID": "https://openid.net/specs/"}[src]
            otros.append(("❓", fid, f"[{src}] tenemos «{ver}» → comprobar «{desig}» en {url}"))
    return ietf, eurlex, otros

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    fichas = []
    for pth in sorted(glob.glob(os.path.join(BASE, "**", "*.md"), recursive=True)):
        fm = frontmatter(io.open(pth, encoding="utf-8").read())
        if fm and "id" in fm and fm.get("node_type"):
            fichas.append((fm["id"], fm))
    # ELI de instrumentos desde el tracker
    instr_eli = {}
    tfm = frontmatter(io.open(os.path.join(BASE, "01-marco-legal/_tracker-eur-lex.md"), encoding="utf-8").read())
    for i in (tfm or {}).get("instrumentos", []) or []:
        instr_eli[i["id"]] = i.get("eli", "")
    # añade los instrumentos como "fichas" para la sección EUR-Lex
    for iid in instr_eli:
        if not any(f[0] == iid for f in fichas):
            fichas.append((iid, {"id": iid, "node_type": "InstrumentoLegal", "provenance": {}}))

    ietf, eurlex, otros = classify_and_check(fichas, instr_eli, args.offline)
    allitems = ietf + eurlex + otros
    warn = sum(1 for x in allitems if x[0] == "⚠")
    todo = sum(1 for x in allitems if x[0] == "❓")
    ok = sum(1 for x in allitems if x[0] == "✅")

    if args.json:
        print(json.dumps({"warn": warn, "todo": todo, "ok": ok,
                          "items": [{"estado": e, "ficha": f, "nota": n} for e, f, n in allitems]},
                         ensure_ascii=False, indent=1))
        return

    import datetime
    print(f"# Watcher de cambios normativos — {datetime.date.today().isoformat()}"
          + ("  [offline]" if args.offline else ""))
    for titulo, items in [("IETF (automático)", ietf), ("EUR-Lex (manual)", eurlex),
                          ("ETSI / ISO / OpenID (manual)", otros)]:
        print(f"\n## {titulo}")
        for estado, fid, nota in sorted(items, key=lambda x: (x[0] != "⚠", x[1])):
            print(f"  {estado} {fid}: {nota}")
        if not items:
            print("  (nada)")
    print(f"\nResumen: ⚠ {warn} con posible versión nueva · ❓ {todo} a comprobar manual · ✅ {ok} al día.")
    print("El watcher NO modifica nada: es una lista de revisión. Verifica y actualiza la ficha a mano.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Contador por tenant (Fase 4) — contabilidad y cuotas diarias del brain.

Vive en la **capa de servicio**, no en el motor: el Context Engine (`contexto.py`) sigue siendo
identidad-agnóstico. El servidor (`servidor_mcp.py`) comprueba la cuota del tenant ANTES de servir
y **registra** el uso DESPUÉS. Al exceder: veredicto `CUOTA_EXCEDIDA`, no se sirve contexto.

Libro append-only por tenant: `.cache/contador/<tenant>.jsonl` (gitignored). Una línea por llamada
servida: `{ts, dia, tenant, rol, situacion_hash, tokens_estimados, veredicto, recortado}`.

Cuotas declaradas en `politicas.json` (`cuotas`): `llamadas_dia` y/o `tokens_dia`, por_tenant > default.
Ventana = día natural UTC. Proxy de tokens (no euros). Solo stdlib.
Ver 20-decisiones/adr-009-servicio-identidad-proceso.md.
"""
import os, sys, json, hashlib, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE_DEFAULT = os.path.join(ROOT, ".cache", "contador")


def _hoy():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")


def _ahora():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _slug(tenant):
    """Nombre de fichero seguro para el tenant."""
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in (tenant or "local")) or "local"


def _ledger(tenant, base):
    return os.path.join(base or BASE_DEFAULT, _slug(tenant) + ".jsonl")


def cuota_de(tenant, pol):
    """Cuota aplicable al tenant; por_tenant > default. {} si no hay cuotas declaradas."""
    cu = pol.get("cuotas", {})
    cap = dict(cu.get("default", {}))
    if tenant and tenant in cu.get("por_tenant", {}):
        cap.update(cu["por_tenant"][tenant])
    return {k: v for k, v in cap.items() if not k.startswith("_")}


def uso_hoy(tenant, base=None, dia=None):
    """Suma {llamadas, tokens} del tenant para el día (UTC) a partir del libro."""
    dia = dia or _hoy()
    path = _ledger(tenant, base)
    llamadas, tokens = 0, 0
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                if r.get("dia") == dia:
                    llamadas += 1
                    tokens += int(r.get("tokens_estimados", 0))
    return {"llamadas": llamadas, "tokens": tokens}


def verificar(tenant, pol, base=None, dia=None):
    """¿Puede servirse una llamada más hoy? Rechaza si el uso ACUMULADO ya alcanza un tope.
    Devuelve {ok, motivo, uso, cuota}."""
    cuota = cuota_de(tenant, pol)
    uso = uso_hoy(tenant, base=base, dia=dia)
    if not cuota:
        return {"ok": True, "motivo": "sin cuota declarada", "uso": uso, "cuota": cuota}
    ld = cuota.get("llamadas_dia")
    td = cuota.get("tokens_dia")
    if ld is not None and uso["llamadas"] >= ld:
        return {"ok": False, "motivo": f"llamadas_dia alcanzado ({uso['llamadas']}/{ld})",
                "uso": uso, "cuota": cuota}
    if td is not None and uso["tokens"] >= td:
        return {"ok": False, "motivo": f"tokens_dia alcanzado ({uso['tokens']}/{td})",
                "uso": uso, "cuota": cuota}
    return {"ok": True, "motivo": "dentro de cuota", "uso": uso, "cuota": cuota}


def situacion_hash(situacion):
    raw = json.dumps(situacion, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def registrar(tenant, rol, situacion_hash, tokens_estimados, veredicto, recortado, base=None):
    """Anexa una línea al libro del tenant (llamada ya servida)."""
    path = _ledger(tenant, base)
    rec = {
        "ts": _ahora(), "dia": _hoy(), "tenant": tenant, "rol": rol,
        "situacion_hash": situacion_hash, "tokens_estimados": int(tokens_estimados),
        "veredicto": veredicto, "recortado": bool(recortado),
    }
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def main():
    """CLI de diagnóstico: uso/cuota de hoy de un tenant.
    Uso:  python3 _tooling/contador.py <tenant>
    """
    sys.path.insert(0, HERE)
    from politicas import load_policy
    tenant = sys.argv[1] if len(sys.argv) > 1 else "local"
    pol = load_policy()
    print(json.dumps({"tenant": tenant, "uso_hoy": uso_hoy(tenant),
                      "cuota": cuota_de(tenant, pol),
                      "verificar": verificar(tenant, pol)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

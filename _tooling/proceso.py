#!/usr/bin/env python3
"""Enganche a proceso (Fase 4) — contrato de service task + entrega por callback.

Contrato (agnóstico, sin motor BPMN): una **situación** de entrada
  {intencion, rol?, paso?, dominio?, callback_url?}
produce un **Context Product** (síncrono) y, si lleva `callback_url`, además se **entrega** ese mismo
producto por **POST** a esa URL (asíncrono). El cuerpo posteado es el producto síncrono **tal cual**:
`entregar()` no lo muta; el estado de entrega se traza a stderr, no se cuela en el producto.

Entrega **best-effort**: `urllib.request`, un intento, timeout corto, **sin reintentos ni cola** (eso
sería un broker). Solo `http`/`https`. Solo stdlib. Ver 20-decisiones/adr-009-servicio-identidad-proceso.md.

Uso:
  python3 _tooling/proceso.py --receptor [puerto]   # receptor de prueba: imprime lo que reciba (POST)
  python3 _tooling/proceso.py --demo <callback_url>  # ensambla una situación y la entrega a esa URL
"""
import os, sys, json, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

TIMEOUT_DEFAULT = 5.0
ESQUEMAS_OK = ("http://", "https://")


def _log(*a):
    print("[proceso]", *a, file=sys.stderr, flush=True)


def entregar(producto, callback_url, timeout=TIMEOUT_DEFAULT):
    """POST best-effort del Context Product (JSON) a callback_url. No muta `producto`, no lanza.

    Devuelve {entregado: bool, url, status?|error?}. Solo http/https; cualquier fallo de red o esquema
    se captura y se devuelve como no entregado (la entrega es best-effort, no bloquea la respuesta
    síncrona)."""
    if not callback_url:
        return {"entregado": False, "url": None, "error": "sin callback_url"}
    if not isinstance(callback_url, str) or not callback_url.lower().startswith(ESQUEMAS_OK):
        _log(f"callback rechazado (esquema no http/https): {callback_url!r}")
        return {"entregado": False, "url": callback_url, "error": "esquema no permitido (solo http/https)"}
    cuerpo = json.dumps(producto, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        callback_url, data=cuerpo, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8",
                 "User-Agent": "brain-eudi/proceso"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = getattr(resp, "status", None) or resp.getcode()
        _log(f"callback entregado → {callback_url} (HTTP {status})")
        return {"entregado": True, "url": callback_url, "status": status}
    except urllib.error.HTTPError as e:
        # el receptor respondió con error HTTP: la entrega llegó, pero no fue 2xx
        _log(f"callback {callback_url} respondió HTTP {e.code}")
        return {"entregado": False, "url": callback_url, "status": e.code, "error": f"HTTP {e.code}"}
    except Exception as e:
        _log(f"callback {callback_url} falló (best-effort, sin reintento): {e}")
        return {"entregado": False, "url": callback_url, "error": str(e)}


# --- Receptor de prueba (para golden #21 y pruebas manuales) ----------------------
def receptor(puerto=0):
    """Levanta un receptor HTTP mínimo que imprime cada POST recibido. Para pruebas, no producción.
    Con puerto=0 el SO asigna uno libre y se imprime. Ctrl-C para parar."""
    from http.server import BaseHTTPRequestHandler, HTTPServer

    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            cuerpo = self.rfile.read(n)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"ok":true}')
            print("=== callback recibido ===")
            try:
                print(json.dumps(json.loads(cuerpo), ensure_ascii=False, indent=2))
            except Exception:
                print(cuerpo.decode("utf-8", "replace"))
            print("=========================", flush=True)

        def log_message(self, *a):
            pass  # silencia el log por defecto de BaseHTTPRequestHandler

    srv = HTTPServer(("127.0.0.1", puerto), H)
    host, port = srv.server_address
    print(f"[proceso] receptor escuchando en http://{host}:{port}  (Ctrl-C para parar)", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()


def main():
    args = sys.argv[1:]
    if args and args[0] == "--receptor":
        puerto = int(args[1]) if len(args) > 1 else 0
        receptor(puerto)
        return
    if args and args[0] == "--demo" and len(args) > 1:
        from contexto import ensamblar
        prod = ensamblar({"intencion": "grants de emisión y su vigencia", "rol": "desarrollador"})
        estado = entregar(prod, args[1])
        print(json.dumps({"entrega": estado}, ensure_ascii=False, indent=2))
        return
    print(__doc__)


if __name__ == "__main__":
    main()

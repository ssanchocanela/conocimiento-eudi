#!/usr/bin/env python3
"""Servidor de red HTTP del brain (Fase 4b) — el mismo núcleo, con auth POR PETICIÓN.

A diferencia del MCP/stdio (Fase 4), que resuelve UN principal por lanzamiento, aquí **cada petición**
trae su credencial: multi-tenant real. El transporte es `http.server` (stdlib, sin framework); el
dispatch de tools se **reutiliza** de `servidor_mcp.handle()` (mismo contrato JSON-RPC, dos transportes).

Rutas:
  GET  /          — consola web del brain (`consola.html`) para navegar la capa gobernada.
  POST /rpc       — cuerpo = UN mensaje JSON-RPC 2.0. Requiere `Authorization: Bearer <token>`.
  GET  /salud     — sondeo de vida, SIN auth (no toca el corpus).

Auth: `Authorization: Bearer <token>` → `identidad.autenticar(token, "estatico")` → Principal. El
servidor lo fija en el `contextvar` de `servidor_mcp` SOLO durante la petición (fijar/soltar). Sin
cabecera o token inválido → **401 fail-closed**: no se sirve, no se revela qué falló. El token viaja
en cabecera, **nunca en la URL**. La cuota por tenant y la exposición por rol salen gratis (van por
`_servir_con_cuota` del motor con el principal de la petición).

Límites (ver ADR-010): `http.server` no es producción; sin TLS en el proceso (lo termina un proxy
inverso) → bind por defecto a 127.0.0.1. mTLS/EUDI siguen siendo costuras en `identidad.py`.

Uso:
  python3 _tooling/servidor_http.py                     # 127.0.0.1:8899
  BRAIN_HTTP_HOST=127.0.0.1 BRAIN_HTTP_PORT=9000 python3 _tooling/servidor_http.py
  python3 _tooling/servidor_http.py --selftest          # arranca, llama en-proceso y para
"""
import os, sys, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import servidor_mcp as mcp
from identidad import autenticar, cargar_consumidores, AutenticacionError

HOST_DEFAULT = os.environ.get("BRAIN_HTTP_HOST", "127.0.0.1")
PORT_DEFAULT = int(os.environ.get("BRAIN_HTTP_PORT", "8899"))
MAX_BODY = 1 << 20  # 1 MiB: cota del cuerpo para no dejar que una petición agote memoria.


def log(*a):
    print("[servidor_http]", *a, file=sys.stderr, flush=True)


class Handler(BaseHTTPRequestHandler):
    server_version = "brain-eudi-http/0.1"

    # --- utilidades de respuesta ---
    def _cors(self):
        # Dev local: permite abrir la consola desde file:// u otro origen. El servidor va en 127.0.0.1.
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")

    def _json(self, status, obj):
        cuerpo = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self._cors()
        self.end_headers()
        self.wfile.write(cuerpo)

    def _bytes(self, status, cuerpo, ctype):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(cuerpo)))
        self._cors()
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def _principal_de_cabecera(self):
        """Autentica la petición por `Authorization: Bearer`. Devuelve Principal o lanza
        AutenticacionError (fail-closed)."""
        auth = self.headers.get("Authorization", "")
        if not auth.lower().startswith("bearer "):
            raise AutenticacionError("falta Authorization: Bearer")
        token = auth[7:].strip()
        return autenticar(token, modo="estatico", consumidores=self.server.consumidores)

    def _leer_cuerpo(self):
        n = int(self.headers.get("Content-Length", 0))
        if n > MAX_BODY:
            return None
        return self.rfile.read(n) if n else b""

    # --- rutas ---
    def do_GET(self):
        ruta = self.path.split("?")[0]
        if ruta == "/salud":
            self._json(200, {"ok": True, "server": mcp.SERVER_INFO,
                             "protocol": mcp.PROTOCOL_VERSION, "transporte": "http"})
        elif ruta in ("/", "/consola.html"):
            html = os.path.join(HERE, "consola.html")
            if os.path.exists(html):
                with open(html, "rb") as f:
                    self._bytes(200, f.read(), "text/html; charset=utf-8")
            else:
                self._json(404, {"error": "consola.html no encontrada"})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self):
        if self.path.split("?")[0] != "/rpc":
            self._json(404, {"error": "ruta no encontrada"})
            return
        # 1) Auth POR PETICIÓN (fail-closed, antes de leer nada del corpus).
        try:
            principal = self._principal_de_cabecera()
        except AutenticacionError:
            # 401 genérico: no se revela si faltaba cabecera o el token era inválido.
            self._json(401, {"error": "no autorizado"})
            return
        # 2) Cuerpo JSON-RPC.
        raw = self._leer_cuerpo()
        if raw is None:
            self._json(413, {"error": "cuerpo demasiado grande"})
            return
        try:
            msg = json.loads(raw or b"{}")
        except Exception as e:
            self._json(400, mcp._error(None, -32700, f"JSON inválido: {e}"))
            return
        # 3) Delegar en el MISMO dispatch de tools que stdio, con el principal de ESTA petición.
        tok = mcp.fijar_principal(principal)
        try:
            resp = mcp.handle(msg)
        finally:
            mcp.soltar_principal(tok)  # estado por petición: siempre se suelta
        if resp is None:
            self.send_response(204)  # notificación JSON-RPC: sin cuerpo
            self.end_headers()
        else:
            self._json(200, resp)

    def log_message(self, fmt, *args):
        log(self.address_string(), fmt % args)


def construir_servidor(host=HOST_DEFAULT, port=PORT_DEFAULT):
    srv = ThreadingHTTPServer((host, port), Handler)
    # Cachea el mapa de consumidores una vez al arrancar (se pasa por petición a autenticar).
    srv.consumidores = cargar_consumidores()
    return srv


def serve(host=HOST_DEFAULT, port=PORT_DEFAULT):
    srv = construir_servidor(host, port)
    h, p = srv.server_address
    log(f"brain HTTP escuchando en http://{h}:{p}  ·  consola: http://{h}:{p}/  ·  POST /rpc (Bearer) · GET /salud")
    log("recordatorio: sin TLS en el proceso; expón tras un proxy inverso con TLS. Ctrl-C para parar.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()


# --- SELFTEST: arranca en un hilo, llama por HTTP real y para (criterio golden #23) ---
def selftest():
    import threading, urllib.request, urllib.error
    srv = construir_servidor(HOST_DEFAULT, 0)  # puerto 0 → el SO asigna uno libre
    host, port = srv.server_address
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://{host}:{port}"

    def rpc(token, msg):
        req = urllib.request.Request(base + "/rpc", data=json.dumps(msg).encode(),
                                     method="POST", headers={"Content-Type": "application/json"})
        if token:
            req.add_header("Authorization", "Bearer " + token)
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return r.status, json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            return e.code, None

    # salud sin auth
    with urllib.request.urlopen(base + "/salud", timeout=5) as r:
        print("GET /salud:", r.status, json.loads(r.read())["ok"])
    # sin token → 401
    print("POST /rpc sin token:", rpc(None, {"jsonrpc": "2.0", "id": 1, "method": "tools/list"})[0])
    # token inválido → 401
    print("POST /rpc token inválido:", rpc("no-existe", {"jsonrpc": "2.0", "id": 1, "method": "tools/list"})[0])
    # token válido → 200 + tools
    st, body = rpc("demo-dev-0000", {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    print("POST /rpc token válido tools/list:", st, "nº tools:", len(body["result"]["tools"]))
    # llamada real a ensamblar_contexto con el principal de la petición
    st, body = rpc("demo-dev-0000", {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                   "params": {"name": "ensamblar_contexto",
                              "arguments": {"intencion": "grants de emisión y su vigencia"}}})
    prod = body["result"]["structuredContent"]
    print("ensamblar_contexto:", st, "tenant:", prod.get("tenant"), "veredicto:", prod["puertas"]["veredicto"])
    srv.shutdown()


def main():
    if "--selftest" in sys.argv[1:]:
        selftest()
    else:
        serve()


if __name__ == "__main__":
    main()

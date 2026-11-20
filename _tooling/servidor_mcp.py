#!/usr/bin/env python3
"""Servidor MCP del brain (Fase 4, transporte) — expone el núcleo gobernado como herramientas MCP.

Envuelve el Context Engine (Fase 3) y sus componentes como tools sobre **JSON-RPC 2.0 por stdio**
(MCP: mensajes JSON delimitados por saltos de línea). Solo **stdlib**, sin dependencias.

Herramientas expuestas (los skills del brain):
  - ensamblar_contexto  → contexto.ensamblar(situación)  [punto de entrada; contiene recuperar + puertas]
  - recuperar_contexto  → graphrag.retrieve(query)        [solo recuperación citada]
  - aplicar_politicas   → politicas.evaluar(query)         [solo puertas → veredicto]
  - validar_artefacto   → ensambla el contexto NORMATIVO contra el que validar un artefacto;
                          el checklist ✅/❌/❓ lo produce el agente siguiendo el skill validar-artefacto
                          (no hay validador cripto embebido aquí: honesto, es la parte de contexto).

Identidad (costura de Fase 4): el servidor resuelve UN principal por **lanzamiento** (en stdio la
confianza es por lanzamiento, no por petición) desde variables de entorno BRAIN_TENANT / BRAIN_ROL.
Esta función `principal_actual()` es la costura que `identidad.py` (token/mTLS/EUDI) sustituirá; el
motor recibe el `rol` resuelto, nunca una credencial. El contador+cuotas por tenant (`contador.py`) y el
enganche a proceso por callback (`proceso.py`, arg `callback_url`) están cableados. El servidor de red
(HTTP, auth por petición) es Fase 4b. Ver 20-decisiones/adr-009-servicio-identidad-proceso.md.

Uso:
  python3 _tooling/servidor_mcp.py            # servidor MCP (lee JSON-RPC de stdin, responde en stdout)
  python3 _tooling/servidor_mcp.py --selftest # roundtrip local sin cliente MCP (criterio golden #19)
  BRAIN_ROL=copiloto-ciudadano python3 _tooling/servidor_mcp.py   # fija el rol del principal
"""
import os, sys, json, io, contextvars

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from contexto import ensamblar
from graphrag import retrieve
from politicas import evaluar, load_policy
from identidad import principal_desde_entorno, AutenticacionError
import contador
import proceso

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "brain-eudi", "version": "0.1.0"}


def log(*a):
    """Traza a stderr: stdout está reservado para el protocolo."""
    print("[servidor_mcp]", *a, file=sys.stderr, flush=True)


# --- IDENTIDAD (Fase 4 / 4b) ------------------------------------------------------
# Costura de dos regímenes de confianza sobre una sola resolución de identidad:
#  - stdio (Fase 4): principal POR LANZAMIENTO desde el entorno (ContextVar vacío).
#  - HTTP (Fase 4b): el servidor de red fija el principal POR PETICIÓN en este ContextVar.
_principal_ctx = contextvars.ContextVar("brain_principal", default=None)


def principal_actual():
    """Principal efectivo. Si el transporte fijó uno POR PETICIÓN (HTTP, `fijar_principal`), ese manda;
    si no, se resuelve POR LANZAMIENTO desde el entorno vía identidad.py (backend token + costuras
    mTLS/EUDI). Orden del entorno: BRAIN_TOKEN → BRAIN_TENANT/BRAIN_ROL → anónimo. El motor solo ve
    {tenant, rol}."""
    forzado = _principal_ctx.get()
    if forzado is not None:
        return forzado
    return principal_desde_entorno()


def fijar_principal(principal):
    """Fija el principal de la petición en curso (lo usa `servidor_http.py`). Devuelve el token de
    `contextvars` para resetearlo luego con `soltar_principal`. Estado POR PETICIÓN: fijar/resetear con
    disciplina para no filtrar identidad entre hilos."""
    return _principal_ctx.set(principal)


def soltar_principal(token):
    """Resetea el principal de la petición (par de `fijar_principal`)."""
    _principal_ctx.reset(token)


# --- DEFINICIÓN DE HERRAMIENTAS ---------------------------------------------------
TOOLS = [
    {
        "name": "ensamblar_contexto",
        "description": ("Punto de entrada del brain. Dada una situación (intención + rol + paso + "
                        "dominio), ensambla el Context Product gobernado: contexto citado, sellado "
                        "por las puertas, filtrado por rol y presupuestado. Contiene recuperar + puertas."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "intencion": {"type": "string", "description": "La pregunta o intención en lenguaje natural."},
                "rol": {"type": "string", "description": "Rol del consumidor (p. ej. desarrollador, validador, copiloto-ciudadano). Si se omite, se usa el del principal."},
                "dominio": {"type": "string", "description": "Dominio opcional para el presupuesto (p. ej. firma)."},
                "paso": {"type": "string", "description": "Id de nodo Proceso/CasoDeUso que sesga la consulta."},
                "callback_url": {"type": "string", "description": "Opcional (http/https): si se indica, además de la respuesta síncrona se hace POST best-effort del mismo Context Product a esa URL (enganche a proceso, sin reintentos)."},
                "usar_cache": {"type": "boolean", "description": "Usar la caché local (por defecto true)."},
            },
            "required": ["intencion"],
        },
    },
    {
        "name": "recuperar_contexto",
        "description": ("Solo recuperación: dada una consulta, trae el paquete de contexto (semillas + "
                        "relaciones + validez a nivel cláusula + bloque citar). Sin puertas."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "k": {"type": "integer", "description": "Nº de semillas (por defecto 5)."},
                "hops": {"type": "integer", "description": "Saltos de travesía (por defecto 1)."},
            },
            "required": ["query"],
        },
    },
    {
        "name": "aplicar_politicas",
        "description": ("Solo puertas: pasa el contexto de una consulta por las cinco puertas "
                        "(evidencia·validez·autoridad·confianza·coste) → veredicto + confianza + etiquetas."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "k": {"type": "integer"},
                "hops": {"type": "integer"},
            },
            "required": ["query"],
        },
    },
    {
        "name": "validar_artefacto",
        "description": ("Ensambla el contexto NORMATIVO contra el que validar un artefacto (JWT, mdoc, "
                        "SD-JWT VC, perfil de cert, config issuer/verifier). Devuelve el Context Product "
                        "con las fichas/cláusulas aplicables; el checklist ✅/❌/❓ lo compone el agente "
                        "siguiendo el skill validar-artefacto. No hay validación criptográfica embebida."),
        "inputSchema": {
            "type": "object",
            "properties": {
                "artefacto": {"type": "string", "description": "Descripción/volcado del artefacto a validar."},
                "dominio": {"type": "string"},
                "rol": {"type": "string"},
            },
            "required": ["artefacto"],
        },
    },
]
TOOLS_BY_NAME = {t["name"]: t for t in TOOLS}


# --- IMPLEMENTACIÓN DE HERRAMIENTAS ----------------------------------------------
def _rol_efectivo(arg_rol):
    """rol del argumento > rol del principal (por lanzamiento) > defecto del motor."""
    if arg_rol:
        return arg_rol
    return principal_actual().get("rol")


def _servir_con_cuota(sit, usar_cache=True):
    """Capa de servicio: cuota del tenant ANTES de servir, registro DESPUÉS. El motor no ve el tenant.
    Si se excede la cuota, devuelve un veredicto CUOTA_EXCEDIDA sin ensamblar contexto."""
    pol = load_policy()
    tenant = principal_actual().get("tenant", "local")
    chk = contador.verificar(tenant, pol)
    if not chk["ok"]:
        return {"veredicto": "CUOTA_EXCEDIDA", "tenant": tenant,
                "motivo": chk["motivo"], "uso": chk["uso"], "cuota": chk["cuota"]}
    prod = ensamblar(sit, usar_cache=usar_cache)
    contador.registrar(tenant, sit.get("rol"), contador.situacion_hash(sit),
                       prod["presupuesto"]["estimado"], prod["puertas"]["veredicto"],
                       prod["presupuesto"]["recortado"])
    prod["tenant"] = tenant
    return prod


def tool_ensamblar_contexto(args):
    sit = {"intencion": args["intencion"]}
    rol = _rol_efectivo(args.get("rol"))
    if rol:
        sit["rol"] = rol
    if args.get("dominio"):
        sit["dominio"] = args["dominio"]
    if args.get("paso"):
        sit["paso"] = args["paso"]
    prod = _servir_con_cuota(sit, usar_cache=args.get("usar_cache", True))
    # Enganche a proceso: POST best-effort del MISMO producto síncrono (sin mutarlo) si hay callback_url.
    # No se entrega si se excedió la cuota (no hay Context Product que entregar).
    cb = args.get("callback_url")
    if cb and prod.get("veredicto") != "CUOTA_EXCEDIDA":
        proceso.entregar(prod, cb)
    return prod


def tool_recuperar_contexto(args):
    return retrieve(args["query"], hops=args.get("hops", 1), k=args.get("k", 5))


def tool_aplicar_politicas(args):
    return evaluar(args["query"], hops=args.get("hops", 1), k=args.get("k", 5))


def tool_validar_artefacto(args):
    sit = {"intencion": "valida artefacto: " + args["artefacto"]}
    rol = _rol_efectivo(args.get("rol"))
    if rol:
        sit["rol"] = rol
    if args.get("dominio"):
        sit["dominio"] = args["dominio"]
    prod = _servir_con_cuota(sit, usar_cache=True)
    if prod.get("veredicto") != "CUOTA_EXCEDIDA":
        prod["nota"] = ("Contexto normativo para validar. El checklist ✅/❌/❓ lo compone el agente "
                        "con el skill validar-artefacto sobre este contexto; no hay validación cripto aquí.")
    return prod


TOOL_IMPL = {
    "ensamblar_contexto": tool_ensamblar_contexto,
    "recuperar_contexto": tool_recuperar_contexto,
    "aplicar_politicas": tool_aplicar_politicas,
    "validar_artefacto": tool_validar_artefacto,
}


# --- JSON-RPC 2.0 -----------------------------------------------------------------
def _result(id_, result):
    return {"jsonrpc": "2.0", "id": id_, "result": result}


def _error(id_, code, message):
    return {"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}}


def handle(msg):
    """Procesa un mensaje JSON-RPC. Devuelve la respuesta (dict) o None si es notificación."""
    method = msg.get("method")
    id_ = msg.get("id")
    is_request = "id" in msg

    if method == "initialize":
        return _result(id_, {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        })
    if method in ("notifications/initialized", "initialized"):
        return None  # notificación, sin respuesta
    if method == "ping":
        return _result(id_, {})
    if method == "tools/list":
        return _result(id_, {"tools": TOOLS})
    if method == "tools/call":
        params = msg.get("params", {})
        name = params.get("name")
        args = params.get("arguments", {}) or {}
        if name not in TOOL_IMPL:
            return _error(id_, -32602, f"herramienta desconocida: {name}")
        tool = TOOLS_BY_NAME[name]
        faltan = [r for r in tool["inputSchema"].get("required", []) if r not in args]
        if faltan:
            return _error(id_, -32602, f"faltan argumentos: {', '.join(faltan)}")
        try:
            data = TOOL_IMPL[name](args)
        except Exception as e:
            # error de herramienta: se reporta como resultado isError, no como error de protocolo
            return _result(id_, {
                "content": [{"type": "text", "text": f"error en {name}: {e}"}],
                "isError": True,
            })
        return _result(id_, {
            "content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}],
            "structuredContent": data,
            "isError": False,
        })

    if is_request:
        return _error(id_, -32601, f"método no soportado: {method}")
    return None  # notificación desconocida: se ignora


def serve(inp=None, outp=None):
    """Bucle MCP sobre stdio: lee mensajes JSON delimitados por línea y responde."""
    inp = inp or sys.stdin
    outp = outp or sys.stdout
    try:
        pr = principal_actual()
    except AutenticacionError as e:
        log(f"ERROR de identidad al arrancar (fail-closed): {e}")
        sys.exit(2)
    log(f"brain MCP listo · principal tenant={pr['tenant']} rol={pr['rol'] or '(defecto motor)'}")
    for line in inp:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception as e:
            outp.write(json.dumps(_error(None, -32700, f"JSON inválido: {e}")) + "\n")
            outp.flush()
            continue
        resp = handle(msg)
        if resp is not None:
            outp.write(json.dumps(resp, ensure_ascii=False) + "\n")
            outp.flush()


# --- SELFTEST (roundtrip sin cliente MCP; criterio golden #19) --------------------
def selftest():
    guion = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
         "params": {"name": "ensamblar_contexto",
                    "arguments": {"intencion": "grants de emisión y su vigencia", "rol": "desarrollador"}}},
    ]
    entrada = io.StringIO("\n".join(json.dumps(m) for m in guion) + "\n")
    salida = io.StringIO()
    serve(entrada, salida)
    print(salida.getvalue(), end="")


def main():
    if "--selftest" in sys.argv[1:]:
        selftest()
    else:
        serve()


if __name__ == "__main__":
    main()

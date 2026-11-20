#!/usr/bin/env python3
"""Identidad del consumidor (Fase 4) — resuelve una credencial a un Principal.

El motor del brain nunca ve credenciales: recibe un **Principal** ya resuelto y actúa según su rol
(exposición + presupuesto). Este módulo es la **costura de identidad**: hoy un backend `estatico`
(token → Principal vía `politicas/consumidores.json`), mañana `mtls` (CN del cert → tenant) o `eudi`
(presentación de credencial verificable + cadena de delegación). Cambiar de backend no toca el motor.

  Principal = {"tenant": str, "rol": str|None, "scopes": [str]}

Regímenes de confianza (ver ADR-009):
  - **por lanzamiento** (MCP/stdio): el servidor resuelve UN principal al arrancar desde el entorno
    (`principal_desde_entorno`). Quien lanza el servidor es de confianza.
  - **por petición** (HTTP, Fase 4b): cada llamada trae su credencial → `autenticar(cred, modo)`.

Solo stdlib. Ver 20-decisiones/adr-009-servicio-identidad-proceso.md.
"""
import os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
POL = os.path.join(ROOT, "politicas")

# Principal anónimo: tenant local, sin rol (el motor aplica su defecto: desarrollador).
# Es el principal de un lanzamiento local sin token, coherente con "confianza por lanzamiento".
ANONIMO = {"tenant": "local", "rol": None, "scopes": []}


class AutenticacionError(Exception):
    """Credencial inválida o backend de identidad no disponible."""


def cargar_consumidores(path=None):
    """Lee el mapa de tokens. Usa `politicas/consumidores.json`; si no existe, cae al `.sample`
    (conveniencia de desarrollo) avisando por stderr. Devuelve el dict completo."""
    if path is None:
        real = os.path.join(POL, "consumidores.json")
        sample = os.path.join(POL, "consumidores.sample.json")
        if os.path.exists(real):
            path = real
        elif os.path.exists(sample):
            print("[identidad] aviso: usando consumidores.sample.json (no hay consumidores.json real)",
                  file=sys.stderr, flush=True)
            path = sample
        else:
            return {"tokens": {}}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _normaliza(p):
    """Garantiza la forma {tenant, rol, scopes}."""
    return {
        "tenant": p.get("tenant", "local"),
        "rol": p.get("rol"),
        "scopes": list(p.get("scopes", [])),
    }


def autenticar(cred, modo="estatico", consumidores=None):
    """Resuelve una credencial a un Principal según el backend `modo`.

    - `estatico`: `cred` es un token; se busca en `consumidores["tokens"]`. Token desconocido o vacío
      → AutenticacionError (fail-closed: un token inválido NO se convierte en principal privilegiado).
    - `mtls`: COSTURA, no implementada (CN del certificado → tenant).
    - `eudi`: presentación **SD-JWT VC + cadena de mandato** → Principal (ADR-011, `eudi_vp.py`).
      Verificación real salvo la **firma**, que es un hook (por defecto no verificada, flag en el
      Principal). `cred` = dict {credencial, mandatos?}, su forma compacta base64url-JSON, o un SD-JWT VC.
    """
    if modo == "estatico":
        if not cred:
            raise AutenticacionError("token vacío")
        tokens = (consumidores or cargar_consumidores()).get("tokens", {})
        entrada = tokens.get(cred)
        if entrada is None:
            raise AutenticacionError("token desconocido")
        return _normaliza(entrada)
    if modo == "mtls":
        raise AutenticacionError("backend mTLS no implementado (costura Fase 4): CN del cert → tenant")
    if modo == "eudi":
        # Backend EUDI (ADR-011): presentación SD-JWT VC + cadena de mandato → Principal.
        # La verificación (formato, disclosures, validez, trust-list, mandato) es real en stdlib;
        # la FIRMA es un hook (por defecto no verificada, flag en el Principal). Ver eudi_vp.py.
        from eudi_vp import autenticar_eudi, VerificacionError
        try:
            # Devuelve el Principal íntegro (tenant/rol/scopes + firma_verificada/cadena/vct): no se
            # normaliza para no perder el flag de firma ni la cadena de mandato verificada.
            return autenticar_eudi(cred)
        except VerificacionError as e:
            raise AutenticacionError(f"presentación EUDI rechazada: {e}")
    raise AutenticacionError(f"modo de identidad desconocido: {modo}")


def principal_desde_entorno():
    """Resuelve el principal del lanzamiento (régimen stdio/por-lanzamiento). Orden:
      1. BRAIN_TOKEN  → autenticar(..., 'estatico')  (fail-closed si es inválido)
      2. BRAIN_TENANT / BRAIN_ROL → principal directo (conveniencia de desarrollo)
      3. anónimo (tenant=local, rol=None)
    """
    tok = os.environ.get("BRAIN_TOKEN")
    if tok:
        return autenticar(tok, modo="estatico")  # propaga AutenticacionError: arranque fail-closed
    tenant = os.environ.get("BRAIN_TENANT")
    rol = os.environ.get("BRAIN_ROL")
    if tenant or rol:
        return _normaliza({"tenant": tenant or "local", "rol": rol})
    return dict(ANONIMO)


def main():
    """CLI de diagnóstico: imprime el Principal resuelto desde el entorno, o autentica un token.
    Uso:  python3 _tooling/identidad.py [--token TOK] [--modo estatico|mtls|eudi]
    """
    args = sys.argv[1:]
    tok, modo = None, "estatico"
    i = 0
    while i < len(args):
        if args[i] == "--token":
            tok = args[i + 1]; i += 2
        elif args[i] == "--modo":
            modo = args[i + 1]; i += 2
        else:
            i += 1
    try:
        pr = autenticar(tok, modo=modo) if tok else principal_desde_entorno()
        print(json.dumps(pr, ensure_ascii=False))
    except AutenticacionError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()

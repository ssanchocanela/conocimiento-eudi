#!/usr/bin/env python3
"""Costura de identidad EUDI (ADR-011) — verifica una presentación SD-JWT VC → Principal.

El *dogfooding*: gobernar el brain con la propia wallet. El consumidor presenta una **credencial
SD-JWT VC** y, si actúa «en nombre de» otro, una **cadena de mandato**; este módulo la verifica y la
mapea a `Principal{tenant, rol, scopes}`. El motor del brain nunca ve la credencial, solo el Principal.

Qué es **real** (stdlib) y qué es **costura**:
  - REAL: parseo SD-JWT VC, anclaje de *disclosures* en `_sd`, ventana de validez, confianza del issuer
    (trust-list) y resolución de la **cadena de mandato** mandante→mandatario.
  - COSTURA: la verificación de **firma** (JWS ES256/EdDSA). Python stdlib no hace cripto EC y el repo es
    stdlib-puro. Es un **hook** (`registrar_verificador_firma`); por defecto NO verifica y marca
    `firma_verificada=False` con aviso ruidoso. Con `exigir_firma=True` → rechazo fail-closed.

No es OpenID4VP (sin request/nonce/device-binding), ni Trusted List ETSI real, ni revocación. Alineación
conceptual con TS 119 471/472 (mandante/mandatario/poderes), no perfil completo. Solo stdlib.
Ver 20-decisiones/adr-011-costura-identidad-eudi.md.
"""
import os, sys, json, time, base64, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
POL = os.path.join(ROOT, "politicas")

VCT_MANDATO = "eu.europa.ec.eudi.mandate.1"
TYP_OK = ("dc+sd-jwt", "vc+sd-jwt")
HOLGURA_S = 120  # tolerancia de reloj para iat/nbf/exp

# Hook de firma: fn(jwt_compacto, cabecera, payload, meta_issuer) -> bool. None = sin verificador.
_VERIFICADOR_FIRMA = None


class VerificacionError(Exception):
    """La presentación EUDI no supera una puerta de verificación (fail-closed)."""


def registrar_verificador_firma(fn):
    """Enchufa un verificador de firma JWS real (p. ej. sobre `cryptography`). `fn` devuelve bool."""
    global _VERIFICADOR_FIRMA
    _VERIFICADOR_FIRMA = fn


def _log(*a):
    print("[eudi_vp]", *a, file=sys.stderr, flush=True)


# --- base64url ---
def b64u_dec(s):
    if isinstance(s, str):
        s = s.encode("ascii")
    s += b"=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s)


def b64u_enc(b):
    if isinstance(b, str):
        b = b.encode("utf-8")
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _b64u_json(obj):
    return b64u_enc(json.dumps(obj, separators=(",", ":"), ensure_ascii=False))


def cargar_trust(path=None):
    """Lee la trust-list EUDI. Usa `politicas/trust_eudi.json`; si no existe, cae al `.sample` avisando."""
    if path is None:
        real = os.path.join(POL, "trust_eudi.json")
        sample = os.path.join(POL, "trust_eudi.sample.json")
        if os.path.exists(real):
            path = real
        elif os.path.exists(sample):
            _log("aviso: usando trust_eudi.sample.json (no hay trust_eudi.json real)")
            path = sample
        else:
            return {"issuers": {}, "vct_rol": {}, "poder_rol": {}}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# --- Parseo SD-JWT VC ---
def _parsear_sdjwt(sdjwt):
    """`<jwt>~<disclosure>~…~[<kb-jwt>]` → (cabecera, payload, disclosures_crudas, kb_jwt|None).
    Decodifica cabecera/payload; NO verifica firma aquí."""
    if not isinstance(sdjwt, str) or sdjwt.count(".") < 2:
        raise VerificacionError("no es un SD-JWT VC (faltan segmentos del JWT)")
    partes = sdjwt.split("~")
    jwt = partes[0]
    resto = partes[1:]
    kb = None
    if resto and resto[-1] == "":
        resto = resto[:-1]  # terminador ~ sin kb-jwt
    elif resto and ("." in resto[-1]):
        kb = resto[-1]      # el último con puntos es el kb-jwt
        resto = resto[:-1]
    disclosures = [d for d in resto if d]
    try:
        h_b64, p_b64, _sig = jwt.split(".")
        cabecera = json.loads(b64u_dec(h_b64))
        payload = json.loads(b64u_dec(p_b64))
    except Exception as e:
        raise VerificacionError(f"JWT ilegible: {e}")
    return cabecera, payload, disclosures, kb


def _sd_alg_hash(nombre):
    if nombre not in (None, "sha-256"):
        raise VerificacionError(f"_sd_alg no soportado: {nombre} (solo sha-256)")
    return lambda b: hashlib.sha256(b).digest()


def _reconstruir_claims(payload, disclosures):
    """Ancla cada disclosure en `payload._sd` por digest y devuelve {claims visibles + divulgados}.
    Un disclosure cuyo digest NO está en `_sd` → rechazo (no se cuela un claim no firmado)."""
    h = _sd_alg_hash(payload.get("_sd_alg"))
    sd_digests = set(payload.get("_sd", []))
    claims = {k: v for k, v in payload.items() if k not in ("_sd", "_sd_alg")}
    for d in disclosures:
        digest = b64u_enc(h(d.encode("ascii")))
        if digest not in sd_digests:
            raise VerificacionError("disclosure no anclada en _sd (claim no firmado)")
        try:
            arr = json.loads(b64u_dec(d))
        except Exception as e:
            raise VerificacionError(f"disclosure ilegible: {e}")
        if not isinstance(arr, list) or len(arr) != 3:
            raise VerificacionError("disclosure con forma inválida (se espera [salt, nombre, valor])")
        _salt, nombre, valor = arr
        claims[nombre] = valor
    return claims


def _verificar_temporal(claims, ahora=None):
    ahora = ahora if ahora is not None else int(time.time())
    nbf = claims.get("nbf")
    exp = claims.get("exp")
    iat = claims.get("iat")
    if iat is not None and iat > ahora + HOLGURA_S:
        raise VerificacionError("iat en el futuro")
    if nbf is not None and ahora + HOLGURA_S < nbf:
        raise VerificacionError("credencial aún no válida (nbf)")
    if exp is not None and ahora - HOLGURA_S > exp:
        raise VerificacionError("credencial caducada (exp)")


def _verificar_issuer(iss, trust):
    meta = trust.get("issuers", {}).get(iss)
    if meta is None:
        raise VerificacionError(f"issuer no confiable (no está en la trust-list): {iss}")
    return meta


def _verificar_firma(jwt_compacto, cabecera, payload, meta_issuer, exigir_firma):
    """Hook de firma. Devuelve True/False (verificada). Si se exige y no se verifica → VerificacionError."""
    if _VERIFICADOR_FIRMA is not None:
        ok = bool(_VERIFICADOR_FIRMA(jwt_compacto, cabecera, payload, meta_issuer))
        if not ok and exigir_firma:
            raise VerificacionError("firma inválida (verificador enchufado la rechaza)")
        return ok
    # Sin verificador: stdlib no hace EC. Costura.
    if exigir_firma:
        raise VerificacionError("firma NO verificable: no hay verificador enchufado y exigir_firma=True")
    _log("AVISO: firma NO verificada (costura stdlib). Principal.firma_verificada=False · NO apto para producción.")
    return False


def _verificar_credencial(sdjwt, trust, exigir_firma, ahora=None):
    """Un SD-JWT VC completo → (claims, firma_verificada, meta_issuer). Lanza VerificacionError al fallar."""
    cab, payload, disclosures, _kb = _parsear_sdjwt(sdjwt)
    if cab.get("typ") not in TYP_OK:
        raise VerificacionError(f"typ no es SD-JWT VC: {cab.get('typ')}")
    if not cab.get("alg"):
        raise VerificacionError("falta alg en la cabecera")
    claims = _reconstruir_claims(payload, disclosures)
    _verificar_temporal(claims, ahora=ahora)
    meta = _verificar_issuer(claims.get("iss"), trust)
    if claims.get("vct") and claims["vct"] not in (
            *trust.get("vct_rol", {}), VCT_MANDATO):
        # vct desconocido no es fatal para un mandato; para credencial principal avisamos pero no rompemos
        _log(f"aviso: vct sin mapeo de rol en la trust-list: {claims.get('vct')}")
    # La firma del issuer cubre SOLO el JWT (header.payload.sig), no las disclosures ni el kb-jwt.
    jwt_compacto = sdjwt.split("~")[0]
    firma_ok = _verificar_firma(jwt_compacto, cab, payload, meta, exigir_firma)
    return claims, firma_ok, meta


# --- Cadena de mandato (TS 119 471/472, modelo mandatado-por) ---
def _resolver_cadena(titular_sub, mandatos_claims):
    """Encadena mandante→mandatario contigua desde `titular_sub`. Cada mandato:
      {mandante:{id,..}, mandatario:{id,..}, poderes:[...]}  (en claims del SD-JWT VC de mandato).
    Devuelve (raiz_id, poderes_cercanos, cadena[list]). Lanza si no es contigua."""
    por_mandatario = {}
    for mc in mandatos_claims:
        mi = (mc.get("mandatario") or {}).get("id")
        if mi is None:
            raise VerificacionError("mandato sin mandatario.id")
        por_mandatario[mi] = mc
    cadena = []
    actual = titular_sub
    poderes_cercanos = None
    vistos = set()
    while actual in por_mandatario:
        if actual in vistos:
            raise VerificacionError("ciclo en la cadena de mandato")
        vistos.add(actual)
        mc = por_mandatario[actual]
        mandante_id = (mc.get("mandante") or {}).get("id")
        if not mandante_id:
            raise VerificacionError("mandato sin mandante.id")
        cadena.append({"mandante": mandante_id, "mandatario": actual,
                       "poderes": list(mc.get("poderes", []))})
        if poderes_cercanos is None:
            poderes_cercanos = list(mc.get("poderes", []))
        actual = mandante_id
    if mandatos_claims and not cadena:
        raise VerificacionError("hay mandatos pero ninguno está otorgado al titular (cadena rota)")
    raiz = actual  # el último mandante sin mandato por encima = la entidad representada
    return raiz, (poderes_cercanos or []), cadena


def _slug(s):
    return "".join(c if c.isalnum() or c in "-_." else "-" for c in (s or "")).strip("-") or "local"


def _mapear_principal(cred_claims, raiz, poderes, cadena, trust, firma_ok):
    """Claims verificados + cadena → Principal{tenant, rol, scopes, firma_verificada, cadena, vct}."""
    vct_rol = trust.get("vct_rol", {})
    poder_rol = trust.get("poder_rol", {})
    rol = None
    for p in poderes:                       # poder del mandato más cercano manda
        if p in poder_rol:
            rol = poder_rol[p]; break
    if rol is None:
        rol = vct_rol.get(cred_claims.get("vct"))
    if cadena:
        tenant = _slug(raiz)                # entidad representada = raíz de la cadena
    else:
        org = cred_claims.get("tenant") or cred_claims.get("organizacion") or cred_claims.get("sub")
        tenant = _slug(org)
    return {
        "tenant": tenant,
        "rol": rol,
        "scopes": list(poderes),
        "firma_verificada": bool(firma_ok),
        "cadena": cadena,
        "vct": cred_claims.get("vct"),
    }


def _normaliza_presentacion(cred):
    """Acepta dict {credencial, mandatos?}, su forma compacta base64url-JSON, o un único SD-JWT VC."""
    if isinstance(cred, dict):
        return cred
    if not isinstance(cred, str) or not cred:
        raise VerificacionError("presentación vacía")
    if "~" in cred or cred.count(".") >= 2:
        return {"credencial": cred, "mandatos": []}   # un SD-JWT VC suelto
    try:
        obj = json.loads(b64u_dec(cred))               # sobre compacto base64url-JSON
        if isinstance(obj, dict):
            return obj
    except Exception:
        pass
    raise VerificacionError("presentación irreconocible (ni dict, ni base64url-JSON, ni SD-JWT VC)")


def autenticar_eudi(presentacion, trust=None, exigir_firma=None, ahora=None):
    """Verifica una presentación EUDI y devuelve el Principal. Lanza VerificacionError si no pasa.

    `exigir_firma`: por defecto `BRAIN_EUDI_EXIGIR_FIRMA` (env) o False. En producción, True + hook."""
    if exigir_firma is None:
        exigir_firma = os.environ.get("BRAIN_EUDI_EXIGIR_FIRMA", "").lower() in ("1", "true", "si", "yes")
    trust = trust if trust is not None else cargar_trust()
    pres = _normaliza_presentacion(presentacion)
    cred = pres.get("credencial")
    if not cred:
        raise VerificacionError("falta la credencial en la presentación")
    cred_claims, firma_cred, _meta = _verificar_credencial(cred, trust, exigir_firma, ahora=ahora)

    mandatos_claims, firmas_mandato = [], []
    for m in pres.get("mandatos", []) or []:
        mc, fm, _ = _verificar_credencial(m, trust, exigir_firma, ahora=ahora)
        if mc.get("vct") != VCT_MANDATO:
            raise VerificacionError(f"credencial de mandato con vct inesperado: {mc.get('vct')}")
        mandatos_claims.append(mc)
        firmas_mandato.append(fm)

    titular = cred_claims.get("sub")
    raiz, poderes, cadena = _resolver_cadena(titular, mandatos_claims)
    firma_ok = bool(firma_cred) and all(firmas_mandato)
    princ = _mapear_principal(cred_claims, raiz, poderes, cadena, trust, firma_ok)
    if princ["rol"] is None:
        raise VerificacionError("no se pudo derivar rol (sin poder ni vct mapeado en la trust-list)")
    return princ


# --- Emisor de DEMO (self-contained para golden/CLI; NO firma de verdad) -----------
def emitir_sdjwt_vc(iss, sub, vct, claims_divulgables=None, claims_visibles=None,
                    exp_en=3600, nbf_en=0, alg="ES256", firmar=None):
    """Acuña un SD-JWT VC de DEMO. Si `firmar` (callable(signing_input_str)->sig_b64) se da, la firma es
    REAL (p. ej. `eudi_firma.firmar_es256` con una clave); si no, un placeholder que el hook no validará."""
    ahora = int(time.time())
    payload = {"iss": iss, "sub": sub, "vct": vct, "iat": ahora,
               "nbf": ahora + nbf_en, "exp": ahora + exp_en, "_sd_alg": "sha-256", "_sd": []}
    if claims_visibles:
        payload.update(claims_visibles)
    disclosures = []
    h = hashlib.sha256
    for i, (nombre, valor) in enumerate((claims_divulgables or {}).items()):
        d = _b64u_json([f"salt{i:02d}______", nombre, valor])
        payload["_sd"].append(b64u_enc(h(d.encode("ascii")).digest()))
        disclosures.append(d)
    cabecera = {"typ": "dc+sd-jwt", "alg": alg}
    signing_input = _b64u_json(cabecera) + "." + _b64u_json(payload)
    sig = firmar(signing_input) if firmar else "DEMO-NO-FIRMA"
    jwt = signing_input + "." + sig
    return "~".join([jwt, *disclosures]) + "~"


def emitir_mandato(iss, mandante_id, mandatario_id, poderes, mandante_nombre=None, **kw):
    """Acuña un SD-JWT VC de mandato de DEMO (vct = eu.europa.ec.eudi.mandate.1)."""
    return emitir_sdjwt_vc(
        iss=iss, sub=mandatario_id, vct=VCT_MANDATO,
        claims_visibles={"mandante": {"id": mandante_id, "nombre": mandante_nombre or mandante_id},
                         "mandatario": {"id": mandatario_id}, "poderes": list(poderes)},
        **kw)


def _demo_presentacion():
    """Presentación de ejemplo: un representante actúa por 'portal-rep' con poder de representación."""
    cred = emitir_sdjwt_vc(
        iss="https://issuer.attest.example.eu",
        sub="did:example:representante-123",
        vct="eu.europa.ec.eudi.dev_attestation.1",
        claims_divulgables={"nombre": "Rep. Demo", "email": "rep@example.eu"})
    mandato = emitir_mandato(
        iss="https://registro.mandatos.example.eu",
        mandante_id="portal-rep", mandante_nombre="Portal del Representante",
        mandatario_id="did:example:representante-123",
        poderes=["representacion-ciudadano"])
    return {"credencial": cred, "mandatos": [mandato]}


def main():
    """CLI de diagnóstico. Uso:
      python3 _tooling/eudi_vp.py --demo            # acuña y verifica una presentación de ejemplo
      python3 _tooling/eudi_vp.py --demo --exigir   # igual, exigiendo firma (debe fallar: costura)
    """
    args = sys.argv[1:]
    exigir = "--exigir" in args
    if "--demo" in args:
        pres = _demo_presentacion()
        try:
            pr = autenticar_eudi(pres, exigir_firma=exigir)
            print(json.dumps({"principal": pr}, ensure_ascii=False, indent=2))
        except VerificacionError as e:
            print(json.dumps({"rechazado": str(e)}, ensure_ascii=False, indent=2))
            sys.exit(1)
    else:
        print(main.__doc__)


if __name__ == "__main__":
    main()

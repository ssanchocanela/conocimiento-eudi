#!/usr/bin/env python3
"""Verificador de firma ES256 (ECDSA P-256) en Python puro (ADR-012) — cierra el hook de firma EUDI.

Implementa ES256 = ECDSA sobre **P-256 (secp256r1)** con **SHA-256** usando SOLO `hashlib` + enteros, sin
dependencias. Enchufa `eudi_vp`: por cada credencial lee la clave pública del issuer en la trust-list
(`issuers[iss].clave` = JWK EC) y verifica el JWS.

  - `verificar_jws_es256(jwt, jwk_pub)` → bool               (lo que de verdad importa en producción)
  - `firmar_es256(signing_input, jwk_priv)` / `generar_claves()`  (SOLO para demo/pruebas self-contained)
  - `activar(trust)`  → registra el verificador en eudi_vp

Límites (ver ADR-012): solo ES256; sin cadena X.509/Trusted List real; sin key-binding ni revocación.
La firma (demo) usa `secrets` para k; NO uses este firmador para claves de producción (ahí firma el
issuer/wallet real; aquí solo verificamos). Solo stdlib.
"""
import os, sys, json, hashlib, secrets

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from eudi_vp import b64u_dec, b64u_enc  # reutiliza base64url del pipeline

# --- Parámetros de la curva P-256 / secp256r1 (NIST) ---
P = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
A = P - 3
B = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
N = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
GX = 0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296
GY = 0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5
G = (GX, GY)
INF = None  # punto en el infinito (elemento neutro)


# --- Aritmética de la curva (coordenadas afines mod P) ---
def _inv(x, m):
    return pow(x % m, -1, m)


def _suma(Pp, Qp):
    if Pp is INF:
        return Qp
    if Qp is INF:
        return Pp
    x1, y1 = Pp
    x2, y2 = Qp
    if x1 == x2 and (y1 + y2) % P == 0:
        return INF
    if Pp == Qp:
        m = (3 * x1 * x1 + A) * _inv(2 * y1, P) % P
    else:
        m = (y2 - y1) * _inv(x2 - x1, P) % P
    x3 = (m * m - x1 - x2) % P
    y3 = (m * (x1 - x3) - y1) % P
    return (x3, y3)


def _mul(k, Pp):
    k %= N
    R = INF
    addend = Pp
    while k:
        if k & 1:
            R = _suma(R, addend)
        addend = _suma(addend, addend)
        k >>= 1
    return R


def _en_curva(Pp):
    if Pp is INF:
        return False
    x, y = Pp
    return (y * y - (x * x * x + A * x + B)) % P == 0


# --- JWK EC P-256 <-> punto ---
def _b32(i):
    return i.to_bytes(32, "big")


def generar_claves():
    """Genera un par de claves EC P-256 de DEMO. Devuelve (jwk_priv, jwk_pub)."""
    d = secrets.randbelow(N - 1) + 1
    Q = _mul(d, G)
    pub = {"kty": "EC", "crv": "P-256", "x": b64u_enc(_b32(Q[0])), "y": b64u_enc(_b32(Q[1]))}
    priv = dict(pub, d=b64u_enc(_b32(d)))
    return priv, pub


def _pub_de_jwk(jwk):
    if not jwk or jwk.get("kty") != "EC" or jwk.get("crv") != "P-256":
        raise ValueError("JWK no es EC P-256")
    Q = (int.from_bytes(b64u_dec(jwk["x"]), "big"), int.from_bytes(b64u_dec(jwk["y"]), "big"))
    if not _en_curva(Q):
        raise ValueError("la clave pública no está en la curva")
    return Q


# --- ECDSA sobre el hash SHA-256 ---
def _e_de(signing_input):
    return int.from_bytes(hashlib.sha256(signing_input).digest(), "big")


def _ecdsa_verificar(Q, e, r, s):
    if not (1 <= r < N and 1 <= s < N):
        return False
    w = _inv(s, N)
    u1, u2 = (e * w) % N, (r * w) % N
    X = _suma(_mul(u1, G), _mul(u2, Q))
    if X is INF:
        return False
    return X[0] % N == r


def _ecdsa_firmar(d, e):
    while True:
        k = secrets.randbelow(N - 1) + 1
        R = _mul(k, G)
        r = R[0] % N
        if r == 0:
            continue
        s = (_inv(k, N) * (e + r * d)) % N
        if s != 0:
            return r, s


# --- JWS ES256 ---
def firmar_es256(signing_input, jwk_priv):
    """Firma `signing_input` (bytes = header_b64.payload_b64) con la clave privada JWK → sig base64url."""
    if isinstance(signing_input, str):
        signing_input = signing_input.encode("ascii")
    d = int.from_bytes(b64u_dec(jwk_priv["d"]), "big")
    r, s = _ecdsa_firmar(d, _e_de(signing_input))
    return b64u_enc(_b32(r) + _b32(s))


def verificar_jws_es256(jwt_compacto, jwk_pub):
    """Verifica un JWS compacto ES256 con la clave pública JWK. Devuelve bool (nunca lanza)."""
    try:
        h_b64, p_b64, sig_b64 = jwt_compacto.split(".")
        sig = b64u_dec(sig_b64)
        if len(sig) != 64:
            return False
        r = int.from_bytes(sig[:32], "big")
        s = int.from_bytes(sig[32:], "big")
        Q = _pub_de_jwk(jwk_pub)
        e = _e_de((h_b64 + "." + p_b64).encode("ascii"))
        return _ecdsa_verificar(Q, e, r, s)
    except Exception:
        return False


# --- Enganche con eudi_vp ---
def verificador(trust=None):
    """Devuelve una fn para `eudi_vp.registrar_verificador_firma`: verifica el JWS con la clave pública
    del issuer en la trust-list. `alg` != ES256 o issuer sin clave → False (no finge)."""
    import eudi_vp
    trust = trust if trust is not None else eudi_vp.cargar_trust()
    issuers = trust.get("issuers", {})

    def _fn(jwt_compacto, cabecera, payload, meta_issuer):
        if cabecera.get("alg") != "ES256":
            return False
        clave = (meta_issuer or {}).get("clave") or issuers.get(payload.get("iss"), {}).get("clave")
        if not clave:
            return False
        return verificar_jws_es256(jwt_compacto, clave)

    return _fn


def activar(trust=None):
    """Registra el verificador ES256 en eudi_vp. Llama a esto (y usa exigir_firma=True) en producción."""
    import eudi_vp
    eudi_vp.registrar_verificador_firma(verificador(trust))


def _selftest():
    priv, pub = generar_claves()
    si = "eyJhbGciOiJFUzI1NiJ9.eyJpc3MiOiJkZW1vIn0"  # header.payload de ejemplo
    sig = firmar_es256(si, priv)
    jwt = si + "." + sig
    print("firma→verifica (debe True):", verificar_jws_es256(jwt, pub))
    # tamper: cambia el payload sin refirmar
    mal = "eyJhbGciOiJFUzI1NiJ9.eyJpc3MiOiJhdGFjYW50ZSJ9." + sig
    print("payload manipulado (debe False):", verificar_jws_es256(mal, pub))
    # clave equivocada
    _, otra = generar_claves()
    print("clave equivocada (debe False):", verificar_jws_es256(jwt, otra))


def main():
    if "--selftest" in sys.argv[1:]:
        _selftest()
    elif "--genclaves" in sys.argv[1:]:
        priv, pub = generar_claves()
        print(json.dumps({"privada": priv, "publica": pub}, ensure_ascii=False, indent=2))
    else:
        print(main.__doc__ or __doc__)


if __name__ == "__main__":
    main()

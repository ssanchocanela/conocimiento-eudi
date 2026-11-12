---
tema: Sesión 1 de extracción — Modelo de confianza, roles y ciclo de vida (conceptual)
estado: borrador
fuente: proyecto
actualizado: 2026-11-12
responsable: (tú)
tags: [extraccion, sesion, trust, roles, rpac, rprc, qtsp, revocacion, conceptual]
capa: interno
---

# Sesión 1 — Modelo de confianza, roles y ciclo de vida de la EUDI Wallet (≈60 min)

Primera sesión. **Nivel conceptual/normativo, NO debugging de CEBSI.** El objetivo es extraer cómo
entiende el compañero la **arquitectura de confianza del marco EUDI** (roles, obligaciones, qué se
verifica, qué pasa cuando algo se compromete). Lo específico del proyecto (CEBSI/FNMT) ya está en los
HANDOFF; lo que se va con él es su criterio experto para interpretar las normas.

> Doble valor: sus respuestas se **contrastan contra el corpus** (`10-normas/05-confianza-pki/`,
> `02-arf/`). Si difieren, o él sabe algo que la norma no dice (oro) o hay un error que corregir.
> Método: conversación con pizarra; que razone en voz alta. No hace falta que mire código.

## Antes (tú, 5 min)
- Ten el corpus a mano para contrastar: `modelo-confianza-eudi.md`, `etsi-119-411-8-rpac.md`,
  `etsi-119-475-rp-registration.md`, `etsi-119-472-1-atestacion-general.md`, `arf-modelo-confianza.md`,
  y el tracker legal (2024/2979 Art.7, 2025/847 brechas).
- Volcado luego a `30-interno/trust-trusted-lists-registros-rp.md`.

## Bloque 1 (12 min) — Roles y quién los habilita
- "Enumérame los **roles** del ecosistema y, por cada uno, **quién lo designa/certifica**: Wallet
  Provider, PID Provider, (Q)EAA Provider, PuB-EAA Provider, Relying Party, proveedor de RPAC,
  proveedor de RPRC, Access CA, operador de trusted list, CAB, QTSP."
- "¿Qué roles **tienen que ser un QTSP** (prestador cualificado) y cuáles no? En concreto:
  **¿tiene el proveedor de RPAC que ser un QTSP?** ¿Y el de RPRC? ¿Y un PID Provider?"
- "**¿Una PuB-EAA (de organismo público) tiene que firmarse con un certificado cualificado?** ¿Qué la
  distingue de una QEAA y de una EAA no cualificada en cuanto a quién la emite y con qué certificado?"
- "¿Qué nivel de garantía (LoA) y qué régimen de supervisión/responsabilidad aplica a cada rol?"

## Bloque 2 (12 min) — Certificados y formatos
- "Diferencia **RPAC vs RPRC**: qué es cada uno, **qué formato** tiene (RPAC = certificado X.509 de
  acceso; RPRC = objeto de registro, ¿JWT/CWT?), quién lo emite, qué contiene y para qué sirve cada uno."
- "¿Qué **perfil de certificado** aplica a cada actor (issuer de PID/EAA, wallet, verifier)? ¿Qué
  cambia entre persona física y jurídica, y qué añaden los perfiles EUDI (QcStatements, OID de rol)?"
- "El **access certificate** del verifier: ¿qué garantiza y cómo lo valida la wallet? ¿Dónde encaja el
  `registration certificate` (RPRC) y el control de **over-asking** (que el RP no pida de más)?"
- "¿Cómo se expresa que un certificado/servicio es **cualificado**? (trusted list, QcStatements…)"

## Bloque 3 (10 min) — Anclas de confianza y listas
- "Mapa de **trusted lists / registros** del ecosistema: LOTL, listas nacionales de TSP, lista de
  **wallets certificadas**, lista de **wallet providers / PID providers** (notificaciones), **registros
  de relying parties**. ¿Qué publica cada una, quién la mantiene y para qué se consulta?"
- "¿De dónde saca la wallet sus **trust anchors**? ¿Cómo encadena desde un artefacto (credencial, request
  del verifier) hasta un ancla de confianza publicada?"

## Bloque 4 (14 min) — Qué se verifica en oferta y emisión (el núcleo)
Pregunta central: **"¿Qué relaciones de confianza y verificaciones se comprueban desde la wallet y
desde el provider en una oferta y en la emisión de una credencial?"** Desglósalo:
- "En la **oferta**: ¿qué comprueba la wallet sobre el emisor antes de aceptarla? (access cert del
  emisor, metadata firmada del issuer, cadena hasta el ancla…)"
- "En la **emisión**: ¿qué verifica el **provider** sobre la wallet? (Wallet Unit Attestation / WIA,
  Key Attestation, que la wallet **no esté revocada/suspendida**, binding de clave al WSCD…)."
- "¿Qué verifica la **wallet** sobre la credencial recibida? (firma del emisor, validez, status)."
- "¿Qué es **autenticación mutua** aquí y en qué puntos ocurre (PAR, token endpoint, credential endpoint)?"
- "Cuéntame el **holder/device binding**: ¿cuándo es obligatorio y cómo se prueba?"
- (Cierre del bloque) "Si tuvieras que dar una **checklist de confianza** de emisión a alguien nuevo,
  ¿cuáles son los 6-8 puntos que SIEMPRE hay que comprobar?"

## Bloque 5 (12 min) — Ciclo de vida: compromiso, cancelación y revocación
Pregunta central: **"Si se compromete un Wallet Provider y hay que cancelar su rol, ¿qué pasa?
¿Se revoca todo? ¿Qué se revoca exactamente? ¿Cómo se notifica y a quién?"** Desglósalo:
- "¿Qué se **revoca/suspende** y qué NO: las Wallet Unit Attestations, la solución entera, los PID/EAA
  ya emitidos, los certificados? ¿Se pueden seguir usando las credenciales ya en la wallet?"
- "¿Cuál es la **diferencia entre suspensión y retirada** de una wallet solution, y los **plazos**
  (p.ej. la ventana de 3 meses, notificación en 24 h)?"
- "¿**Cómo se notifica** y a quién: usuarios, relying parties, puntos de contacto únicos (SPOC), la
  Comisión? ¿Qué papel juega la **lista de wallets certificadas** (dar de baja) y CIRAS/ENISA?"
- "Mismo ejercicio para otros compromisos: **¿y si se compromete un PID Provider, o un emisor de EAA,
  o una Access CA / trusted list?** ¿Qué se revoca y cómo se propaga la pérdida de confianza?"
- "¿Cómo se **restablece** el servicio tras remediar (reemisión de WUA, nueva versión de la wallet)?"

## Cierre (5 min) — Las transversales
1. "¿Qué parte de este modelo de confianza crees que **el equipo entiende peor** y más se nos escapa?"
2. "¿Dónde la **norma es ambigua** o deja margen, y qué criterio aplicamos nosotros?"
3. "Si viene un auditor de conformidad, ¿por dónde nos **cogería** en trust/roles?"
4. (Opcional, si da tiempo) "Y aterrizando: ¿en qué de todo esto **nuestra implementación se desvía**
   del marco y por qué?" → esto enlaza con las sesiones técnicas, no lo agotes aquí.

## Después (tú, 15 min)
- Vuelca a `30-interno/sesion-YYYYMMDD-modelo-confianza.md`.
- **Contrasta cada respuesta con el corpus** y anota: (a) lo que confirma, (b) lo que añade (→ ficha
  nueva o nota), (c) lo que contradice (→ revisar norma o su criterio). Lleva lo bueno a
  `05-confianza-pki/` y a `trust-trusted-lists-registros-rp.md`.
- Marca el Bloque A del [temario](temario-prioritario.md). Commit + push.

## Checklist de cierre
- [ ] Tabla de roles ↔ quién los habilita ↔ QTSP sí/no.
- [ ] Resuelto: PuB-EAA con cert cualificado (sí/no y por qué); RPAC Provider = QTSP (sí/no).
- [ ] RPAC vs RPRC (formato, emisor, contenido, uso) claro.
- [ ] Checklist de verificaciones de confianza en oferta + emisión (6-8 puntos).
- [ ] Qué se revoca y cómo se notifica si se compromete un Wallet Provider (y otros roles).

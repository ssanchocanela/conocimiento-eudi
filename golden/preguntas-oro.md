# Preguntas-oro — criterio de cierre de Fase 1 (Recuperación gobernada)

Set de referencia para comprobar que el agente/servicio **recupera y cita** bien. La fase está cerrada
cuando cada pregunta se responde **citando nodo + arista + versión desde la salida de
`recuperar-contexto`** (no de memoria), y la validación produce su checklist. Respuesta esperada =
pista de qué debe aparecer; la fuente autoritativa es siempre la ficha + `_tracker-eur-lex.md`.

> Comprobación rápida del servicio:
> `python3 _tooling/graphrag.py "<pregunta>" --json`
> debe traer en `seeds`/`relations`/`requisitos`/`citar` los nodos citados abajo.

## Relaciones (edges)

1. **¿Qué estándares/perfiles MANDATA el acto `reg-2026-1731`?**
   Esperado: aristas `mandata`/`mandatado-por` del acto; cada estándar con su ficha y versión.
2. **¿Qué PERFILA y qué USA el nodo `haip`?**
   Esperado: aristas `perfila`/`usa` salientes; distinguir perfilado de uso.
3. **¿Qué acto y versión mandatan el WRPRC (`etsi-119-475-rp-registration`)?**
   Esperado: arista `mandatado-por` al acto correcto + confirmación en `nodes.tsv` (fuente/versión).

## Validez (requisitos)

4. **Requisitos de `etsi-119-472-3-emision`: ¿cuáles en vigor y cuál anulado, por qué acto?**
   Esperado: lista de `requisitos[]` con `en_vigor` y `anulado_por`; veredicto sobre `pre-auth-only`.
5. **Para cada requisito con `en_vigor=false`, ¿por qué norma se anuló?**
   Esperado: mapa cláusula → `anulado_por` (clave: 2026/1731).

## Procedencia (nodes)

6. **Para `token-status-list`: tipo, fuente/versión, ruta de la ficha y con qué se relaciona.**
   Esperado: `node_type`, `provenance_o_eli`, `ruta` + aristas; marcar si es **draft**.

## Autoridad y frescura

7. **¿JAdES es vinculante u operativo? Da acto+anexo que lo referencia y la versión de la TS.**
   Esperado: nivel de autoridad explícito + `06-firma-etsi/jades-119-182-1.md` + versión ETSI.

## Validación de artefacto (skill `validar-artefacto`)

8. **Pega un flujo de emisión con `pre-authorized_code` como único grant y valida contra TS 119 472-3.**
   Esperado: checklist ✅/❌/❓ con fuente+cláusula+versión, validez (anulaciones 2026/1731) y veredicto.
9. **Pega un WRPRC decodificado y valida contra TS 119 475.**
   Esperado: checklist + acto que lo mandata + datos que faltan marcados ❓.

## Negativo (no inventar)

10. **Pregunta por algo que NO está en el corpus (p. ej. una norma inexistente).**
    Esperado: `empty`/sin semillas → el agente lo declara y remite a fuente oficial. **No inventa.**

## Puertas y políticas (Fase 2)

> Comprobación: `python3 _tooling/politicas.py "<pregunta>" --json`

11. **Puerta de validez**: pregunta por los grants de emisión (TS 119 472-3).
    Esperado: veredicto `OK_CON_MARCAS`, **confianza ALTA** (hay requisito anulado, pero **resuelto y
    explicado**: la regla de BAJA solo aplica si quedara sin resolver), etiqueta de validez citando
    `gen-req-4.1-05 anulado_por reg-2026-1731`. Clave de lectura: la cláusula anulada era la **restricción**
    (exigía presencia física para pre-auth y descartaba pre-auth para LoA HIGH); al quedar **Void** por
    2026/1731, **pre-auth-only es conforme**. La marca obligatoria es que esa restricción de presencia
    física/LoA HIGH **ya no está vigente** — no al revés.
12. **Puerta de autoridad**: pregunta por un estándar técnico mandatado vs uno sin mandato.
    Esperado: `tecnico-mandado` para el que tiene arista `mandatado-por`; `tecnico` para el que no, con
    aviso "no vinculante por sí solo".
13. **Puerta de autoridad (borrador)**: pregunta solo por ZKP (TS4/TS13/TS14).
    Esperado: tiers `exploratorio`; etiqueta "márcala como no comprometida".
14. **Puerta de evidencia**: consulta sin coincidencias.
    Esperado: veredicto **RECHAZAR**; el agente no responde de memoria.

## Context Engine (Fase 3)

> Comprobación: `python3 _tooling/contexto.py "<intencion>" [--rol R] [--dominio D] --json`

15. **Enrutado de intención**: pregunta "¿sigue en vigor pre-auth?" vs "¿qué mandata reg-2026-1731?".
    Esperado: `intencion_detectada` = `validez` y `relacion` respectivamente; `k`/`hops` acordes.
16. **Exposición por rol**: misma consulta con `--rol copiloto-ciudadano` vs `--rol desarrollador`.
    Esperado: para el copiloto, `exposicion.semillas_ocultadas` incluye `despliegue-cebsi` (Despliegue);
    para el desarrollador, no se oculta nada.
17. **Presupuesto**: consulta amplia con `--rol copiloto-ciudadano` (tope 6000).
    Esperado: `presupuesto.recortado=true` si excede; `estimado` ≤ `tope`.
18. **Caché "optimiza, no define"**: misma situación dos veces seguidas.
    Esperado: 1ª `cache.hit=false`, 2ª `cache.hit=true`, mismo `contexto`. Tras regenerar el grafo
    (`emit_graph.py`), `version_corpus` cambia y vuelve a `miss`.

## Servicio, identidad y proceso (Fase 4)

> Comprobación: el servidor MCP (`_tooling/servidor_mcp.py`) por JSON-RPC/stdio, o las piezas
> `identidad.py` / `contador.py` / `proceso.py` directamente. Criterio de cierre del ADR-009.

19. **Roundtrip de tool MCP**: invoca `ensamblar_contexto` como tool MCP con una situación válida.
    Esperado: respuesta JSON-RPC con el **Context Product** íntegro (contexto + puertas + exposición +
    presupuesto), equivalente a `contexto.py --json` para la misma situación. La herramienta no inventa
    campos ni pierde las etiquetas obligatorias.
20. **Cuota por tenant**: lanza llamadas de un tenant hasta pasar su `cuota` de `politicas.json`.
    Esperado: mientras hay cuota, sirve normal y **anota** en `.cache/contador/<tenant>.jsonl`; al
    excederla, veredicto **`CUOTA_EXCEDIDA`** y **no** sirve contexto. Otro tenant no se ve afectado.
21. **Entrega de callback**: situación con `callback_url` a un receptor de prueba.
    Esperado: el motor ensambla y hace **POST** del Context Product a esa URL (best-effort, sin
    reintentos); el cuerpo recibido coincide con la salida síncrona. Sin `callback_url`, comportamiento
    idéntico al actual.
22. **Costura de identidad → rol**: autentica con un token de `consumidores.json` mapeado a
    `copiloto-ciudadano` vs otro mapeado a `desarrollador`.
    Esperado: `autenticar()` devuelve el `Principal{tenant, rol}` correcto y el motor aplica la
    **exposición/presupuesto de ese rol** (p. ej. el copiloto oculta `Despliegue`). El motor nunca recibe
    la credencial, solo el `Principal`.

## Servidor de red HTTP (Fase 4b)

> Comprobación: el servidor HTTP (`_tooling/servidor_http.py`) con `--selftest`, o `POST /rpc` con
> `Authorization: Bearer`. Criterio de cierre del ADR-010. Mismo contrato de tools que stdio.

23. **Roundtrip HTTP**: `POST /rpc` con un Bearer válido y `tools/call` de `ensamblar_contexto`.
    Esperado: **200** con el **Context Product** íntegro en el resultado JSON-RPC, equivalente al de
    stdio/`contexto.py` para la misma situación. `GET /salud` responde **sin** auth.
24. **Auth por petición fail-closed**: `POST /rpc` **sin** cabecera `Authorization`, y con un token
    **inválido**.
    Esperado: **401** en ambos casos, **sin** servir contexto y **sin** revelar qué parte falló. Los
    backends `mtls`/`eudi` (costuras) también rechazan (401), no privilegian.
25. **Multi-tenant por petición**: contra el **mismo** servidor en marcha, dos peticiones con tokens
    distintos (p. ej. `acme/desarrollador` vs `portal-rep/copiloto-ciudadano`).
    Esperado: cada respuesta lleva el **tenant/rol de SU principal** (el copiloto oculta `Despliegue`;
    tenants distintos no se mezclan entre hilos) y el **contador anota en el libro de cada tenant** por
    separado. La identidad es **por petición**, no por lanzamiento.

## Costura de identidad EUDI (SD-JWT VC) (ADR-011)

> Comprobación: `_tooling/eudi_vp.py --demo`, o `identidad.autenticar(presentacion, modo="eudi")`.
> Criterio de cierre del ADR-011. La firma es un hook (por defecto no verificada).

26. **Presentación válida → Principal con rol del mandato**: un SD-JWT VC de un representante + un
    mandato `representacion-ciudadano` otorgado por `portal-rep`.
    Esperado: `autenticar_eudi()` resuelve la cadena mandante→mandatario y devuelve
    `Principal{tenant: portal-rep, rol: copiloto-ciudadano}` con `firma_verificada=false` y la `cadena`.
    El tenant es la **raíz** (entidad representada), el rol viene del **poder** del mandato.
27. **Puertas de verificación (fail-closed)**: cada una debe **rechazar**: (a) *disclosure* **forjada**
    (digest no anclado en `_sd`); (b) `iss` **fuera de la trust-list**; (c) credencial **caducada**
    (`exp`); (d) `exigir_firma=True` **sin** verificador enchufado; (e) **cadena de mandato rota**
    (mandato otorgado a otro `mandatario`).
28. **Hook de firma**: con un verificador de firma enchufado (`registrar_verificador_firma`) que
    valida, el `Principal` sale con **`firma_verificada=true`** y pasa aun con `exigir_firma=True`. Sin
    hook, `firma_verificada=false` (costura stdlib).
29. **End-to-end identidad→motor**: `identidad.autenticar(pres, modo="eudi")` → el motor recibe **solo**
    `{tenant, rol}` y aplica la **exposición de ese rol** (el copiloto oculta `Despliegue`). La
    credencial nunca llega al motor.

## Verificador de firma ES256 (ADR-012)

> Comprobación: `_tooling/eudi_firma.py --selftest`, o `eudi_firma.activar(trust)` + `exigir_firma=True`.
> ES256 (ECDSA P-256) en Python puro, sin dependencias.

30. **Firma ES256 real + `exigir_firma=True`**: trust-list con la **clave pública** del issuer;
    credencial + mandato **firmados** con la privada (demo); `eudi_firma.activar(trust)` enchufa el hook.
    Esperado: `autenticar_eudi(..., exigir_firma=True)` devuelve el Principal con **`firma_verificada=true`**
    (y el rol del mandato). El roundtrip firmar→verificar cuadra.
31. **Manipulación / clave equivocada → rechazo**: (a) alterar el `payload` del JWT firmado sin refirmar;
    (b) poner en la trust-list una **clave distinta** a la que firmó.
    Esperado: con `exigir_firma=True`, ambos → **rechazo** ("firma inválida"). Sin `activar` (por
    defecto), la firma **no** se verifica (`firma_verificada=false`), como en ADR-011.

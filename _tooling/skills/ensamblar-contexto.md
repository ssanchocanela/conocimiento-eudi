# Skill: ensamblar-contexto

**Propósito.** Punto de entrada único del brain: dada una **situación** (quién pregunta, qué, en qué
paso), **ensambla el contexto gobernado** y lo entrega empaquetado. Contiene a
[`recuperar-contexto`](recuperar-contexto.md) + [`aplicar-politicas`](aplicar-politicas.md) y añade
situación, filtrado por rol, medidor de coste y caché. Es la Fase 3 (ver
[`../../20-decisiones/adr-008-context-engine.md`](../../20-decisiones/adr-008-context-engine.md)).

## Contrato

| | |
|---|---|
| **Entrada** | `situación = { intencion (texto), rol?, paso? (id de nodo Proceso/CasoDeUso), dominio?, restricciones? }`. `rol` por defecto `desarrollador`. |
| **Acción** | **Automatizado**: `python3 _tooling/contexto.py "<intencion>" [--rol R] [--dominio D] [--paso ID] --json`. **A mano** (subagente): `recuperar-contexto` → **filtra semillas por rol** (tabla `exposicion` de `politicas.json`) → `aplicar-politicas`. |
| **Salida** | **Context Product**: `contexto` (seeds/relations/requisitos/citar) · `puertas` (veredicto/confianza/etiquetas) · `exposicion` (rol, semillas_ocultadas) · `presupuesto` (tokens estimados vs tope) · `cache` (hit/miss, versión_corpus). |

## Qué hace por dentro

1. **Enruta la intención** (relación / validez / procedencia / validación / general) → elige `k`/`hops`;
   el `paso` sesga la consulta hacia el nodo de proceso.
2. **Recupera** (`graphrag`) y **filtra por rol** (exposición): p. ej. un `copiloto-ciudadano` no ve
   nodos `Despliegue` ni rutas `../conformidad/` / `../30-interno/`.
3. **Puertas** (`politicas`): veredicto + confianza + etiquetas obligatorias.
4. **Mide** el coste (proxy: amplitud + tokens estimados) contra el **presupuesto** del rol/dominio;
   si excede, **recorta** la semilla más débil hasta entrar y lo marca.
5. **Cachea** el producto con key = `hash(situación) + versión_corpus`; **la caché optimiza, no define**
   (mismo producto que calcularía en frío; se invalida al cambiar el corpus).

## Cómo usar la salida

Responde con el `contexto.citar`, **incluye las `puertas.etiquetas`** (confianza, validez, autoridad) y
respeta `exposicion` (no menciones lo ocultado) y `presupuesto` (si `recortado`, di que la respuesta se
acotó). Si `veredicto` es `RECHAZAR`, no inventes.

## Flujo

`ensamblar-contexto` **reemplaza como entrada** a llamar `recuperar-contexto` + `aplicar-politicas` por
separado: los contiene. En validación, `validar-artefacto` consume este producto.

## Alcance (honesto)

Orquestador transporte-agnóstico: librería + CLI + JSON. El **servicio HTTP** que lo exponga a
consumidores externos, la **identidad/delegación** real (aquí el rol es una etiqueta) y el **medidor de
coste por tenant** son Fase 4. La caché y el medidor **lucen con un proceso persistente**; en el
subagente de un solo turno son correctos pero no ahorran.

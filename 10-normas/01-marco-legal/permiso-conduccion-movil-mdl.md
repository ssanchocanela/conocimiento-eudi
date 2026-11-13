---
tema: Permiso de conducción móvil (mDL) — Directiva (UE) 2025/2205 y CIR (UE) 2026/2266
estado: borrador          # borrador | revisado | curado
fuente: "norma: Directiva (UE) 2025/2205 + Reglamento de Ejecución (UE) 2026/2266"
version_norma: Dir. (UE) 2025/2205 de 22-10-2025 (DOUE L 05-11-2025); CIR (UE) 2026/2266 de 13-10-2026 (DOUE L 14-10-2026)
actualizado: 2026-11-12
responsable: (por asignar)
tags: [mdl, permiso-conduccion, iso-18013-5, mdoc, eudi-wallet, 2025-2205, 2026-2266, marco-legal]
capa: curado             # interno | curado
id: permiso-conduccion-movil-mdl
node_type: InstrumentoLegal
in_force: true
provenance: { instrumento: "Dir. (UE) 2025/2205 de 22-10-2025 (DOUE L 05-11-2025); CIR (UE) 2026/2266 de 13-10-2026 (DOUE L 14-10-2026)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: eidas2-reglamento }
---

# Permiso de conducción móvil (mDL) — Dir. (UE) 2025/2205 + CIR (UE) 2026/2266

## En una frase
La nueva Directiva del permiso de conducción (**2025/2205**, que deroga la 2006/126/CE) crea la
figura del **permiso de conducción móvil** —"un permiso de conducción que tiene un formato digital"—
y su acto de ejecución **2026/2266** fija que ese permiso se emite en **formato ISO/IEC-mdoc**,
alojable en la **EUDI Wallet** y presentable con los mismos protocolos que el resto de credenciales
de la cartera.

## Contexto / dónde encaja
Es el primer caso de uso sectorial europeo que se apoya explícitamente en el stack de formatos y
protocolos EUDI definido por los actos de ejecución del 910/2014:
- La **Directiva 2025/2205** es la ley sectorial (base Art. 91(1) TFUE; transporte). Define el mDL,
  modifica el Reg. 2018/1724 (Single Digital Gateway) y la Dir. 2022/2561, y delega en la Comisión
  (Art. 5) los detalles técnicos. Reconocimiento recíproco del mDL solo **tras** esos actos.
- El **CIR 2026/2266** es el detalle técnico (base Art. 5(7) de la Directiva). Reutiliza el marco
  EUDI en lugar de inventar formato propio.

## Qué fija técnicamente (2026/2266)
- **Formato = ISO/IEC-mdoc** según el **Anexo II de CIR (UE) 2024/2979** (funciones núcleo de la
  wallet). El Anexo del 2266 dice textualmente que los permisos se expiden *"en formato ISO/IEC-mdoc"*.
- Se aplica la **cláusula 7 de ISO/IEC 18013-5:2021** (la norma madre del mDL/mobile driving licence)
  con adaptaciones; **espacio de nombres `org.iso.18013.5.1`** para los elementos de datos de la norma,
  más namespaces propios para los campos no cubiertos (p. ej. el campo 14 del nuevo permiso).
- **Protocolos e interfaces de expedición y presentación** = los del **Art. 4 de CIR (UE) 2024/2982**
  (los admitidos por la wallet; tras la enmienda 2026/1731, OpenID4VC-HAIP / ISO 18013-5 /
  ISO/IEC 18013-7:2025).
- **ETSI TS 119 412-6** citado como perfil de certificado adicional.
- Principio **"un titular, un permiso"** con independencia del formato (físico y/o móvil); reglas de
  canje entre Estados cuando el permiso existe en formato móvil.

## Calendario
- La Comisión debía adoptar los actos de ejecución del Art. 5 **a más tardar el 26-nov-2026**
  (2026/2266 adoptado 13-oct-2026, en plazo).
- Los permisos físicos deben migrar al nuevo modelo **a más tardar el 19-ene-2033**.

## Enlaces
- Formato mdoc y Anexo II: CIR (UE) 2024/2979 (ver tracker, hallazgos 2024/2979 y 2026/1731).
- Protocolos: CIR (UE) 2024/2982 + enmienda 2026/1731.
- Norma base: ISO/IEC 18013-5:2021 (mDL) y serie 18013.
- Tracker EUR-Lex: `01-marco-legal/_tracker-eur-lex.md` (filas 32025L2205 y 32026R2266).
- Marco base: [[eidas2-reglamento]].

> Nota: no se reproduce el articulado de la Directiva ni del acto de ejecución; esta ficha resume
> metadatos y las normas técnicas que mandata, verificadas en el texto oficial ES (EUR-Lex).

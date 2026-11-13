---
tema: Tracker de ingesta EUR-Lex — Reglamento eIDAS 2 y actos de ejecución/delegados
estado: en-progreso
fuente: norma
actualizado: 2026-11-12
responsable: (por asignar)
tags: [eur-lex, tracker, eidas2, implementing-acts, verificacion]
capa: curado
id: _tracker-eur-lex
node_type: Lista
in_force: true
provenance: { instrumento: "EUR-Lex (verificacion en texto oficial)", version: "2026-11-13", fecha_consulta: 2026-11-13 }
instrumentos:
  - { id: reg-2024-1183, eli: "eli/reg/2024/1183/oj", nombre: "eIDAS 2 (enmienda a 910/2014)" }
  - { id: reg-2024-2982, eli: "eli/reg_impl/2024/2982/oj", nombre: "Protocolos e interfaces (emision/presentacion)" }
  - { id: reg-2024-2977, eli: "eli/reg_impl/2024/2977/oj", nombre: "PID y (Q)EAA" }
  - { id: reg-2024-2979, eli: "eli/reg_impl/2024/2979/oj", nombre: "Integridad y funciones nucleo de la wallet" }
  - { id: reg-2024-2980, eli: "eli/reg_impl/2024/2980/oj", nombre: "Notificacion de wallets" }
  - { id: reg-2025-848,  eli: "eli/reg_impl/2025/848/oj",  nombre: "Registro de relying parties" }
  - { id: reg-2025-847,  eli: "eli/reg_impl/2025/847/oj",  nombre: "Suspension/retirada de la solucion de wallet" }
  - { id: reg-2026-1730, eli: "(por confirmar)", nombre: "Actualiza registro de RP (emision automatica WRPRC)" }
  - { id: reg-2026-1731, eli: "(por confirmar)", nombre: "Actualiza estandares de los 4 actos nucleo" }
---

# Tracker de ingesta EUR-Lex

Cobertura del bloque legal desde la fuente autoritativa (EUR-Lex), **verificado en texto oficial**
leyendo cada acto en el navegador (WebFetch bloquea EUR-Lex; el navegador no). Por acto: metadatos
(fecha, DOUE, ELI, estado) + los estándares/especificaciones que mandata con su artículo/anexo.

> Nota de recuperación (2026-11-12): este fichero se reconstruyó tras una sobrescritura accidental
> por un subagente. El contenido procede de las verificaciones hechas en la sesión; si algún anclaje
> fino falta, re-verificar en EUR-Lex.

Estado: `✅ verificado` · `◐ por referencia`

## Núcleo EUDI Wallet

| CELEX | Acto | Tema | ELI | Estado |
|---|---|---|---|---|
| 32024R1183 | Reg. (UE) 2024/1183 | eIDAS 2 (modifica 910/2014) | reg/2024/1183/oj | ✅ |
| 02014R0910 | Reg. (UE) 910/2014 consolidado | Texto base vigente | (consolidado) | ◐ |
| 32024R2977 | CIR 2024/2977 | PID y (Q)EAA — atributos | reg_impl/2024/2977/oj | ✅ |
| 32024R2979 | CIR 2024/2979 | Integridad y funciones núcleo | reg_impl/2024/2979/oj | ✅ |
| 32024R2980 | CIR 2024/2980 | Notificaciones y listas | reg_impl/2024/2980/oj | ✅ |
| 32024R2981 | CIR 2024/2981 | Certificación de wallets | reg_impl/2024/2981/oj | ✅ |
| 32024R2982 | CIR 2024/2982 | Protocolos e interfaces | reg_impl/2024/2982/oj | ✅ |
| 32025R0846 | CIR 2025/846 | Identity matching | reg_impl/2025/846/oj | ✅ |
| 32025R0847 | CIR 2025/847 | Reacción a brechas de seguridad | reg_impl/2025/847/oj | ✅ |
| 32025R0848 | CIR 2025/848 | Registro de relying parties | reg_impl/2025/848/oj | ✅ |
| 32025R0849 | CIR 2025/849 | Lista de wallets certificadas | reg_impl/2025/849/oj | ✅ |
| 32025R1569 | CIR 2025/1569 | (Q)EAA y EAA de sector público | reg_impl/2025/1569/oj | ✅ |
| 32025D2164 | CID 2025/2164 | Formato de Trusted List (modifica ID 2015/1505) | dec_impl/2025/2164/oj | ✅ |
| 32026R1730 | CIR 2026/1730 | Actualiza estándares del registro de RP | reg_impl/2026/1730/oj | ✅ |
| 32026R1731 | CIR 2026/1731 | Actualiza estándares de los 4 actos núcleo | reg_impl/2026/1731/oj | ✅ |
| 32026R1735 | CIR 2026/1735 | Actualiza estándares de (Q)EAA | reg_impl/2026/1735/oj | ✅ |

### Hallazgos clave (núcleo)
- **2026/1731** (15-jul-2026) reescribe el stack: fija SD-JWT VC (cl.5) + ISO-mdoc (cl.6) para el PID,
  OpenID4VC-HAIP + ISO 18013-7:2025 para presentación, Token Status List **draft-20** para revocación,
  sobre los 4 actos núcleo. **W3C VCDM NO se retira** (condicionado a nuevos perfiles). Firma PID mdoc =
  **CB-AdES** (x5u/x5t, RFC 9360); SD-JWT VC con cnf (RFC 7800) + x5t#S256. WIA/Key Attestation = JWT +
  **JAdES baseline B**, estructura por Appendix D/E de OID4VCI; batch_size vía **ETSI TS 119 472-3**.
  CTAP v2.3. Imagen facial ISO/IEC 39794-5 (desde 11-ago-2028).
- **2024/2979**: Annex IV firma — PAdES EN 319 142-1 (obligatorio; v1.1.1→**v1.2.1** por 1731); opcionales
  XAdES EN 319 132-1, JAdES TS 119 182-1 v1.2.1, CAdES EN 319 122-1 v1.3.1, ASiC EN 319 162-1/-2; CSC API
  v2.0. Annex I (secure element) GSMA SAM.01 + GlobalPlatform SCP03/SCP11/OMAPI. Annex V WebAuthn L2.
  Annex II original = ISO 18013-5:2021 + VCDM 1.1 (reemplazado por 1731).
- **2024/2982**: Annex ORIGINAL = solo ISO 18013-5:2021 + ISO TS 18013-7:2024; **OpenID4VP/HAIP entró por
  2026/1731** (Annex XI → aplica **TS 119 472-3 V1.1.1 (2026-03)**, con GEN-REQ-4.1-05 y su NOTE = Void).
  → el PID/EAA Provider soporta **al menos un** grant (TS 119 472-3 GEN-REQ-4.1-04); la Wallet, ambos.
- **2024/2980**: único estándar por número = **IETF RFC 3647** (certs de registradores/wallet/PID/WRPAC).
  No cita TS 119 612 por número; el formato de lista lo fija **CID 2025/2164** (→ TS 119 612 **v2.4.1**,
  interpretación QC vía **EN 319 412-5**; aplica desde 29-abr-2026).
- **2024/2977**: PID atributos (ISO 3166-1/-2:2020, ISO/IEC 5218, ISO 19794-5/39794, RFC 5322); persona
  jurídica EUID/LEI/EORI. Encoding original ISO 18013-5 + VCDM 1.1 → 1731. Enrolamiento LoA alto (2015/1502).
- **2024/2981**: certificación — EN ISO/IEC 17065:2012, ISO/IEC 17021-1:2015, EN ISO/IEC 15408-3:2022 @
  AVA_VAN.5, EN ISO/IEC 27001:2022, EUCC (Reg. 2024/482), Reg. 2019/881 (CSA), SOG-IS.
- **2025/848 (+ 2026/1730)**: RFC 7519/8392 (WRPRC), OpenAPI v3, ISO 3166-1. Certs: original EN 319 411-1
  v1.4.1 NCP → **2026/1730**: WRPAC = **TS 119 411-8 v1.1.1 (2025-10)**, WRPRC = **TS 119 475 v1.2.1
  (2026-03)**, WRPRC emitido automáticamente.
- **2025/1569 (+ 2026/1735)**: Annex I = **ETSI EN 319 401 v3.1.1** → **2026/1735** sube a **TS 119 471
  v1.1.1** + **EN 319 401 v3.2.1**, ECCG crypto, FIPS 140-3, ISO/IEC 15408:2022, EUCC; verificación de
  fuentes auténticas = **ETSI TS 119 478 v1.1.1**. Annex II formato = Annex II de 2024/2979.
- **2025/846** identity matching (procedimental; usa datasets de 2024/2977 y 2015/1501). **2025/847**
  brechas (NIS2/CSA/CRA + CIRAS ENISA). **2025/849** lista de wallets certificadas (procedimental).
- **2024/1183** (eIDAS 2): ley marco (wallet, dashboard, ZKP, Trust Mark, servicios cualificados QEAA/
  firma-sello remoto/archivo/ledger). **910/2014** consolidado queda por referencia (no aporta nº propios).

## Paquete 2025–2026 adicional (ingerido por subagente desde PDF ES)

| CELEX | Acto | Tema | Normas |
|---|---|---|---|
| 32025R1566 | 2025/1566 | Verificación de identidad para cert. cualif./QEAA (Art. 24.1c) | ETSI TS 119 461 V2.1.1; EN 319 401 |
| 32025R2160 | 2025/2160 | Gestión de riesgos de servicios de confianza NO cualificados (Art. 19bis.2) | EN 319 401; NIS2 / ENISA |
| 32026R0798 | 2026/798 | Remote onboarding a la wallet (eID sustancial + proc. = alto, Art. 5bis.24) | TS 119 461 V2.1.1; EN 319 401; 2015/1502 |
| 32025L2205 | Dir. 2025/2205 | Directiva permiso de conducción (base del mDL; deroga 2006/126/CE) | Serie ISO/IEC 18013; delega mDL → 2026/2266 |
| 32026R2266 | 2026/2266 | Permiso de conducción móvil (mDL): ISO-mdoc | ISO-mdoc (Annex II 2024/2979); ISO 18013-5:2021; TS 119 412-6 |

Nota: 2025/1943 y 2025/1945 (normas de ref. de certs cualificados / validación) pertenecen a la rama de
servicios de confianza — ver sección siguiente. Ficha del mDL: [[permiso-conduccion-movil-mdl]].

## Rama de servicios de confianza cualificados eIDAS 2 (paquete 2025) — verificado en EUR-Lex (ES)
Actos de "presunción de cumplimiento" (Art. correspondiente de 910/2014) que fijan normas ETSI por
servicio. **Adyacentes a la EUDI Wallet, no del stack de wallet.** Todos In force. Normas de referencia:

| CELEX | Acto | Servicio (base jurídica) | Normas ETSI de referencia |
|---|---|---|---|
| 32025R1942 | 2025/1942 | Validación cualificada de QES/QeSeal (Art. 33.2/40) | **TS 119 441 v1.2.1** + TS 119 172-4 v1.1.1; TS 119 101, EN 319 401 v3.1.1, EN 319 102-1 v1.4.1, TS 119 102-2 v1.4.1, EN 319 411-1/-2, TS 119 612 v2.3.1; ISO 15408:2022, FIPS 140-3, EUCC |
| 32025R1943 | 2025/1943 | Normas de ref. de certs cualificados de firma y sello (Art. 28.6/38.6) | EN 319 412-1 v1.6.1/-2 v2.4.1/-3 v1.3.1/-5 v2.5.1; 319 411-1 v1.5.1/-2 v2.6.1; EN 319 401; RFC 5280; ISO 15408:2022; FIPS 140-3 |
| 32025R1945 | 2025/1945 | Validación de firmas/sellos cualif. y avanzados sobre cert cualif. (Arts. 32/32bis/40/40bis) | EN 319 102-1 v1.4.1; TS 119 102-2 v1.4.1; TS 119 101 v1.1.1; TS 119 172-1/-4 v1.1.1; TS 119 612 v2.3.1 |
| 32025R1567 | 2025/1567 | Firma/sello remoto en servidor (Art. 29bis.2/39bis) | **TS 119 431-1 v1.3.1** (política EUSPv2 Annex A) + EN 319 401 |
| 32025R1929 | 2025/1929 | Sellado de tiempo cualificado (Art. 42.2) | **EN 319 421 v1.3.1** + **EN 319 422 v1.1.1** + EN 319 401; ISO 15408, FIPS 140-3 |
| 32025R1944 | 2025/1944 | Entrega electrónica registrada cualificada QERDS (Art. 44) | **EN 319 521 v1.1.1** + **EN 319 522-1/-2/-3/-4-1/-4-2/-4-3**; EN 319 401, EN 319 411-1 v1.5.1 |
| 32025R1946 | 2025/1946 | Conservación cualificada de QES/QeSeal (Art. 34.2/40) | **TS 119 511 v1.1.1** + TS 119 172-4; EN 319 401, TS 119 612, EN 319 102-1, TS 119 101 |
| 32025R2530 | 2025/2530 | Requisitos horizontales de QTSP (Art. 24.5) — acto paraguas | remite a los actos hermanos de esta rama |
| 32025R2531 | 2025/2531 | Libros mayores electrónicos cualificados / ledgers (Art. 45terdecies.3) | EN 319 401; CAdES EN 319 122-1 v1.3.1, XAdES EN 319 132-1 v1.3.1, JAdES TS 119 182-1 v1.2.1 |
| 32025R2532 | 2025/2532 | Archivo electrónico cualificado (Art. 45undecies.2) | EN 319 401; EN 319 421 v1.3.1 (2025-07) |

**ETSI nuevas que referencian (NO ingeridas; rama trust-services, no wallet):** TS 119 441 (validación),
EN 319 421 / EN 319 422 (timestamping), EN 319 521 / EN 319 522-x (registered delivery), TS 119 511
(preservation). El resto (EN 319 401/102-1/122-1/132-1/411-1/-2, TS 119 182-1/172-1/172-4/119 612, 101,
102-2) ya están en el corpus. EUCC (2024/482 + 2024/3144), ISO/IEC 15408:2022 y FIPS 140-3 transversales.

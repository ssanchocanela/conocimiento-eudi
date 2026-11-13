---
tema: ARF v3.0.0 — Main Document (documento principal)
estado: borrador          # borrador | revisado | curado
fuente: "norma: EUDI Wallet ARF v3.0.0 — Main Document (eudi.dev/3.0.0)"
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, eidas2, wallet, roles, trust, openid4vci, openid4vp, mdoc, overview]
capa: curado             # interno | curado
id: arf-main-document
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: arf-vision-general }
  - { tipo: referencia, destino: arf-referencias-normativas }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: implementing-acts-mapa }
  - { tipo: referencia, destino: arf-roles-ecosistema }
  - { tipo: referencia, destino: arf-modelo-confianza }
  - { tipo: referencia, destino: arf-flujos-emision-presentacion }
  - { tipo: referencia, destino: openid4vci }
  - { tipo: referencia, destino: openid4vp }
  - { tipo: referencia, destino: dcql }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: iso-18013-7-presentacion-online }
---

# ARF v3.0.0 — Main Document (documento principal)

## En una frase
El *Main Document* del ARF v3.0.0 es la parte narrativa (informativa, no vinculante) del Architecture and Reference Framework: describe en 11 secciones qué es la EUDI Wallet, quiénes intervienen (roles del ecosistema), cómo se estructura técnicamente, qué formatos y protocolos usa, y cómo se establece la confianza de punta a punta; los requisitos obligatorios viven en el Annex 2 (HLRs) y, jurídicamente, en los actos de ejecución.

## Contexto / dónde encaja
- Es la "puerta de entrada" al ARF. Explica la arquitectura detrás de los *High-Level Requirements* del Annex 2, guía una implementación armonizada y da soporte a la reference implementation. Ver la visión general del ARF completo en [[arf-vision-general]] y los estándares que referencia en [[arf-referencias-normativas]].
- **Estatus normativo:** el Main Document es **informativo y no vinculante**. No sustituye al Reglamento ni a sus actos de ejecución/delegados, que son "los únicos requisitos obligatorios". Refleja el estado de trabajo del *European Digital Identity Cooperation Group* y se actualiza con el tiempo. Ver [[eidas2-reglamento]] e [[implementing-acts-mapa]].
- Versión: el sitio oficial muestra **v3.0.0, publicada 21/07/2026** (la ficha de visión general la data 2026-07-23 por el tag del repo; es la misma release). La URL `https://eudi.dev/3.0.0/` resuelve correctamente; `https://eudi.dev/latest/` apunta también a la 3.0.0.
- Secciones densas extraídas a ficha propia: roles [[arf-roles-ecosistema]], modelo de confianza [[arf-modelo-confianza]], flujos de emisión y presentación [[arf-flujos-emision-presentacion]].

## Cómo funciona (lo real, no la teoría)

### Las 11 secciones del Main Document
1. **Introduction** — propósito, ámbito, contexto legal (eIDAS 2 + CIR), audiencia (providers, Wallet Providers, Relying Parties, CABs, Supervisory Bodies), estatus informativo y estructura del documento.
2. **EUDI Wallet functionalities** — cuatro familias de funciones: identificación/autenticación, intercambio de atributos mediante atestaciones, firma electrónica cualificada, y seudónimos. Incluye casos de uso (PID, mDL, pagos SCA, representación de otra persona, salud/educación/viaje).
3. **Roles within the EUDI Wallet ecosystem** — define ~20 roles (User, Wallet Provider, PID Provider, QEAA/PuB-EAA/EAA Provider, Relying Party y su jerarquía, Registrar, Access CA, provider de registration certificates, Trusted List/LoTE provider, CAB, NAB, Supervisory Body, Authentic Source, Intermediary, QESRC Provider, Attestation Scheme Provider...). Detalle en [[arf-roles-ecosistema]].
4. **High-level architecture** — principios de diseño (user-centricity, accesibilidad, interoperabilidad, privacy/security by design), arquitectura de referencia (Wallet Unit, Wallet Instance, WSCA/WSCD, keystores), interfaces (emisión PID/atestación sobre OpenID4VCI, presentación, firma remota), flujos de presentación (proximidad ISO 18013-5; remoto mismo-dispositivo y cross-device con W3C Digital Credentials API), tipos de arquitectura WSCD (remote/local external/internal/native) y diagramas de estado.
5. **Data model and data exchange protocols** — PID y EAA como atestaciones con atributos + metadatos + prueba; formatos ISO/IEC 18013-5 (mdoc, CBOR, proximidad) y SD-JWT VC (JSON, remoto); W3C VCDM opcional; selective disclosure por hashes salteados; emisión OpenID4VCI (perfil HAIP), presentación OpenID4VP (HAIP)/ISO 18013-5/ISO 18013-7; Attestation Rulebooks (PID, mDL) y catálogos de atributos y de schemes.
6. **Trust model** — cómo se establece, mantiene, valida y gestiona la confianza a lo largo del ciclo de vida de cada entidad (Wallet Provider, PID/Attestation Provider, Relying Party, Wallet Unit y de las propias PID/atestaciones). Trust anchors en Trusted Lists (QTSP) y LoTEs (resto), access certificates + registration certificates, WIA/KA, revocación. Detalle en [[arf-modelo-confianza]].
7. **Wallet Solution Certification and Risk Management** — certificación en dos fases (esquemas nacionales transitorios hasta fin 2026 → esquema CSA armonizado), evaluación por CABs contra CIR 2024/2981 siempre a nivel de garantía **Alto**, registro de riesgos común (R1–R14, SR1–SR3, TT1–TT5) y el FCAF (conformance funcional, no ciberseguridad).
8. **Accessibility** — requisitos de accesibilidad de la wallet.
9. **Document development** — cómo se desarrolla/mantiene el propio documento (proceso de drafting, Discussion Papers).
10. **References** — 10.1 lista los actos de ejecución (CIR) y las referencias normativas. Ver [[arf-referencias-normativas]].
11. **Annexes** — remite a los anexos (Annex 1 Definitions, Annex 2 HLRs, Annex 3 Rulebooks, Annex 5 Design Guides).

### Actores / roles (resumen end-to-end)
- **Usuario** controla la Wallet Unit; recibe, guarda y presenta PID y atestaciones, firma y genera seudónimos.
- **Wallet Provider** ofrece la Wallet Solution certificada; emite WIA (Wallet Instance Attestation) y KA (Key Attestation) a la Wallet Unit; está en el **Wallet Provider LoTE** publicado por la Comisión.
- **PID Provider** verifica la identidad a LoA Alto y emite el PID. Sus trust anchors van en un **LoTE** (tras notificación del Estado Miembro).
- **(Q)EAA / PuB-EAA / EAA Provider** emiten atestaciones. QEAA (QTSP) → **Trusted List**; PuB-EAA → LoTE; EAA no cualificada → no listada por la Comisión (el Rulebook define cómo obtener el trust anchor).
- **Relying Party** pide atributos; se autentica ante la Wallet Unit con **access certificate** (emitido por una **Access CA**) y declara su alcance con **registration certificate** (emitido por un *provider of registration certificates*). Ambos certificados comparten identificadores. La RP no está en ninguna lista propia.
- **Registrar** registra a providers y Relying Parties y asigna identificadores únicos UE.
- **CAB / NAB / Supervisory Body** forman la cadena de supervisión (NAB acredita CABs, CABs certifican wallets/auditan QTSPs, Supervisory Bodies revisan el ecosistema).
- **Comisión Europea** publica el Wallet Provider LoTE, incluye PID/PuB-EAA providers notificados y gestiona el contenido dinámico del Trust Mark.

### Modelo de confianza (end-to-end, resumen)
- Interoperabilidad para PID, QEAA y PuB-EAA se apoya en **PKI X.509** (RFC 5280 / RFC 3647); EAA no cualificadas pueden usar otros mecanismos.
- **Antes de emitir**, la Wallet Unit autentica al provider (access cert + registration cert + trust anchors + estado). **El provider** valida la Wallet Unit (firmas de WIA/KA contra el trust anchor del Wallet Provider en la Trusted List, propiedades del WSCA/WSCD, binding de clave, revocación) y autentica al usuario (PID → LoA Alto).
- **En presentación**, la Wallet Unit autentica a la Relying Party Instance (cadena del access cert hasta un trust anchor del Access CA LoTE + revocación), comprueba el registration cert y el alcance de atributos, y pide aprobación explícita del usuario. La **Relying Party** valida la firma del emisor contra el trust anchor del LoTE/Trusted List, revocación, y el **device binding** (mdoc authentication en ISO 18013-5 / key binding en SD-JWT VC). Detalle en [[arf-modelo-confianza]].

### Flujos clave
- **Emisión (OpenID4VCI, perfil HAIP):** PID e interfaces de atestación sobre OpenID4VCI. Ver [[openid4vci]] y el detalle en [[arf-flujos-emision-presentacion]].
- **Presentación remota (OpenID4VP, perfil HAIP):** sobre custom URI scheme o W3C Digital Credentials API. Ver [[openid4vp]] y [[dcql]].
- **Presentación en proximidad (mdoc):** ISO/IEC 18013-5 sobre NFC/BLE/Wi-Fi Aware, con setup por QR o NFC. Ver [[iso-18013-5-mdoc-mdl]].
- **Presentación remota con mdoc:** ISO/IEC 18013-7 con Digital Credentials API. Ver [[iso-18013-7-presentacion-online]].

## Qué dice la norma vs qué hacemos nosotros
- El Main Document es el *mapa*; lo obligacional está en el Annex 2 (HLRs) y en los CIR. Al cruzar nuestra plataforma (EUDIPLO, CEBSI, issuer) conviene validar contra los HLRs, no solo contra la narrativa.
- La verificación del **registration certificate** por la Wallet Unit solo aplica **24 meses tras la entrada en vigor del CIR 2024/2982 modificado** (§6.6.2) — relevante para no exigirlo prematuramente en implementaciones.
- La verificación de **revocación por parte de la Relying Party** es *recomendada, no obligatoria* para atestaciones no-PID; device binding es **obligatorio para PID y ISO 18013-5**, solo **recomendado para SD-JWT VC**.

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El sitio llama **WIA (Wallet Instance Attestation)** y **KA (Key Attestation)** a lo que versiones/discusiones previas llamaban "Wallet Trust Evidence (WTE)". Ojo al mapear nomenclatura antigua.
- El botón "Read the Main Document" de la home apunta a `architecture-and-reference-framework-main/`, no a `main/`; la navegación de capítulos sí usa `main/NN-.../`.
- La sección 5 **no menciona DCQL** explícitamente (usa "OpenID4VP + HAIP"); DCQL aparece en la spec de OpenID4VP, no en el Main Document.
- La KA se presenta **una sola vez**; la WIA tiene validez técnica corta (<24 h) con periodo de mantenimiento de revocación más largo.
- Wallet-to-wallet (§6.6.4) es **solo proximidad**, con roles Holder/Verifier y Wallet Units verificadoras rate-limited.

## Preguntas abiertas / sin confirmar
- Cruce exacto de cada componente nuestro contra los HLRs del Annex 2 v3.0.0 (pendiente).
- Soporte real de los casos de uso de seudónimos C y D (la propia norma dice que el soporte es "parcial" y falta especificación).
- Estado de implementación de la W3C Digital Credentials API en navegadores/OS (sigue siendo Working Draft según la norma).

## Referencias
- Fuente oficial (home): https://eudi.dev/3.0.0/
- Main Document (índice): https://eudi.dev/3.0.0/main/
- 1 Introduction: https://eudi.dev/3.0.0/main/01-introduction/
- 2 EUDI Wallet functionalities: https://eudi.dev/3.0.0/main/02-eudi-wallet-functionalities/
- 3 Roles: https://eudi.dev/3.0.0/main/03-roles-within-the-eudi-wallet-ecosystem/
- 4 High-level architecture: https://eudi.dev/3.0.0/main/04-high-level-architecture/
- 5 Data model and data exchange protocols: https://eudi.dev/3.0.0/main/05-data-model-and-data-exchange-protocols/
- 6 Trust model: https://eudi.dev/3.0.0/main/06-trust-model/
- 7 Certification and Risk Management: https://eudi.dev/3.0.0/main/07-wallet-solution-certification-and-risk-management/
- 8 Accessibility: https://eudi.dev/3.0.0/main/08-accessibility/
- 9 Document development: https://eudi.dev/3.0.0/main/09-document-development/
- 10 References: https://eudi.dev/3.0.0/main/10-references/
- 11 Annexes: https://eudi.dev/3.0.0/main/11-annexes/
- Material interno relacionado: [[arf-vision-general]], [[arf-roles-ecosistema]], [[arf-modelo-confianza]], [[arf-flujos-emision-presentacion]]
- Personas que saben de esto: "(por asignar)"

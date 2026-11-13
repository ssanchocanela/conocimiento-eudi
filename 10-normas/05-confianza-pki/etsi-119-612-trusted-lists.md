---
tema: ETSI TS 119 612 — Trusted Lists
estado: revisado
fuente: norma
version_norma: ETSI TS 119 612 v2.4.1 (2025-08)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, trusted-list, lotl, etsi, 119612, eidas, xades]
capa: curado
id: etsi-119-612-trusted-lists
node_type: Estandar
in_force: true
provenance: { instrumento: "ETSI TS 119 612 v2.4.1 (2025-08)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: etsi-319-401 }
  - { tipo: referencia, destino: etsi-319-411-1 }
  - { tipo: referencia, destino: etsi-319-411-2 }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
---

# ETSI TS 119 612 — Trusted Lists

## En una frase
Define la **plantilla común y el modo armonizado** en que un operador de esquema (TLSO)
publica el estado —y el historial de estados— de los servicios de confianza de los TSP,
de forma firmada, para que cualquier parte usuaria pueda determinar si un servicio es (o
fue) cualificado y cuáles son sus trust anchors.

## Contexto / dónde encaja
Es la base técnica de las **Trusted Lists (TL)** nacionales y de la **LOTL** (List Of
Trusted Lists) que mantiene la Comisión Europea. Sobre este formato se apoya todo el
modelo de confianza de eIDAS y, por extensión, de EUDI (ver [[modelo-confianza-eudi]]).
Un verificador/wallet descarga la TL del Estado miembro, valida su firma y de ella obtiene
los trust anchors de emisores/servicios. Las políticas de los TSP listados se definen en
[[etsi-319-401]] y [[etsi-319-411-1]]/[[etsi-319-411-2]]; los perfiles de certificado en
[[perfiles-certificado-etsi]].

## Alcance (clause 1)
> "The present document specifies [...] a common template and a harmonized way for a
> Trusted List Scheme Operator (TLSO) to provide information about the status and status
> history of the trust services from Trust Service Providers (TSPs)" (Introduction).

Cubre dos contextos: el legislativo de la UE (Reg. (UE) 910/2014) y el de terceros países
u organizaciones internacionales que deseen emitir TL conformes (reconocimiento mutuo).

## Estructura (lo que un consumidor lee)
Una TL tiene cuatro componentes en relación estructurada: **scheme information** (cláusula
5.3), **TSP information** (5.4), **service information** (5.5) y la **firma**. Campos clave:
- `TSLType` (5.3.3): distingue `CClist` (TL nacional) de `EUlistofthelists` (la LOTL) —
  URIs bajo `http://uri.etsi.org/TrstSvc/TrustedList/TSLType/...`.
- `Service type identifier` (5.5.1): tipo de servicio (p.ej. CA/QC, OCSP, TSA...).
- `Service current status` (5.5.4): `.../Svcstatus/granted` o `.../withdrawn` (régimen
  Reg. 910/2014), más valores históricos (`undersupervision`, `supervisionceased`,
  `accredited`, etc.).
- `Next update` (5.3.15), `List issue date and time` (5.3.14), `Pointers to other TSLs`
  (5.3.13, usado por la LOTL para apuntar a las TL nacionales).

## Requisitos normativos clave (lo que un validador comprueba)
- **Firma de la TL** (cláusula 5.7.2):
  > "The trusted list shall be digitally signed by the 'Scheme operator name' [...] The
  > format of the digital signature shall be XAdES-B-B as defined by ETSI EN 319 132-1".
  La clave de firma debe cumplir el requisito de seguridad de **al menos 3 años de uso**.
- **Certificado del operador** (5.7.2):
  > "The Scheme Operator's digital signature certificate shall be conformant to the
  > following restrictions: The Issuer shall be the TLSO itself (i.e. a self-signed
  > certificate) or a TSP trust service listed in the TL".
- **Cálculo de la firma** (5.7.3): "All fields of the TL except the signature value itself
  shall be included in the calculation of the digital signature" — es decir, se firma todo
  el documento.
- **Identidad digital del servicio = trust anchor** (cláusula 5.5.3, `Service digital
  identity`): "This field shall be present." Con PKI, lleva uno o más `X509Certificate`
  en Base64 (y opcionalmente `X509SubjectName`, `KeyValue`, `X509SKI`); el identificador
  "shall be a public key associated with the TSP service and used to verify the
  authenticity of the provided service". De aquí extrae el wallet/verifier sus anchors.
- **Autenticación de la LOTL**: cada TL nacional la firma/sella su TLSO; el certificado de
  verificación se incluye en la LOTL tras notificación a la CE, y la integridad de la LOTL
  se ancla en los **digests publicados en el DOUE** (Introduction).
- **Rechazo por extensión crítica desconocida** (cláusula 5.3.17 y sig.): "A system using
  TLs shall reject the TL if it encounters a critical extension it" no reconoce.

## Qué dice la norma vs qué hacemos nosotros
- La norma define **el formato XML firmado**; nosotros (verifier/wallet) somos
  **consumidores**: cargamos los trust anchors derivados de la `Service digital identity`
  en la config de confianza del motor.
- EUDI reutiliza el patrón TL/LOTL y añade listas específicas de roles del ecosistema
  wallet. La estructura que espera cada motor puede no ser el XML TS 119 612 literal, sino
  una proyección/JSON (p.ej. `trust_lists`) — ver gotchas.

## Qué acto/ARF la referencia
- **Decisión de Ejecución (UE) 2025/2164 (27-oct-2025)** actualiza la referencia del
  formato de las TL de los Estados miembros a **v2.4.1 (2025-08)** (antes v2.1.1, 2015-07),
  añadiendo soporte a los nuevos servicios cualificados del Reg. (UE) 2024/1183 (gestión
  remota de QSCD, libros electrónicos cualificados, etc.).

## Gotchas / cadáveres
- La TL de eIDAS se firma con **XAdES-B-B** (no XAdES-T/-LT): no esperes sello de tiempo
  embebido; la frescura se gestiona por `Next update` + re-descarga.
- No confundir el **XML TS 119 612** de eIDAS con las **trust lists internas** que consume
  un motor EUDI (formato propio). El `shape` esperado es causa frecuente de fallos (nota
  CEBSI: `trust_lists shape` en el verifier-mdoc).
- Hay tiendas de estándares que aún muestran v2.1.1 como "current": están desactualizadas
  frente a la Decisión 2025/2164.

## Preguntas abiertas / sin confirmar
- Si nuestro despliegue consume directamente TL XML TS 119 612 o una proyección propia.
- Qué subcomponentes de la serie (p.ej. TS 119 612-2 / TS 119 614-x) aplican a conformidad.

## Referencias
- Fuente oficial: ETSI TS 119 612 v2.4.1 (2025-08), "ESI; Trusted Lists".
  https://www.etsi.org/deliver/etsi_TS/119600_119699/119612/
- CID (UE) 2025/2164 (referencia a v2.4.1): https://eur-lex.europa.eu/eli/dec_impl/2025/2164/oj
- EU Trusted List Manager / TLSO: https://ec.europa.eu/digital-building-blocks/sites/display/TLSO/
- Fichas relacionadas: [[modelo-confianza-eudi]], [[etsi-319-401]], [[etsi-319-411-1]].
- Material interno: notas CEBSI (trust_lists shape en verifier-mdoc).
- Personas que saben de esto: "(por asignar)".

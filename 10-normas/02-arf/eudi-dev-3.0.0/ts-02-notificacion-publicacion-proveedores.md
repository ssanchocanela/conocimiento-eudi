---
tema: TS2 - Notificación y publicación de información de Proveedores
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS2)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts2, proveedores, notificacion, api, trusted-lists, etsi]
capa: curado
id: ts-02-notificacion-publicacion-proveedores
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS2)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-05-formatos-api-registro-rp }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: implementing-acts-mapa }
---

# TS2 - Specification of systems enabling the notification and subsequent publication of Provider information

## En una frase
Define el modelo de datos, el sistema de notificación y la API para que los Estados miembros notifiquen a la Comisión Europea los proveedores del ecosistema EUDI, y para que la Comisión los publique en listas.

## Contexto / dónde encaja
Technical Specification del ARF v3.0.0. Base de la capa de confianza de proveedores; alimenta las listas publicadas que luego consumen registros y wallets. Relacionada con [[ts-05-formatos-api-registro-rp]] (registro de RP), [[etsi-119-612-trusted-lists]] y [[access-certificates-y-registros]]. Marco legal en [[eidas2-reglamento]] / [[implementing-acts-mapa]].

## Cómo funciona (lo real, no la teoría)
Versión 1.0 (2026-01-25, final); actualización editorial 1.0.1 (2026-01-30). Cubre cinco tipos de proveedor:
1. Registradores y Registros de Wallet-Relying Parties.
2. Wallet Providers (incl. mecanismos de validación de Wallet Unit).
3. Proveedores de PID.
4. Proveedores de certificados de acceso de WRP.
5. Proveedores PubEAA (atestaciones del sector público).

Fuera de alcance: notificación de esquemas eID, CAB, organismos de supervisión, SPOC, y notificación de QTSP / Trusted Lists.

**Modelo de datos:** clase base `LegalEntity` (persona física/jurídica, código de país, identificadores, contacto, webs) extendida por `Provider` (`providerType`, `policy`, `x5c`). Cada subtipo añade atributos (p.ej. `WalletProvider`→wallet solutions; `PIDProvider`→nombre emisor PID; `PubEEAProvider`→ley habilitante `establishedBy`, docs de evaluación de conformidad). Políticas e identificadores tipados por URI (EORI, LEI, EUID, VATIN, TIN, Excise). Servicios de confianza con campos ETSI TS 119 612 (estado, fecha, cadenas X.509).

**Workflow:** los Estados miembros envían datos a la Comisión, que los publica como listas (CIR 2024/2980 y ETSI TS 119 602). Tres interfaces: API, interfaz web para representantes autorizados, y endpoint público de las listas publicadas.

**API (`/v1/...`):** `GET /v1/providers` (con filtros), `POST /v1/{country}/providers`, y `GET/PUT/DELETE /v1/{country}/providers/{providerId}`. `PUT` requiere `ETag` previo (evita conflictos concurrentes). Métodos de escritura restringidos a clientes autenticados y autorizados (detalles fuera de alcance).

## Qué dice la norma vs qué hacemos nosotros
Pendiente de mapear. Relevante para cómo se descubren PID Providers y Wallet Providers en nuestro despliegue.

## Gotchas / cadáveres
- Recomendaciones de seguridad operativa: cifrado de transporte estado del arte (CIR 2024/2980 Anexo II 1(b)), DDoS protection, CDN, API gateway con rate limiting, WAF, caching de GET, segmentación de red.
- Inconsistencias editoriales en la spec: `establishedBylaw` vs `establishedByLaw`; `PubEEAProvider` vs `PubEAAProvider`; markup roto en la lista `providerType`; algunos enlaces apuntan a issues de GitHub no relacionados.

## Preguntas abiertas / sin confirmar
- Mecanismo concreto de autenticación/autorización de los métodos de escritura (declarado fuera de alcance).

## Estándares referenciados
- Legal: Reglamento (UE) 910/2014 (eIDAS, múltiples artículos); CIR (UE) 2024/2980, 2025/1569, 2025/848, 2024/2977, 2024/2979, 2024/2982; GDPR 2016/679; reglamentos de identificadores (LEI 2022/1860, EORI 1352/2013, EUID 2020/2244 y 2021/1042); VAT 2006/112/CE; Excise 389/2012.
- ETSI: EN 319 401 (cl. 6.1, 6.2); [[etsi-119-612-trusted-lists]] TS 119 612 (cl. 5.4.2, 5.5.x); TS 119 602 (listas de entidades de confianza).
- ISO/ITU: ISO 3166-1; ISO 8601-1; ISO 17442-1 (LEI); ISO/IEC 29100; ITU-T X.520.
- IETF: RFC 1738, 2046, 2806, 3647, 3986, 5280, 5322, 7515 (`x5c`).
- Otros: OpenAPI (Anexo A.2); SEMIC Style Guide 1.0.0 y Core Business Vocabulary 2.2.0; ELI; JSON Schema (A.1); XML Schema (A.3, informativo).

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts2-notification-publication-provider-information/
- Repositorio fuente: `docs/technical-specifications/ts2-notification-publication-provider-information.md`
- Material interno relacionado: [[eidas2-reglamento]], [[implementing-acts-mapa]], [[etsi-119-612-trusted-lists]], [[ts-05-formatos-api-registro-rp]]

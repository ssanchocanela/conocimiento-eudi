---
tema: Perfiles de certificado ETSI (EN 319 412-x) — índice
estado: revisado
fuente: norma
version_norma: EN 319 412-1 v1.6.1; EN 319 412-2 v2.4.1; EN 319 412-3 v1.3.1
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [pki, certificados, etsi, 319412, perfiles, indice, eudi]
capa: curado
id: perfiles-certificado-etsi
node_type: Concepto
in_force: true
provenance: { instrumento: "EN 319 412-1 v1.6.1; EN 319 412-2 v2.4.1; EN 319 412-3 v1.3.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-319-412-1 }
  - { tipo: referencia, destino: etsi-319-412-2 }
  - { tipo: referencia, destino: etsi-319-412-3 }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: modelo-confianza-eudi }
---

# Perfiles de certificado ETSI (EN 319 412-x) — índice

## En una frase
La serie **ETSI EN 319 412** define **cómo debe estar estructurado un certificado X.509**
(campos, extensiones, `keyUsage`, naming, QCStatements) según a quién se emite. Esta ficha es
el **índice**: remite a las tres fichas de detalle, una por parte.

## Mapa de la serie
| Parte | Alcance | Versión | Ficha de detalle |
|-------|---------|---------|------------------|
| **412-1** | Overview + estructuras comunes (semantics identifiers, validity assured) | V1.6.1 (2025-06) | [[etsi-319-412-1]] |
| **412-2** | Perfil de certificado para **personas físicas** | V2.4.1 (2025-06) | [[etsi-319-412-2]] |
| **412-3** | Perfil de certificado para **personas jurídicas** | V1.3.1 (2023-09) | [[etsi-319-412-3]] |
| 412-4 | Certificados de sitio web (TLS) | — | (sin ficha) |
| 412-5 | QCStatements (declaraciones de cualificación) | — | (sin ficha, pendiente) |

Notación de requisitos (definida en la Parte 1): prefijos `GEN` / `NAT` / `LEG` / `WEB` / `QCS`.

## Cómo encaja (perfil vs política)
Dos capas complementarias que no hay que confundir:
- **EN 319 412-x (perfil de certificado):** *qué campos/extensiones lleva el certificado* →
  esta serie (fichas de detalle arriba).
- **EN 319 411-x (política del TSP):** *cómo opera y qué garantiza la CA* (niveles NCP / NCP+ /
  LCP, requisitos de certificados cualificados). No tiene fichas de detalle propias todavía;
  resumen abajo.

Ambas sostienen los certificados que aparecen en las trusted lists
([[etsi-119-612-trusted-lists]]) y los certificados de acceso/registro de EUDI
([[access-certificates-y-registros]]). Ver el conjunto en [[modelo-confianza-eudi]].

## EN 319 411-x (política del TSP) — resumen breve
- **Parte 1**: requisitos generales de política para TSP que emiten certificados (niveles
  NCP / NCP+ / LCP...). Última publicada v1.5.1 (2025-04); los actos suelen **congelar una
  versión concreta**.
- **Parte 2**: requisitos adicionales para TSP que emiten **certificados cualificados** (QCP),
  v2.6.1 (2025-06). Se evalúa junto con la Parte 1.
- CIR (UE) 2025/848 exigía originalmente, para los certificados de acceso (WRPAC), políticas
  **NCP de EN 319 411-1 v1.4.1 (2023-10)** (Anexos IV/V); la **enmienda 2026/1730** actualiza
  los anclajes (WRPAC → TS 119 411-8 v1.1.1; WRPRC → TS 119 475 v1.2.1) y la emisión automática
  del WRPRC. Detalle en [[access-certificates-y-registros]].

## Uso en EUDI / qué acto las referencia
- Los perfiles **-2 (física)** y **-3 (jurídica)** son el perfilado X.509 común reutilizado por
  los certificados de emisores (PID/EAA), verificadores y componentes del wallet, y por el
  paquete de trust de relying parties (CIR (UE) 2025/848 + enmienda 2026/1730). El anclaje
  exacto parte-por-parte y versión-por-versión se detalla en cada ficha.

## Gotchas / cadáveres
- **Versión fijada por ley ≠ última publicada**: usa la versión que exija la norma aplicable,
  no "la más nueva".
- **Perfil (-2/-3) vs política (411-x)** son cosas distintas: un certificado puede cumplir el
  perfil y no la política exigida, o al revés.
- Persona física (-2) vs jurídica (-3): el -3 es un **perfil delta** sobre el -2; elegir mal el
  perfil/semantics identifier produce certificados que no validan en el rol esperado.

## Preguntas abiertas / sin confirmar
- Versión de EN 319 412-5 (QCStatements) aplicable en EUDI — (sin confirmar).
- Si procede crear fichas de detalle para EN 319 411-1/-2 y para 412-4/-5.
- Qué perfil/nivel aplica exactamente a los certificados de nuestros emisores en despliegue.

## Referencias
- Fichas de detalle: [[etsi-319-412-1]], [[etsi-319-412-2]], [[etsi-319-412-3]].
- ETSI EN 319 412-1 v1.6.1 (2025-06):
  https://www.etsi.org/deliver/etsi_EN/319400_319499/31941201/
- ETSI EN 319 412-2 v2.4.1 (2025-06):
  https://www.etsi.org/deliver/etsi_EN/319400_319499/31941202/
- ETSI EN 319 412-3 v1.3.1 (2023-09):
  https://www.etsi.org/deliver/etsi_EN/319400_319499/31941203/
- ETSI EN 319 411-1 v1.5.1 (2025-04) y EN 319 411-2 v2.6.1 (2025-06) — política del TSP.
- CIR (UE) 2025/848 (+ enmienda 2026/1730): https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj
- Relacionadas: [[modelo-confianza-eudi]], [[etsi-119-612-trusted-lists]],
  [[access-certificates-y-registros]].
- Personas que saben de esto: "(por asignar)".

---
tema: Modelo de confianza EUDI (trust anchors, trusted lists, registros)
estado: borrador          # borrador | revisado | curado
fuente: "norma: eIDAS 2 (Reg. UE 910/2014 mod. 2024/1183) + Implementing Acts + ETSI"
version_norma: CIR (UE) 2025/848; ETSI TS 119 612 v2.4.1; TS 119 411-8 v1.1.1
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [trust, pki, trusted-list, lotl, trust-anchor, eudi, confianza]
capa: curado
id: modelo-confianza-eudi
node_type: Concepto
in_force: true
provenance: { instrumento: "CIR (UE) 2025/848; ETSI TS 119 612 v2.4.1; TS 119 411-8 v1.1.1", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: perfiles-certificado-etsi }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: arf-roles-ecosistema }
  - { tipo: referencia, destino: etsi-119-602-trusted-list-datamodel }
---

# Modelo de confianza EUDI (visión general)

## En una frase
Es el conjunto de mecanismos PKI (trust anchors, trusted lists/LOTL y registros de
relying parties) que permiten que wallet, emisor (issuer) y verificador (relying party)
se reconozcan y confíen mutuamente sin haber intercambiado claves previamente.

## Contexto / dónde encaja
El modelo de confianza es la base sobre la que se apoyan los flujos de emisión
(OpenID4VCI) y de presentación (OpenID4VP / ISO 18013-5). Encaja así:

- **Issuer → Wallet**: el wallet valida que el emisor de un PID/attestation es de fiar
  (trust anchor del emisor publicado en una trusted list nacional).
- **Wallet → Verifier**: el verificador valida la autenticidad del wallet/dispositivo
  (Wallet Trust Anchor) y de la credencial (cadena hasta el trust anchor del emisor).
- **Verifier → Wallet**: antes de entregar datos, el wallet autentica al verificador
  mediante su **certificado de acceso (WRPAC)** y comprueba su **registro** y su
  **certificado de registro (WRPRC)** para detectar over-asking.

Fichas relacionadas: [[etsi-119-612-trusted-lists]], [[perfiles-certificado-etsi]],
[[etsi-119-475-rp-registration]], [[access-certificates-y-registros]].

## Cómo funciona (lo real, no la teoría)
Piezas del modelo:

1. **Trust anchors**: claves/certificados raíz de confianza. Cada rol (emisor de PID,
   emisor de EAA/QEAA, provider del wallet, CA de certificados de acceso) ancla en una
   raíz publicada por un actor de confianza (típicamente el Estado miembro).
2. **Trusted Lists (TL)** y **List of Trusted Lists (LOTL)**: listas firmadas, formato
   ETSI TS 119 612, que publican qué TSP/servicios son cualificados y sus trust anchors.
   En eIDAS clásico la Comisión mantiene la LOTL que apunta a las TL de cada Estado
   miembro. **Importante — reparto TL vs LoTE en EUDI** (ver [[arf-roles-ecosistema]]:58 y
   [[etsi-119-602-trusted-list-datamodel]]): en el modelo EUDI **solo los QTSP/QEAA
   Providers** aparecen en las **Trusted Lists** clásicas (TS 119 612). El resto de actores
   del ecosistema se publican en **LoTEs** (Lists of Trusted Entities) mantenidas por la
   Comisión, con tipos de entidad diferenciados:
   - Wallet Providers (WUA/WIA trust anchors),
   - PID Providers,
   - **PuB-EAA bodies (PSBEAA)** — organismos del sector público que emiten PuB-EAA,
   - Access CAs (emisoras de **WRPAC**),
   - **providers of registration certificates** (emisoras de **WRPRC**).
   Las **Relying Parties** no tienen lista propia: su confianza se ancla en el Registrar
   nacional y en la cadena del WRPAC/WRPRC (punto 3).
3. **Registros de relying party (Registrars nacionales)**: cada Estado miembro mantiene
   un registro público de verificadores (CIR (UE) 2025/848). De él cuelgan las CA que
   emiten los certificados de acceso (WRPAC) y, opcionalmente, de registro (WRPRC).
4. **Mecanismo de verificación por el wallet** (RP authentication):
   - valida la cadena del WRPAC hasta un trust anchor de CA reconocida;
   - comprueba revocación (CRL / status list);
   - confirma que el RP está en un Registrar reconocido;
   - si hay WRPRC, compara atributos solicitados vs. uso declarado (subset check);
   - muestra identidad + propósito al usuario y pide consentimiento.

## Qué dice la norma vs qué hacemos nosotros
- La norma (eIDAS 2, art. 5a/5b + Implementing Acts) define **el marco**: trust framework,
  registros, tipos de certificado, estándares ETSI aplicables.
- La implementación concreta de **qué listas consulta nuestro wallet/verifier y con qué
  trust anchors** se materializa en la configuración de confianza del motor (p.ej. qué
  trust lists / trust_lists se cargan en el verificador). (sin confirmar: detalle exacto
  de las listas cargadas en nuestro despliegue — ver material interno CEBSI).

## Gotchas / cadáveres (lo que no está escrito en ningún sitio)
- El `shape` esperado de `trust_lists` por el verificador (p.ej. verifier-mdoc) es una
  fuente recurrente de errores de arranque/validación (ver nota interna CEBSI). No basta
  con "tener" el trust anchor: tiene que estar en el formato/estructura que el motor espera.
- "Confianza" ≠ "no revocado": hay que comprobar explícitamente revocación del WRPAC/WRPRC
  (publicación en 24 h según los Implementing Acts), no solo la cadena.
- Separar **identidad** (WRPAC) de **uso declarado** (WRPRC) es intencional: limita lo que
  el Registrar puede inferir de las interacciones del usuario (privacidad por diseño).

## Preguntas abiertas / sin confirmar
- **Laguna documental (pendiente de cubrir):** distinguir **suspensión de la solución** (del
  wallet/servicio) frente a **cancelación del rol** (p.ej. de un Wallet Provider), que son
  eventos distintos con **plazos propios** (publicación, notificación, retirada) y efectos
  distintos sobre las wallets y los certificados emitidos. El corpus hoy solo describe el
  *efecto* agregado (suspensión/cancelación revoca los access certs). Falta documentar qué
  se revoca exactamente, cómo se notifica y en qué plazos, citando el acto aplicable
  (2025/847 brechas, 2025/849 lista de wallets certificadas) — material a extraer en la
  sesión técnica con el compañero.
- Qué trusted lists concretas (y su URL/formato) consume nuestro despliegue para cada rol.
- Si en nuestro entorno los WRPRC son obligatorios u opcionales (los IA los dejan "may"
  por Estado miembro; ver [[access-certificates-y-registros]]).
- Estado del AS de presentación / trust-chain mocks pendientes (ver notas internas PDI/CEBSI).

## Referencias
- eIDAS 2: Reglamento (UE) 910/2014 modificado por el Reglamento (UE) 2024/1183.
- CIR (UE) 2025/848 (registro de relying parties): https://eur-lex.europa.eu/eli/reg_impl/2025/848/oj
- CID (UE) 2025/2164 (formato de trusted list, mueve referencia a ETSI TS 119 612 v2.4.1):
  https://eur-lex.europa.eu/eli/dec_impl/2025/2164/oj
- ETSI TS 119 612 v2.4.1 (Trusted Lists).
- ETSI TS 119 411-8 v1.1.1 (Access Certificate Policy for EUDI Wallet Relying Parties).
- EUDI ARF (Architecture and Reference Framework), capítulo de trust model.
- Material interno relacionado: notas CEBSI (trust_lists shape en verifier-mdoc), PDI/POR.
- Personas que saben de esto: "(por asignar)".

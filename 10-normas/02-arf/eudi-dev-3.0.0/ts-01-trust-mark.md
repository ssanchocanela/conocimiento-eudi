---
tema: TS1 - Especificación del Trust Mark de la EUDI Wallet
estado: borrador
fuente: norma
version_norma: ARF 3.0.0 (TS1)
actualizado: 2026-11-12
responsable: "(por asignar)"
tags: [arf, ts1, trust-mark, wia, certificacion, confianza]
capa: curado
id: ts-01-trust-mark
node_type: Perfil
in_force: true
provenance: { instrumento: "ARF 3.0.0 (TS1)", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: ts-03-wallet-unit-attestation }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: openid4vci }
---

# TS1 - Specification of EUDI Wallet Trust Mark

## En una frase
Define el "Trust Mark" (marca de confianza) que la EUDI Wallet muestra al usuario como indicador verificable de que la wallet fue provista bajo el Reglamento eIDAS y está certificada y reconocida por al menos un Estado miembro.

## Contexto / dónde encaja
Es una de las Technical Specifications del ARF v3.0.0. Se apoya en la Wallet Instance Attestation (WIA) definida en [[ts-03-wallet-unit-attestation]] y enlaza a la lista oficial de wallets certificadas (eIDAS Dashboard). Marco legal en [[eidas2-reglamento]].

## Cómo funciona (lo real, no la teoría)
Versión de la spec: 1.2 (2026-06-03); la 1.0 se cerró el 2025-04-25, la 1.1 añadió esquemas JSON para los recursos del Trust Mark. Dos partes:
- **Parte obligatoria (Sección 2.1):** objeto `WalletTrustMarkInformation` con campos obligatorios `TrustMarkResourceURL` (gráficos y textos alojados por la CE), `ListOfCertifiedWalletsURL` y `WalletSolutionInfoPageURL`; opcionales `ListOfCertifiedWalletsQRCode`, `WalletSolutionInfoPageQRCode`, `WalletVerifierToolURL`. Entrega al Wallet Provider en paralelo a la emisión inicial de la WIA. El método on-demand DEBE usar el esquema JSON (pre-distribución PUEDE).
- **Parte opcional (Sección 2.2):** servicio de verificación basado en la WIA (el usuario presenta una WIA válida y recibe una atestación verificable del estado de certificación; tipo de atestación aún TBA).
- `WalletSolutionInfoPageURL` se construye añadiendo "?" + la parte identificativa única de `wallet_solution_certification_information` a `ListOfCertifiedWalletsURL`.
- Los QR, si existen, DEBEN ser codificación byte-mode ISO-8859-1 de las URLs originales. Los enlaces DEBEN abrir nueva ventana del navegador a la lista de la CE o a la página del Dashboard eIDAS específica de la wallet.
- Se muestra solo para Wallet Units válidas de wallets certificadas; en cancelación, el Wallet Provider DEBE retirar la marca y referencias asociadas. Notificación de solución revocada a la CE en 24 h (EWTM-EC6).

## Qué dice la norma vs qué hacemos nosotros
Pendiente de mapear a nuestra implementación (EUDIPLO/CEBSI). Nota: el contenido de `wallet_solution_certification_information` lo define TS3 y aún está parcialmente sin especificar.

## Gotchas / cadáveres
- El diseño visual y la UX NO los cubre esta spec: los gestiona por separado la Comisión Europea.
- Accesibilidad obligatoria según **WCAG 2.1** (lectores de pantalla, contraste, navegación por teclado) en la implementación de usuario.
- Erratas editoriales en la spec: EWTM-U10 referencia "EWTM-9" en vez de "EWTM-U9"; autorreferencia confusa en Sección 2.1.

## Preguntas abiertas / sin confirmar
- Tipo concreto de la atestación verificable del verifier tool opcional (TBA).
- Contenido final de `wallet_solution_certification_information`.

## Estándares referenciados
- Reglamento (UE) 2024/1183 (reforma eIDAS): Art. 3(50), 5a(5)(a)(iv), 5a(8)(a), 5d.
- Reglamento (UE) 910/2014 (eIDAS): Art. 23(1).
- Reglamento de Ejecución (UE) 2015/806 (trust mark de servicios cualificados); Reglamento (UE) 524/2013 (ODR, contexto).
- WCAG 2.1 (accesibilidad).
- [[openid4vci]] OpenID4VCI v1.0 (metadata del Credential Issuer, `/.well-known/openid-credential-issuer`, usado por el verifier opcional).
- [[ts-03-wallet-unit-attestation]] (define `wallet_solution_certification_information` en la WIA).
- Formatos: esquemas JSON normativos (Anexos A.1, A.2); QR byte-mode ISO-8859-1. No cita ISO/ETSI/IETF/W3C salvo WCAG.

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/technical-specifications/ts1-eudi-wallet-trust-mark/
- Repositorio fuente: eu-digital-identity-wallet/eudi-doc-standards-and-technical-specifications, `docs/technical-specifications/ts1-eudi-wallet-trust-mark.md`
- Material interno relacionado: [[eidas2-reglamento]], [[ts-03-wallet-unit-attestation]]

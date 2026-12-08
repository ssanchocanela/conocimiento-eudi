---
tema: CCN-STIC-2021 — Alcance de la Certificación de la EUDI Wallet (subesquemas y entidades)
estado: revisado
fuente: "CCN-STIC-2021 «Esquema Nacional de Certificación de la Cartera Europea de Identidad Digital. Alcance de la Certificación» (CCN)"
version_norma: "v05 (noviembre de 2026)"
actualizado: 2026-12-08
responsable: (por asignar)
tags: [ccn, ccn-stic, certificacion, eudi-wallet, alcance, subesquemas, actores, ecosistema, es]
capa: curado
id: ccn-stic-2021-alcance-certificacion
node_type: Concepto
in_force: true
provenance: { instrumento: "CCN-STIC-2021 v05 (CCN), nov-2026, licencia CC BY-NC-ND 4.0", fecha_consulta: 2026-12-08 }
relations:
  - { tipo: referencia, destino: ccn-stic-2020-certificacion-eudiw }
  - { tipo: referencia, destino: ccn-stic-2023-objeto-ciberseguridad }
  - { tipo: referencia, destino: arf-roles-ecosistema }
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: eidas2-reglamento }
  - { tipo: referencia, destino: catalogo-normativa-satelite }
requisitos:
  - { id: "2.2", en_vigor: true, enunciado: "solo el Wallet Provider y el PID Provider son entidades certificables; EAA providers, proveedores de atributos, partes usuarias e infraestructura externa de confianza quedan fuera del objeto de certificación" }
  - { id: "2.2.1", en_vigor: true, enunciado: "el Wallet Provider es el titular del certificado global y el solicitante de la certificación" }
  - { id: "2.2.1-activacion", en_vigor: true, enunciado: "la Wallet Unit queda activada solo tras la provisión de un PID válido" }
  - { id: "2.2.1-ens", en_vigor: true, enunciado: "los servicios se operan desde un sistema certificado ENS categoría Alta (o perfil de cumplimiento específico) con SGSI" }
  - { id: "2.4.1", en_vigor: true, enunciado: "el alcance del subesquema eID se limita al DNI/DNIe (eID de nivel alto); tres métodos de verificación (presencial, electrónica con certificados DNIe, vídeo-identificación)" }
  - { id: "2.4.1-video", en_vigor: true, enunciado: "la vídeo-identificación exige producto en el catálogo CPSTIC evaluado por CCN-IT-014; si no cumple, no sirve para emitir el PID" }
---

# CCN-STIC-2021 — Alcance de la Certificación de la EUDI Wallet

## En una frase
Define la **arquitectura conceptual** del esquema: los **dos subesquemas** (Cartera e Identidad electrónica) y **qué entidades del ecosistema se certifican y cuáles no**, con la cadena de confianza que las une.

## Por qué importa al ecosistema EUDI
- Responde a la pregunta operativa "¿qué se certifica exactamente?": delimita el objeto (Wallet Provider y PID Provider) y deja fuera —supervisados por otras vías— a los prestadores de attestation, proveedores de atributos, partes usuarias e infraestructura de confianza.
- Es el mapa de actores que hay que tener claro antes de leer las piezas de evaluación (2022/2023) y de riesgos (2024).

## Subesquemas
- **Subesquema de Cartera** (§2.3): la Wallet Solution (instancia por usuario = **Wallet Unit**) y el **servicio de provisión, gestión y operación**. Productos certificables: **WSCA, WSCD, Aplicación de la Cartera y plataforma/dispositivo**.
- **Subesquema de Identidad electrónica (eID)** (§2.4): servicios de registro (on‑boarding) y de provisión/gestión de identidad. Implementación de referencia: **DNI/DNIe** (eID de nivel alto).

## Entidades del ecosistema
**Certificables (objeto del esquema):**
- **Proveedor de Cartera (Wallet Provider)** — provee, opera y mantiene la cartera; **titular del certificado global**; integra los componentes certificados; opera desde sistema ENS Alta con SGSI.
- **Proveedor de PID (PID Provider/Issuer)** — on‑boarding con DNI/DNIe, emisión y ciclo de vida del PID, provisión segura a la cartera; cumple el RE (UE) 2024/2977.

**No certificables (supervisadas por otras vías):**
- **Prestadores de attestation de atributos** (QEAA, Pub‑EAA, EAA no cualificada), **proveedores de atributos / fuentes auténticas**, **partes usuarias (Relying Parties)** y la **Infraestructura Externa de Confianza** (Trusted Lists/LoTE, Registro Nacional de Actores, **ACA** y Access Certificates, Registration Certificate Providers).

## Puntos clave
- **Dos dimensiones** (funcional y ciberseguridad) sobre una **estructura común de subesquemas**.
- La **cadena de confianza (§2.5)** no reside en un componente único: combina evidencias de conformidad de los subesquemas con los mecanismos externos (Access Certificates para autenticación técnica, TL/LoTE para estado, Registro/Registration Certificates para rol y alcance, **WUA** para probar que la Wallet Unit pertenece a un proveedor autorizado).
- **eID**: 3 métodos de verificación, todos a nivel **Alto**; la vídeo‑identificación (Orden ETD/465/2021) solo alcanza nivel alto si es equivalente al presencial y con producto **CPSTIC/CCN‑IT‑014**.

## Relación con la serie
Es el "alcance". [[ccn-stic-2020-certificacion-eudiw]] le remite las entidades y subesquemas; [[ccn-stic-2023-objeto-ciberseguridad]] desarrolla el objeto técnico (TOE) de cada componente y los flujos.

## Enganche con el corpus
- Roles y confianza: [[arf-roles-ecosistema]], [[modelo-confianza-eudi]], [[access-certificates-y-registros]].
- Base legal: [[eidas2-reglamento]] (art. 5a/5b), [[implementing-acts-mapa]] (RE 2024/2977, 2025/848).
- Contexto: [[catalogo-normativa-satelite]].

## Procedencia
CCN‑STIC‑2021 v05 (noviembre de 2026), CCN, **CC BY‑NC‑ND 4.0**. Original en `fuentes-brain-eudi/ccn-esquema-certificacion-eudi/`. Destilado el 2026‑12‑08.

> **Aviso:** esquema **nacional (ES)**; doctrina del CCN que desarrolla eIDAS 2 + RE (UE) 2024/2981. Verificar la versión vigente del CCN antes de citar.

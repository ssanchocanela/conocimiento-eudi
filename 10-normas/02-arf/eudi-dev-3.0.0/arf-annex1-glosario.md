---
tema: ARF Annex 1 — Glosario de términos del ecosistema EUDI
estado: borrador
fuente: norma
version_norma: ARF 3.0.0
actualizado: 2026-11-12
responsable: (por asignar)
tags: [arf, glosario, definiciones, wallet, pid, eaa, trust, pki]
capa: curado
id: arf-annex1-glosario
node_type: Concepto
in_force: true
provenance: { instrumento: "ARF 3.0.0", fecha_consulta: 2026-11-13 }
relations:
  - { tipo: referencia, destino: modelo-confianza-eudi }
  - { tipo: referencia, destino: arf-annex2-hlrs }
  - { tipo: referencia, destino: sd-jwt-vc }
  - { tipo: referencia, destino: iso-18013-5-mdoc-mdl }
  - { tipo: referencia, destino: etsi-119-475-rp-registration }
  - { tipo: referencia, destino: access-certificates-y-registros }
  - { tipo: referencia, destino: etsi-119-612-trusted-lists }
  - { tipo: referencia, destino: arf-vision-general }
---

# ARF Annex 1 — Glosario de términos del ecosistema EUDI

## En una frase
Definiciones concisas de los términos clave del ARF v3.0.0 (Annex 1), el vocabulario común con el que el resto del corpus (emisión, presentación, confianza) debe ser leído.

## Contexto / dónde encaja
El Annex 1 es el diccionario del ARF: fija qué significan exactamente "wallet unit", "attestation", "relying party", "trust anchor", etc. Muchos términos derivan del Reglamento eIDAS2 (910/2014 modificado). Para el modelo de confianza ver [[modelo-confianza-eudi]]; para los HLR que usan estos términos ver [[arf-annex2-hlrs]].

## Términos (lo esencial)

### Componentes de la wallet
- **Wallet Solution**: el conjunto completo de software, hardware, servicios, settings y configuración que forma la wallet (incluye Wallet Instances y WSCA/WSCD).
- **Wallet Unit**: una configuración concreta de una Wallet Solution entregada por un Wallet Provider a **un** usuario. Es la unidad "instanciada" que incluye Wallet Instance(s), componentes WSCA/WSCD y, opcionalmente, keystores.
- **Wallet Instance**: la app instalada en el dispositivo (o una web app) que el usuario usa para interactuar con su Wallet Unit.
- **Wallet Provider**: persona física o jurídica que suministra Wallet Solutions, bajo el Art. 5a de eIDAS2.
- **Wallet User**: la persona que tiene control de una Wallet Unit (subconjunto de "User").

### Núcleo criptográfico
- **WSCA (Wallet Secure Cryptographic Application)**: aplicación que protege los activos críticos usando las funciones (cripto y no cripto) de un WSCD.
- **WSCD (Wallet Secure Cryptographic Device)**: dispositivo tamper-resistant que da al WSCA un entorno protegido y ejecuta las operaciones criptográficas críticas (p.ej. Secure Element, eSE, HSM remoto). Relacionado: [[cebsi-mdoc-signing-per-credential]] (claves por credencial).
- **WUA (Wallet Unit Attestation)**: objeto de datos que describe/autentica los componentes de una Wallet Unit. Subtipos: **WIA (Wallet Instance Attestation)** y **KA (Key Attestation)**. La WIA deja a los proveedores verificar autenticidad y revocación; su validez técnica es < 24 h (ver HLR WUA_33).

### Datos de identidad y atestaciones
- **PID (Person Identification Data)**: conjunto de datos, emitido bajo ley de la Unión o nacional, que establece la identidad de una persona física/jurídica (o de un representante). Ver [[sd-jwt-vc]] y [[iso-18013-5-mdoc-mdl]] (los dos formatos obligatorios).
- **PID Provider**: responsable de emitir y revocar PIDs y de hacer el binding criptográfico del PID del usuario a su Wallet Unit.
- **EAA (Electronic Attestation of Attributes)**: atestación electrónica que permite verificar atributos como auténticos.
- **QEAA (Qualified EAA)**: EAA emitida por un **QTSP** cumpliendo el Annex V de eIDAS.
- **PuB-EAA (Public-body EAA)**: EAA emitida por un organismo del sector público responsable de una fuente auténtica (o designado por el Estado miembro), bajo Art. 45f / Annex VII.
- **Non-qualified EAA**: EAA que no es ni QEAA ni PuB-EAA (sin estatus cualificado).
- **Attestation**: término paraguas que agrupa QEAA + PuB-EAA + non-qualified EAA.
- **Attribute**: característica, cualidad, derecho o permiso de una persona o de un objeto.

### Relying Parties y certificados
- **Relying Party (RP)**: proveedor de servicio que interactúa con una Wallet Unit para solicitar y recibir atributos del usuario.
- **WRPAC (Wallet-relying party Access Certificate)**: certificado de sello/firma electrónica que autentica y valida a una RP; lo emite un proveedor de certificados de acceso (Access CA). *(El Annex 1 lo llama "access certificate"; la sigla **WRPAC** es la de ETSI TS 119 411-8.)* Ver [[etsi-119-475-rp-registration]], [[access-certificates-y-registros]].
- **WRPRC (Wallet-relying party Registration Certificate)**: objeto de datos que declara **qué atributos** una RP está registrada para solicitar.
- **Access Certificate Authority (Access CA)**: entidad mandatada por un Estado miembro para emitir access certificates a las RP registradas en ese Estado.

### Confianza / PKI
- **Trust Anchor**: entidad autoritativa, representada por una clave pública y datos asociados, en la que otros confían como punto de partida para la validación. Ver [[modelo-confianza-eudi]].
- **Trusted List**: lista que reporta el estado (y su histórico) de los trust services y sus proveedores, incluida su conformidad con la ley aplicable. Formato: [[etsi-119-612-trusted-lists]].
- **Trust Service Provider / QTSP**: proveedor de servicios de confianza; el **QTSP (Qualified TSP)** ofrece servicios cualificados y tiene estatus cualificado otorgado por un organismo de supervisión.

### Privacidad
- **Pseudonym**: dato que representa unívocamente a un usuario pero que, por sí solo, no revela sus atributos ni su PID sin información adicional que el emisor guarda aparte.
- **User**: persona física o jurídica (o física representando a otra) que usa trust services o medios de identificación electrónica bajo eIDAS.
- **Qualified / Non-qualified**: "cualificado" marca lo ligado a un QTSP que cumple Annex V/II (QEAA, QES); "no cualificado" lo que carece de ese estatus.

## Gotchas / cadáveres
- **"Wallet Unit" ≠ "Wallet Instance"**: la Unit es la configuración completa por-usuario (incluye WSCA/WSCD y keystores); la Instance es solo la app. Los HLR distinguen cuidadosamente ambos.
- **WRPAC vs WRPRC**: el *access* certificate autentica **quién** es la RP (ETSI TS 119 475 / 119 411-8); el *registration* certificate declara **qué puede pedir**. No confundir.
- El Annex 1 define el término como **"access certificate"** y no usa el acrónimo; las siglas **WRPAC/WRPRC** son las literales de ETSI (TS 119 411-8 / TS 119 475).
- "Provider Information" y "Wallet Trust Evidence" **no** aparecen definidos en este Annex 1 (sin confirmar si migraron al documento principal o a otro anexo).

## Preguntas abiertas / sin confirmar
- Ubicación actual de "Provider Information" y "Wallet Trust Evidence" (no en Annex 1).
- Si la terminología WRPAC/WRPRC se formaliza en algún subdocumento (posible en Annex 2 Topic 27/44).

## Referencias
- Fuente oficial: https://eudi.dev/3.0.0/annexes/annex-1/annex-1-definitions/
- Navegación ARF v3.0.0: https://eudi.dev/3.0.0/
- Material interno relacionado: [[arf-annex2-hlrs]], [[modelo-confianza-eudi]], [[arf-vision-general]]

#!/usr/bin/env bash
# Regenera los bundles del corpus para subir a un Claude Project.
# Uso: desde conocimiento-eudi/  ->  bash _bundle-claude-project/regenerar.sh
set -euo pipefail
cd "$(dirname "$0")/.."   # -> conocimiento-eudi/
B=_bundle-claude-project

bundle() { # $1=salida  $2..=dirs/ficheros
  out="$B/$1"; shift; : > "$out"
  for p in "$@"; do find $p -name '*.md' ! -path "*/$B/*" 2>/dev/null | sort; done \
  | while read -r f; do
      printf '\n\n===== FILE: %s =====\n\n' "$f" >> "$out"
      cat "$f" >> "$out"
    done
}

bundle 01-marco-legal.md 10-normas/00-indice-y-mapa-referencias.md 10-normas/README.md 10-normas/01-marco-legal
bundle 02-arf.md 10-normas/02-arf
bundle 03-estandares.md 10-normas/03-formatos 10-normas/04-protocolos 10-normas/05-confianza-pki 10-normas/06-firma-etsi
bundle 03b-ietf-cripto-servicios.md 10-normas/07-ietf 10-normas/08-criptografia 10-normas/09-servicios-confianza
bundle 05-casos-de-uso.md 10-normas/10-casos-de-uso
bundle 06-normativa-satelite.md 10-normas/11-normativa-satelite
bundle 04-equipo-interno.md 20-decisiones 30-interno 40-curado README.md
bundle 04-curado-publicable.md 40-curado 20-decisiones

rm -f "$B/corpus-eudi.zip"
( cd .. && zip -rq "conocimiento-eudi/$B/corpus-eudi.zip" conocimiento-eudi -x "conocimiento-eudi/$B/*" )

echo "Bundles regenerados en $B/:"
ls -lh "$B"/*.md "$B"/corpus-eudi.zip | awk '{print "  "$9, $5}'

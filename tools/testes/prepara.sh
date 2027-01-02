#!/bin/bash
# Prepara os testes: baixa as fontes do app (npm) e sobe o servidor local na porta 8131.
cd "$(dirname "$0")"; A=$(pwd); mkdir -p fontes /tmp/t
if [ ! -f fontes/outfit-latin-400-normal.woff2 ]; then
  D=$(mktemp -d); cd "$D"; npm pack @fontsource/outfit@5 @fontsource/literata@5 >/dev/null 2>&1
  for f in *.tgz; do mkdir "x$f"; tar -xzf "$f" -C "x$f"; done
  cp x*/package/files/outfit-latin-{400,500,600,700,800}-normal.woff2 x*/package/files/literata-latin-{400,600}-normal.woff2 x*/package/files/literata-latin-400-italic.woff2 "$A/fontes/"
fi
[ -d /tmp/ft/node_modules/@fontsource/outfit ] || (mkdir -p /tmp/ft && cd /tmp/ft && npm init -y >/dev/null && npm i @fontsource/outfit @fontsource/literata >/dev/null 2>&1) # letras dos testes dos jogos
cd "$A/../.."
curl -s -o /dev/null http://localhost:8131/version.json || (nohup python3 -m http.server 8131 >/dev/null 2>&1 &)
echo "Pronto: $(ls "$A/fontes" | wc -l) fontes, servidor em http://localhost:8131"

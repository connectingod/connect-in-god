#!/bin/bash
# prepara.sh [pasta] : monta a pasta de trabalho do avatar (padrão /tmp/av, a pasta citada dentro dos arquivos)
set -e; A=$(cd "$(dirname "$0")" && pwd); R=$(cd "$A/../.." && pwd); W=${1:-/tmp/av}; mkdir -p "$W/node" "$W/ico" "$W/fim"; cp -r "$A"/. "$W"/; cp "$R/3d/three-0.188.0.js" "$W/node/"
# quem só vai mexer no motor ou no catálogo não precisa esculpir de novo: as peças prontas estão no app
[ -n "$(ls "$W/fim")" ] || cp "$R"/jogos/avatar/*.bin "$W/fim/"
[ -e "$W/mo" ] || git clone -q --depth 1 https://github.com/zeux/meshoptimizer "$W/mo"
[ -e "$W/outfit-latin-700-normal.woff2" ] || { npm i --prefix "$W/ft" @fontsource/outfit >/dev/null 2>&1; cp "$W"/ft/node_modules/@fontsource/outfit/files/outfit-latin-{400,500,600,700,800}-normal.woff2 "$W/"; }
cd "$W" && ./faz.sh && echo "pronto: cd $W && python3 -m http.server 8140"

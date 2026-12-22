#!/bin/bash
# gera.sh pasta-de-trabalho : esculpe Arão e as vestes (arao.cpp) e grava pasta-de-trabalho/arao.bin; depois copiar para 3d/arao.bin
# A pasta de trabalho fica fora do repositório e precisa do meshoptimizer: npm i --prefix <pasta> meshoptimizer
set -e
A="$(cd "$(dirname "$0")" && pwd)"; D="${1:?informe a pasta de trabalho}"; mkdir -p "$D"; cp "$A"/../personagens/web/*.mjs "$D"/; cd "$D"
g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 "$A/main.cpp" "$A/arao.cpp" "$A/../personagens/moises.cpp" -o esc
./esc arao w.bin .85 "" a.json 2>/dev/null
node simp.mjs w.bin s.bin .0011 '{"pele":0.40,"cabelo":0.75,"barba":0.6,"sobr":0.6,"cilios":0.5,"pisca":0.5,"piscac":0.5,"tunica":0.62,"cinto":0.55,"manto":0.68,"mantob":0.8,"efode":0.62,"efodeb":0.62,"ecinto":0.6,"mitra":0.62,"calcoes":0.8}'
./esc arao p.bin 1 --pinta s.bin
node empac.mjs p.bin arao.bin a.json

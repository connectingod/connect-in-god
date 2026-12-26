#!/bin/bash
# gera.sh <pasta de trabalho> <figura> : esculpe a figura e grava <pasta>/<figura>.bin; depois copiar para 3d/<figura>.bin
# A pasta fica fora do repositório e precisa do meshoptimizer: npm i --prefix <pasta> meshoptimizer
set -e
A="$(cd "$(dirname "$0")" && pwd)"; D="${1:?pasta de trabalho}"; q="${2:?figura}"; mkdir -p "$D"; cp "$A"/simp.mjs "$A"/../personagens/web/empac.mjs "$D"/; cd "$D"
P='{"cabeca":0.45,"cabelo":0.9,"barba":0.6,"trancas":0.8,"sobr":0.6,"cilios":0.5,"pisca":0.5,"piscac":0.5,"bracoD":0.7,"bracoE":0.7,"pernaD":0.9,"pernaE":0.9}'; ERRO=.0014; ESC=.9
[ "$q" = jovem ] && P='{"cabeca":0.45,"cabelo":0.9,"sobr":0.6,"cilios":0.5,"pisca":0.5,"piscac":0.5,"bracoD":0.8,"bracoE":0.8,"pernaD":0.9,"pernaE":0.9}'
[ "$q" = cama ] && { P='{"pata":0.6,"colchao":1.2,"travesseiro":0.8,"manta":0.9,"sarc":0.9,"tampa":0.9,"dolmen":2.2,"lata":0.9,"rodas":1.0}'; ERRO=.0016; ESC=1.0; }
[ "$q" = sansao ] && P="${P%\}},\"tronco\":1.5}"
[ "$q" = golias ] && P="${P%\}},\"capacete\":0.9,\"tunicac\":1.3,\"tunicad\":0.6,\"cinto\":1.0,\"tunica\":1.4}"; ERRO=.0019
[ "$q" = amigo ] && { P="${P%\}},\"tunicap\":1.2,\"tunica\":1.3,\"calca\":1.4,\"turbante\":1.1}"; ERRO=.0020; }
[ "$q" = rei ] && { P="${P%\}},\"tunica\":1.1,\"chapeu\":0.9}"; ERRO=.0019; }
[ "$q" = idolo ] && { P='{"idolo":0.7}'; ERRO=.0016; ESC=1.0; }
case "$q" in palma|bolsa) P='{"manga":0.45,"bolsa":1.5,"corda":1.2}'; ERRO=.00035; ESC=1.0;; peixe) P='{}'; ERRO=.00028; ESC=1.0;; esac
[ "$q" = paulo ] && { P="${P%\}},\"tunica\":1.3,\"tunicam\":1.2}"; ERRO=.0019; }
[ "$q" = legionario ] && { P="${P%\}},\"tunica\":1.2,\"capacete\":0.7,\"cinto\":0.8,\"cintoavental\":0.8,\"penacho\":1.2,\"sandD\":0.9,\"sandE\":0.9}"; ERRO=.0015; ESC=1.0; }
[ "$q" = filisteu ] && { P='{"cabeca":0.6,"cabelo":1.0,"sobr":0.8,"cilios":0.8,"pisca":0.8,"piscac":0.8,"bracoD":0.9,"bracoE":0.9,"pernaD":0.9,"pernaE":0.9,"elmo":0.9}'; ERRO=.0040; }
[ "$q" = jesus ] && { P="${P%\}},\"tunica\":1.3,\"tunicam\":1.1,\"cabelo\":1.5,\"barba\":1.1}"; ERRO=.0019; }
[ "$q" = jesuscruz ] && { P="${P%\}},\"tronco\":1.3,\"calcapano\":1.2,\"cabelo\":1.5,\"barba\":1.1}"; ERRO=.0021; }
case "$q" in pedro|joao) P="${P%\}},\"tunica\":1.3,\"tunicam\":1.1,\"cabelo\":1.4,\"barba\":1.1}"; ERRO=.0019;; esac
[ "$q" = madalena ] && { P='{"cabeca":0.45,"sobr":0.6,"bracoD":0.7,"bracoE":0.7,"veu":0.9,"tunica":1.2,"tunicap":1.1}'; ERRO=.0019; ESC=1.0; }
[ "$q" = moisesj ] && { P="${P%\}},\"tunica\":1.3,\"tunicap\":1.0,\"cabelo\":1.6,\"barba\":1.2}"; ERRO=.0020; }
[ "$q" = farao ] && { P="${P%\}},\"tronco\":1.4,\"nemes\":0.9,\"cintocolar\":0.8,\"testa\":0.7,\"barbap\":0.8,\"saiote\":1.2,\"saiotea\":1.0,\"kohl\":0.6}"; ERRO=.0018; }
case "$q" in vacagorda|vacamagra) P='{"cabeca":0.8,"chifres":0.9,"olhos":0.6,"palpebra":0.6}'; ERRO=.0034; ESC=1.0;; esac
# povo: as versões leves saem com ERRO_ e SAI (ver LEIA.md)
case "$q" in povoh|povom) P='{"cabeca":0.8,"sobr":0.9,"barba":1.0,"bracoD":0.9,"bracoE":0.9}'; ERRO=${ERRO_:-.0042}; ESC=1.0;; esac
g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 -w "$A"/*.cpp "$A/../personagens/moises.cpp" -o esc
./esc "$q" "$q.w.bin" $ESC "" "$q.json" 2>/dev/null
node simp.mjs "$q.w.bin" "$q.s.bin" $ERRO "$P" | tail -1
./esc "$q" "$q.p.bin" 1 --pinta "$q.s.bin"; node empac.mjs "$q.p.bin" "$q${SUF_}.bin" "$q.json"; rm -f "$q".[wsp].bin

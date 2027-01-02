#!/bin/bash
# gera.sh [personagens] : compila só o que mudou, faz a malha, a versão leve e o pacote em site/<id>.bin (rodar dentro da pasta de trabalho)
cd "$(dirname "$0")"; mkdir -p site o; G="g++ -O3 -march=native -ffast-math -fopenmp -std=c++17"
T=$(grep -o 'X([a-z0-9]*)' lista.h | sed 's/X(\(.*\))/\1/' | grep -v '^n$'); n=0
for f in main $T; do if [ ! -e o/$f.o ] || [ -n "$(find $f.cpp nuc.h gente.h roupa.h comum.h $([ $f = main ] && echo lista.h) $(grep -q boneco.h $f.cpp && echo boneco.h) $(grep -q homem.h $f.cpp && echo boneco.h homem.h) $(grep -q corpo.h $f.cpp && echo corpo.h homem.h boneco.h) $(grep -q eden.h $f.cpp && echo eden.h corpo.h homem.h boneco.h) -newer o/$f.o)" ]; then $G -w -c $f.cpp -o o/$f.o & n=$((n+1)); [ $((n%2)) = 0 ] && wait; fi; done; wait
$G $(for f in main $T; do echo o/$f.o; done) -o esc || exit 1
for q in ${@:-$T}; do ./esc $q $q.w.bin ${ESC:-.9} "" $q.json 2>/dev/null; node web/simp.mjs $q.w.bin $q.s.bin .0011 "$(case $q in davi|moises|ester) cat erro.json;; *) cat erro-novos.json;; esac)" | tail -${LOG:-1}; ./esc $q $q.p.bin 1 --pinta $q.s.bin; node web/empac.mjs $q.p.bin site/$q.bin $q.json; done

#!/bin/bash
# faz.sh : compila só o que mudou
cd "$(dirname "$0")"; mkdir -p o bin; G="g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 -w"
if [ ! -e o/mo.a ]; then for f in mo/src/simplifier mo/src/vcacheoptimizer mo/src/vfetchoptimizer mo/src/allocator mo/src/indexgenerator mo/src/spatialorder; do $G -c $f.cpp -o o/$(basename $f).o & done; wait; ar rcs o/mo.a o/simplifier.o o/vcacheoptimizer.o o/vfetchoptimizer.o o/allocator.o o/indexgenerator.o o/spatialorder.o; fi
n=0; for f in main corpo $(ls p_*.cpp 2>/dev/null | sed 's/.cpp//'); do if [ ! -e o/$f.o ] || [ -n "$(find $f.cpp nuc.h gente.h av.h molde.h $(ls cabelo.h 2>/dev/null) $([ $f = main ] && echo lista.h) -newer o/$f.o)" ]; then $G -c $f.cpp -o o/$f.o || touch /tmp/av/ERRO & n=$((n+1)); [ $((n%2)) = 0 ] && wait; fi; done; wait
[ -e ERRO ] && { rm ERRO; exit 1; }
$G $(for f in main corpo $(ls p_*.cpp 2>/dev/null | sed 's/.cpp//'); do echo o/$f.o; done) o/mo.a -lz -o esc

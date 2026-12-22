#!/bin/bash
# gera.sh <pasta de trabalho> : desenha as moedas e grava 3d/moeda-<nome>.webp (frente em cima, verso embaixo; em cada linha: normal x, normal y, altura e desgaste, em cinza)
set -e
A="$(cd "$(dirname "$0")" && pwd)"; D="${1:?pasta de trabalho}"; mkdir -p "$D"
g++ -O3 -march=native -ffast-math -fopenmp -std=c++17 -w "$A/moedas.cpp" -o "$D/moedas"; "$D/moedas" "$D"
python3 - "$D" "$A/../../3d" <<'P'
import sys,numpy as np
from PIL import Image
D,S=sys.argv[1:]
for n in('denario','siclo','lepto','real'):
    L=[]
    for f in 'fv':
        try:a=np.fromfile(f'{D}/{n}-{f}.raw',np.uint8)
        except FileNotFoundError:a=np.fromfile(f'{D}/{n}-f.raw',np.uint8)
        M=int((len(a)//4)**.5);L.append(np.hstack(list(a.reshape(4,M,M))))
    im=Image.fromarray(np.vstack(L));im=im.resize((im.width//2,im.height//2),Image.LANCZOS) if n=='real' else im;im.save(f'{S}/moeda-{n}.webp',quality={'real':78,'lepto':74}.get(n,84),method=6);print(n,im.size)
P

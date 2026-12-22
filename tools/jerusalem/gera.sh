#!/bin/bash
# uso: bash tools/jerusalem/gera.sh [pasta de trabalho]   (precisa de numpy, scipy e opencv-python-headless; leva cerca de um minuto)
set -e
T="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "${1:-/tmp/jerusalem}"; cd "${1:-/tmp/jerusalem}"
rm -f arv.npy
for f in antigo aplaina cidade chao exporta; do python3 "$T/$f.py"; done

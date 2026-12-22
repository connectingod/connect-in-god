#!/bin/bash
# prepara.sh [pasta] : copia tudo para uma pasta de trabalho fora do repositório e instala o que falta
set -e; D=${1:-/tmp/p3}; mkdir -p "$D"; cp -r "$(cd "$(dirname "$0")" && pwd)"/. "$D"/; cd "$D/web"; npm init -y >/dev/null; npm i meshoptimizer three@0.188.0 @fontsource/outfit @fontsource/literata >/dev/null 2>&1
cd "$D"; [ -d v ] || python3 -m venv --system-site-packages v; v/bin/pip install -q bpy pillow; echo "pronto em $D"

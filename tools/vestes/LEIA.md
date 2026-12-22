# Vestes do sumo sacerdote: como refazer `3d/arao.bin`

- `arao.cpp`: a escultura de Arão e de cada peça, em campos de distância. Camadas (`poe(n, ...)`): 0 corpo, 1 túnica, 2 cinto, 3 manto, 4 éfode, 5 cinto do éfode, 6 mitra, 9 calções. Usa `nuc.h`, `gente.h`, `roupa.h` e `cabeloLongo` (de `moises.cpp`), todos em `tools/personagens`.
- `main.cpp`: gera as malhas, a sombra e a cor por vértice.
- `gera.sh <pasta>`: compila, simplifica (meshoptimizer) e empacota; o resultado é `<pasta>/arao.bin`, que vai para `3d/arao.bin`. Antes, na pasta de trabalho (fora do repositório): `npm i meshoptimizer`.
- `ver.py`: fotos de conferência no Blender (`bpy`), por camadas; precisa da pasta `/tmp/p3` do `tools/personagens/prepara.sh`.
- Os metadados (`a.json`, dentro do pacote) trazem os pontos de encaixe do peitoral, dos ombros, da placa e da barra do manto, medidos na própria escultura. Ao mudar o corpo ou o tecido, a página se ajusta por eles.
- `MeshPhysicalMaterial` faz parte da biblioteca desde esta página.

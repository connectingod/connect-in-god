# Jerusalém no tempo de Jesus: de onde vem o cenário

A página `3d/jerusalem.html` carrega três arquivos feitos aqui: `3d/jerusalem.bin` (alturas do terreno, 2.495 casas e 1.230 árvores), `3d/jerusalem-chao.webp` (pintura do chão, 2,8 x 2,6 km) e `3d/jerusalem-longe.webp` (os arredores). Para refazer: `bash tools/jerusalem/gera.sh` (numpy, scipy e opencv-python-headless; cerca de um minuto).

## Medidas
- Tudo em metros, com a origem no Domo da Rocha (31,7780 N, 35,2354 L): +x é leste, +z é sul. Um grau de latitude = 110.880 m; de longitude = 94.630 m. Na página, y = 0 é o piso da esplanada (740 m acima do mar).
- `lugares.py` tem a posição de tudo: esplanada, muros, ruas, caminhos, tanques, palácios, Gólgota. Os mesmos pontos aparecem na página (`MU1`, `MUN`, `MU2`, `PG`, `LU`, `lugar(...)`): mudou aqui, mudar lá.

## Passos
1. `relevo.npz`: relevo de hoje em grade de 10 m, tirado das medições de radar feitas do ônibus espacial na missão SRTM (NASA e USGS, dados públicos), pelo conjunto Terrain Tiles da AWS (elevation-tiles-prod). Conferido com seis altitudes conhecidas.
2. `antigo.py`: tira cerca de 8 m das casas de hoje e refaz os vales como eram (Tiropeon, Cedrom e Hinom) por pontos de altura estimados em escavações: rua ao pé do muro oeste perto de 727 m, Siloé perto de 635 m, nascente de Giom perto de 640 m. É aproximação.
3. `aplaina.py`: nivela o palácio, os tanques e a pedreira do Gólgota e abaixa o terreno debaixo da esplanada.
4. `cidade.py`: espalha as casas, primeiro em fileiras nas ruas, depois nos espaços livres, sem uma tocar a outra. Seis tipos (0 a 5), desenhados na página.
5. `chao.py`: pinta o chão (capim da primavera, por causa da Páscoa, socalcos, rocha, ruas, sombra ao pé das casas) e planta as oliveiras. A transparência da pintura diz onde a página pode pôr pedras e moitas (campo) e onde não (cidade e ruas).
6. `exporta.py`: grava os três arquivos em `3d/`.

## O que é dado e o que é desenho
- Dado: relevo, lugar da esplanada, dos tanques de Siloé e Betesda, do palácio, dos túmulos do Cedrom, linha do primeiro muro, rua dos peregrinos.
- Discutido: traçado do segundo muro, Pretório (palácio ou Antônia), Gólgota (Santo Sepulcro ou Jardim do Túmulo), casa de Caifás, cenáculo, onde Herodes Antipas ficou.
- Desenho: casas, ruas menores, forma dos prédios acima do chão, árvores, caminhos da última semana.

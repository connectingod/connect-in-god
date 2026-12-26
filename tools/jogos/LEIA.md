# Imagem do Connect Play

`controle.c` desenha o controle (formas matemáticas e caminhos de luz, sem modelo de marca) e `monta.py` tira o grão e acerta os tons.

1. Passar `icon.png` para cinza, 256 x 256, um byte por ponto (letras claras, cruz e círculo em tom médio, fundo quase preto): `icone.gray`.
2. `gcc -O3 -march=native -ffast-math controle.c -o controle -lm -lpthread`
3. `./controle 1040 760 300 icone.gray f.rgba` (cerca de 3 minutos; com 24 amostras, 2 segundos, para prova). Os três números opcionais no fim são os ângulos.
4. `python3 monta.py f.rgba 1040 760 f.png`, recortar pela transparência, reduzir para 680 px de largura e salvar em `jogos/controle.webp` (qualidade 82).

Para a versão colorida, quando a área abrir, as cores entram em `traca` (hoje só há claro e escuro).

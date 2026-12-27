# Jornada do Connect Play: arenas por nível (prévia, fora do app)

Ideia do Roger (27/12/2026): uma arena a cada 5 níveis, com cinco pedras até a seguinte, e o avatar da pessoa pulando de pedra em pedra. Prévia no artefato privado `47cca8f5-3d1a-4669-84dd-2cb2d09c4886`. **Nada disto está no app:** esperar ele aprovar.

- `kit.py`: peças comuns (câmera, luz, materiais, casas, muros, árvores, água, bichos, `degraus`). `a1.py` a `a8.py`: uma arena por arquivo. `nuv.py`: nuvens que cobrem as emendas. Desenho em Blender por código (`bpy` 5.0.1, Python 3.11), câmera reta a 36 graus, imagem de 900 x 2000.
- `lugares(i)` dá as cinco pedras de cada arena; cada `aN.py` grava as posições em JSON, e `monta.py` as põe na página. Nada da arena pode subir além de 985 pixels, a partir de baixo, no lado da primeira pedra: esconderia a pedra.
- `avatar.cpp`: avatar esculpido com as peças de `tools/personagens` (`AV` de 0 a 3, `PO` 0 parado e 1 no pulo). `bichos3.cpp`: camelo, ovelha, boi e nuvens. Personagens das cenas: `./esc <id> <id>.bin 1.3 "" <id>.json`.
- `previa.html`: a página (mapa, pulo, chegada numa arena, escolha de exemplo). Os trechos citados são da Bíblia Livre: conferir com `books/` se ela mudar.
- Os caminhos apontam para `/tmp/ar`. Rascunho: `ESC=.5 AM=14 v/bin/python a3.py`; final: `AM=36 v/bin/python a3.py -f` (3 a 6 minutos). Um desenho por vez: dois juntos estouram a memória.
- Jesus não aparece nas cenas.

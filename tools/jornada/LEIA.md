# Jornada do Connect Play: arenas por nível (prévia, fora do app)

Ideia do Roger (27/12/2026): uma arena a cada 5 níveis, com cinco pedras até a seguinte, e o avatar da pessoa pulando de pedra em pedra. Prévia no artefato privado `47cca8f5-3d1a-4669-84dd-2cb2d09c4886`. **Nada disto está no app.** As oito arenas foram aprovadas por ele em 27/12/2026; entram por etapas, conforme os jogos (quatro na abertura). O criador de avatar, a loja e as recompensas foram pedidos no mesmo dia: falta ele aprovar.

- `kit.py`: peças comuns (câmera, luz, materiais, casas, muros, árvores, água, bichos, `degraus`). `a1.py` a `a8.py`: uma arena por arquivo. `nuv.py`: nuvens que cobrem as emendas. Desenho em Blender por código (`bpy` 5.0.1, Python 3.11), câmera reta a 36 graus, imagem de 900 x 2000.
- `lugares(i)` dá as cinco pedras de cada arena; cada `aN.py` grava as posições em JSON, e `monta.py` as põe na página. Nada da arena pode subir além de 985 pixels, a partir de baixo, no lado da primeira pedra: esconderia a pedra.
- `bichos3.cpp`: camelo, ovelha, boi e nuvens. Personagens das cenas: `./esc <id> <id>.bin 1.3 "" <id>.json`.
- `previa.html`: a página inteira (mapa, avatar, loja, recompensas), escrita à mão; as posições das peças ficam em `PC`. Os trechos citados são da Bíblia Livre: conferir com `books/` se ela mudar.
- Os caminhos apontam para `/tmp/ar`. Rascunho: `ESC=.5 AM=14 v/bin/python a3.py`; final: `AM=36 v/bin/python a3.py -f` (3 a 6 minutos). Um desenho por vez: dois juntos estouram a memória.
- Jesus não aparece nas cenas.

## Avatar, loja e recompensas (27/12/2026)

- Avatar em camadas 2D: cada peça é esculpida em 3D, fotografada sozinha, em cinza, e colorida na página (`tabela`, `camada`). `t_` recebe a cor escolhida, `f_` tem cor própria, `e_` é estampa, `m_` apaga o cabelo que ficaria em cima do boné ou do chapéu e a camisa que ficaria fora do macacão. A ordem das peças está em `ordem`.
- `guarda.cpp` (usa os `.h` de `tools/personagens`): `SX` 0 homem e 1 mulher, `PO` 0 parado e 1 no pulo. `SX=1 PO=0 ./guarda g10.bin g10.json`, um para cada combinação.
- `camada.py SX PO escala amostras [peças]`: fotografa (`SAI` é a pasta). Final: `.85 16` parado e `.42 10` no pulo; uns 25 minutos ao todo. Estampas em `estampas/`, brancas em fundo transparente, 768 pixels; copiar para `/tmp/ar/gr`.
- `junta_folha.py`: junta tudo em quatro folhas (`pecas-<SX><PO>.webp`) e grava `pecas.json`, que vai em `PC` na página. `icones.py` e `ico_corta.py`: moedas, gemas e baús.
- Peça nova: esculpir em `guarda.cpp`, fotografar nas quatro combinações, refazer as folhas, acrescentar em `IT` (nome e preço), em `COR_` e na aba dela em `painel`.
- Preços em `IT`: `m` moedas, `g` gemas, `nv` prêmio de um nível (não se vende). Recompensas em `premio(n)`. Conta atual: 1.710 moedas e 15 gemas até o nível 17; a loja inteira custa 1.740 e 36.
- **Regra (Lei 15.211/2025, art. 20):** baú com conteúdo fixo, mostrado antes de abrir, sem sorteio, e nada vendido por dinheiro. Avatar só com opções prontas, sem foto nem texto livre (menores no grupo).
- Cabelo e tom de pele são sempre grátis.
- `testa.py`: confere peças, preços e 700 toques sorteados no criador.

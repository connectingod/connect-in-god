# Jornada do Connect Play: arenas por nível, avatar, loja e recompensas

Ideia do Roger (27/12/2026): uma arena a cada 5 níveis, com cinco pedras até a seguinte, e o avatar da pessoa pulando de pedra em pedra. **No app desde 27/12/2026, só na conta do administrador**, a pedido dele: página `jogos/jornada.html`, imagens em `jogos/jornada/`. As oito arenas foram aprovadas; entram por etapas, conforme os jogos (quatro na abertura). A primeira prévia, fora do app, é o artefato privado `47cca8f5-3d1a-4669-84dd-2cb2d09c4886`.

## No app

- Cartão em `cpJorn` (aba Jogos), que chama `jgAbre('jornada')`. O nível é o de `cpNv`, passado por `CIGJ.nivel()` (`n`, `f` pontos que faltam, `w`, `tot`, `ex`).
- Progresso em `cig-jogos`: `jor` (de verdade) ou `jorx` (com Ver tudo liberado): `vn` último nível alcançado na tela, `moedas`, `gemas`, `tem` (peças compradas ou ganhas), `rec` (níveis já recebidos), `av` (o avatar), `salvo` e `oito` (mostrar as oito arenas). `valida` arruma dado estragado. Figura do cartão em `cig-jog-av` (e `cig-jog-avx`). Só no aparelho: antes de abrir a todos, levar para `S` e o backup (`clCobre`), junto com os outros jogos.
- Se o nível subiu desde a última vez, `alcanca` faz o avatar pular até a pedra nova e mostra a arena. Moedas e gemas vêm só das recompensas.
- `volta()` devolve true se fechou alguma coisa por cima do mapa: o X do app (`#jg-x`) chama antes de fechar. O canto de cima, à direita, fica livre para ele.
- Subir, descer e moedas de teste só aparecem no exemplo (`EX`). A chave das oito arenas aparece nos dois: tirar ao abrir a todos.
- Imagem trocada: subir o `?v=` dela na página e, se for `mini-` ou `padrao`, também em `cpJorn`. Nada disso passa pelo `sw.js`.
- Testes: `tools/testes/jornada.py` (dentro do app) e `tools/jornada/testa.py` (peças, preços e toques sorteados).

## Arenas

- `kit.py`: peças comuns (câmera, luz, materiais, casas, muros, árvores, água, bichos, `degraus`). `a1.py` a `a8.py`: uma arena por arquivo. `nuv.py`: nuvens que cobrem as emendas. Desenho em Blender por código (`bpy` 5.0.1, Python 3.11), câmera reta a 36 graus, imagem de 900 x 2000.
- `lugares(i)` dá as cinco pedras de cada arena; cada `aN.py` grava as posições em JSON, e `monta.py` as põe na página. Nada da arena pode subir além de 985 pixels, a partir de baixo, no lado da primeira pedra: esconderia a pedra.
- `bichos3.cpp`: camelo, ovelha, boi e nuvens. Personagens das cenas: `./esc <id> <id>.bin 1.3 "" <id>.json`.
- Na página: `AR` (arenas), `PE` (posição das pedras) e `PC` (posição das peças do avatar). Os trechos citados são da Bíblia Livre: conferir com `books/` se ela mudar.
- Os caminhos apontam para `/tmp/ar`. Rascunho: `ESC=.5 AM=14 v/bin/python a3.py`; final: `AM=36 v/bin/python a3.py -f` (3 a 6 minutos). Um desenho por vez: dois juntos estouram a memória.
- Jesus não aparece nas cenas.

## Avatar, loja e recompensas (27/12/2026)

- Avatar em camadas 2D: cada peça é esculpida em 3D, fotografada sozinha, em cinza, e colorida na página (`tabela`, `camada`). `t_` recebe a cor escolhida, `f_` tem cor própria, `e_` é estampa, `m_` apaga o cabelo que ficaria em cima do boné ou do chapéu e a camisa que ficaria fora do macacão. A ordem das peças está em `ordem`.
- `guarda.cpp` (usa os `.h` de `tools/personagens`): `SX` 0 homem e 1 mulher, `PO` 0 parado e 1 no pulo. `SX=1 PO=0 ./guarda g10.bin g10.json`, um para cada combinação.
- `camada.py SX PO escala amostras [peças]`: fotografa (`SAI` é a pasta). Final: `.85 16` parado e `.42 10` no pulo; uns 25 minutos ao todo. Estampas em `estampas/`, brancas em fundo transparente, 768 pixels; copiar para `/tmp/ar/gr`.
- `junta_folha.py`: junta tudo em quatro folhas (`pecas-<SX><PO>.webp`) e grava `pecas.json`, que vai em `PC`, em `jogos/jornada.html` (as folhas, em `jogos/jornada/`). `icones.py` e `ico_corta.py`: moedas, gemas e baús.
- Peça nova: esculpir em `guarda.cpp`, fotografar nas quatro combinações, refazer as folhas, acrescentar em `IT` (nome e preço), em `COR_` e na aba dela em `painel`.
- Preços em `IT`: `m` moedas, `g` gemas, `nv` prêmio de um nível (não se vende). Recompensas em `premio(n)`. Conta atual: 1.710 moedas e 15 gemas até o nível 17; a loja inteira custa 1.740 e 36.
- **Regra (Lei 15.211/2025, art. 20):** baú com conteúdo fixo, mostrado antes de abrir, sem sorteio, e nada vendido por dinheiro. Avatar só com opções prontas, sem foto nem texto livre (menores no grupo).
- Cabelo e tom de pele são sempre grátis.

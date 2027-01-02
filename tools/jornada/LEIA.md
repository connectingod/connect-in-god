# Jornada do Connect Play: arenas por nível, avatar, loja e recompensas

Ideia do Roger (27/12/2026): uma arena a cada 5 níveis, com cinco pedras até a seguinte, e o avatar da pessoa pulando de pedra em pedra. **No app desde 27/12/2026, só na conta do administrador**, a pedido dele: página `jogos/jornada.html`, imagens em `jogos/jornada/`. As oito arenas foram aprovadas; entram por etapas, conforme os jogos (quatro na abertura). A primeira prévia, fora do app, é o artefato privado `47cca8f5-3d1a-4669-84dd-2cb2d09c4886`.

## No app

- Cartão da trajetória em `rJog`, de `jogos/connect-play.html` (172 px de altura desde 1º/1/2027): usa `arena-N.webp`, as nuvens na quinta pedra e as pedras de `PE`, cópia do `PE` desta página. **Mudou aqui, mudar lá**; `jornada.py` compara os dois e confere as 40 pedras.
- Da Connect Shop, lidos em `LJ`: comemoração (`comemora`, com `gesto`, do avatar), rastro do pulo (`rasta`, com as partículas de `play/efeitos.js`) e companheiro (`#cb`, ao lado do avatar).
- Avatar fora da Jornada (mesmo pedido): o botão Montar avatar, no perfil do Connect Play, abre esta página com `CIGJ.quer='avatar'` (`SO`, `abreSo`, `salvaSo`, classe `so` no `html`): só o criador, sem mapa e sem baixar as arenas. Salvar refaz a figura e volta ao Connect Play; o X volta sem salvar. O botão redondo do mapa continua, com um lápis no lugar do balão.
- Nome da arena: a placa fica na emenda de baixo de cada arena. Embaixo da arena 1 há uma sobra (`#ch0`, com a nuvem `n0`), senão a placa dela para atrás do botão Jogar e não dá para rolar até ler (defeito visto pelo Roger em 28/12/2026). Mudou a altura da barra de baixo: conferir `#ch0` e a conta de `li.onclick`. O nível é o de `cpNv`, passado por `CIGJ.nivel()` (`n`, `f` pontos que faltam, `w`, `tot`, `ex`).
- Progresso em `cig-jogos`: `jor` (de verdade) ou `jorx` (com Ver tudo liberado): `vn` último nível alcançado na tela, `moedas`, `gemas`, `tem` (peças compradas ou ganhas), `rec` (níveis já recebidos), `av` (o avatar), `salvo` e `oito` (mostrar as oito arenas). `valida` arruma dado estragado e traz o avatar antigo, em 2D; `limpa` confere as peças com o guarda-roupa. Figura do cartão em `cig-jog-fig` (e `cig-jog-figx`). Só no aparelho: antes de abrir a todos, levar para `S` e o backup (`clCobre`), junto com os outros jogos.
- Se o nível subiu desde a última vez, `alcanca` faz o avatar pular até a pedra nova e mostra a arena. Moedas e gemas vêm só das recompensas.
- `volta()` devolve true se fechou alguma coisa por cima do mapa: o X do app (`#jg-x`) chama antes de fechar. O canto de cima, à direita, fica livre para ele.
- Subir, descer e moedas de teste só aparecem no exemplo (`EX`). A chave das oito arenas aparece nos dois: tirar ao abrir a todos.
- Recompensas no caminho (28/12/2026, pedido do Roger): pequenas ao lado da pedra (`.rw`, de 11% a 13,5% da largura; recebida, 8,5% com o visto verde), com a área do toque maior que o desenho. Grandes só em `recebe` (`jornada/g-*.webp` e `avatar/p-*.webp`); ao fechar, moedas e gemas voam para o contador.
- Imagem trocada: subir o `?v=` dela na página e, se for `arena-`, `nuvem-`, `g-` ou `i-`, também em `connect-play.html`. A pasta `avatar/` tem carimbo próprio. Nada disso passa pelo `sw.js`.
- Testes: `tools/testes/jornada.py` (dentro do app) e `tools/jornada/testa.py` (peças, preços e toques sorteados).

## Arenas

- `kit.py`: peças comuns (câmera, luz, materiais, casas, muros, árvores, água, bichos, `degraus`). `a1.py` a `a8.py`: uma arena por arquivo. `nuv.py`: nuvens que cobrem as emendas. Desenho em Blender por código (`bpy` 5.0.1, Python 3.11), câmera reta a 36 graus, imagem de 900 x 2000.
- `lugares(i)` dá as cinco pedras de cada arena; cada `aN.py` grava as posições em JSON, e `monta.py` as põe na página. Nada da arena pode subir além de 985 pixels, a partir de baixo, no lado da primeira pedra: esconderia a pedra.
- `bichos3.cpp`: camelo, ovelha, boi e nuvens. Personagens das cenas: `./esc <id> <id>.bin 1.3 "" <id>.json`.
- Na página: `AR` (arenas) e `PE` (posição das pedras). Os trechos citados são da Bíblia Livre: conferir com `books/` se ela mudar.
- Os caminhos apontam para `/tmp/ar`. Rascunho: `ESC=.5 AM=14 v/bin/python a3.py`; final: `AM=36 v/bin/python a3.py -f` (3 a 6 minutos). Um desenho por vez: dois juntos estouram a memória.
- Jesus não aparece nas cenas.

## Avatar, loja e recompensas

- **Avatar em 3D desde 28/12/2026: guia em `tools/avatar/LEIA.md`.** O de 27/12, em camadas 2D, saiu; as ferramentas dele estão no git.
- Lista de peças (28/12/2026, pedido do Roger): quatro por fileira, só figura e preço. O nome sai em `#nm`, embaixo do boneco, ao tocar na peça (`nomeia`) ou ao abrir a aba (`nomeAba`, a peça vestida); o `aria-label` do cartão diz nome e preço (`falaP`). Só as minhas é uma chave na linha da primeira seção.
- Criador: abas em `ABAS`, seções de cada aba em `SEC`, vista da câmera em `VT`. `veste` tira o que não combina: vestido, túnica e armadura ficam no lugar da camisa e da calça, e `PORCIMA` diz que casaco cabe por cima. Tocar de novo tira o acessório.
- Dá para experimentar tudo. Salvar só com o que é da pessoa (`faltam`): Comprar soma o que falta, e Tirar volta para a roupa salva.
- Preços no catálogo: `m` moedas, `g` gemas, `nv` prêmio de um nível (não se vende). Recompensas em `premio(n)`; a roupa de cada terceiro nível em `PV`. Conta atual: 1.710 moedas e 15 gemas até o nível 17; na loja, 12.120 moedas e 68 gemas, de propósito: a pessoa escolhe, e não compra tudo.
- `icones.py` e `ico_corta.py`: moedas, gemas e baús pequenos (`i-*.webp`). Os grandes são de `tools/avatar/icones.py`.
- **Regra (Lei 15.211/2025, art. 20):** baú com conteúdo fixo, mostrado antes de abrir, sem sorteio, e nada vendido por dinheiro. Avatar só com opções prontas, sem foto nem texto livre (menores no grupo).
- Cabelo, barba, pele e olhos são sempre grátis.

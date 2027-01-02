# Avatar em 3D da Jornada (28/12/2026, pedido do Roger de 27/12)

Boneco próprio da pessoa, esculpido em código, com 303 peças (101 de graça). Substitui o avatar em camadas 2D, que saiu do app. Só na prévia do administrador, junto com a Jornada.

O pedido dele: avatar em 3D; mais roupas, acessórios, óculos escuros e coloridos e cabelos; **sem escolher a cor da roupa** (cada peça já vem com as cores prontas, e por isso há mais peças); camisas de botão, polo e roupa de praia com estampa, **sem sunga, biquíni nem maiô**; recompensas pequenas no caminho e grandes só na hora de receber.

## No app

- `jogos/avatar/avatar.js` (motor e catálogo), `*.bin` (peças: `0-` corpo masculino, `1-` feminino, `x-` serve aos dois), `t-<lugar>-<corpo>.webp` (miniaturas, 8 por linha, 168 px), `p-<peça>-<corpo>.webp` (prêmios de nível, grandes), `padrao-` e `rosto-` (figura de quem ainda não criou o avatar). **Tudo gerado por `leva.py`: não mexer ali.**
- Só é baixado depois que o mapa aparece. Cada visual pede de 6 a 12 peças, cerca de 80 KB cada uma. Usa `3d/three-0.188.0.js`, que ganhou `SkinnedMesh`, `Skeleton`, `Bone` e `ShadowMaterial` (lista em `tools/3d/three-partes.js`).
- `AVV`, em `jogos/jornada.html`, é a versão de tudo da pasta. `leva.py` e `tools/publicar.sh` carimbam.
- Visual guardado em `cig-jogos` › `jor.av`: `{v:3, sx, pele, iris, L:[masculino, feminino]}`, cada corpo com `cab, cabc, bar` e um id por lugar (`LUG`). `cig-jog-fig` é a figura dos cartões (330 x 474; `padrao-*.webp`, 440 x 632) e `cig-jog-ro`, o rosto redondo; a chave antiga, `cig-jog-av`, é apagada.
- Visual do avatar antigo: `V2`, `V2C` e `doisD` trocam cada peça pela mais parecida. **Id de peça não muda nem é reaproveitado:** fica guardado no aparelho de quem usa.
- Sem WebGL, a pessoa escolhe pelas miniaturas. Sem internet, fica a figura parada, com aviso. Celular lento baixa a nitidez sozinho, só no criador (`ajusta.k`).
- Um desenhista só (`Palco`), que passa do mapa para o criador (`leva`). No mapa, uns 30 quadros por segundo, e só com o avatar à vista.

## Fontes (`web/`)

- `motor.js`: leitura das peças, esqueleto de 23 ossos (mais um para o objeto e dois por mão para os dedos, desde 2/1/2027), cinemática e `pesos`: cada ponto da roupa dobra como a pele que está debaixo dele. Tronco e manga são medidos em separado, porque pano largo na cintura fica mais perto do braço do que do corpo; de que lado da costura do ombro o ponto está vem no arquivo da peça (`l` no cabeçalho, `p.L`). Jeitos de dobrar: `pele`, `corpo` (calças), `blusa`, `saia` e `casaco` (casaco comprido e saia justa, que vão com a coxa).
- `tecido.js`: materiais, relevo de cada tecido e o sombreador. `uCo` esconde o que está por baixo de outra peça; `uAp` e `uTk` encostam a peça de baixo no corpo, na direção de fora para dentro (encolher pela normal vira o pano fino do avesso); `uCh` e `uCm` apertam o cabelo sob o chapéu; `uLd` esconde o lado da camisa sob jaqueta de manga comprida. `aG` (feito em `geo`) acerta a luz no pano esticado da axila com o braço erguido.
- `estampa.js`: tecidos que se repetem (`TEC`), desenhos da frente e das costas (`ART`) e jeans, pintados em canvas. Nada baixado, nada de marca. Texto da Bíblia exato, na Bíblia Livre.
- `itens.js`: catálogo. `cima, sobre, baixo, int, pe, chap, ocu, pes, bri, rel, pul, cos, mao`; preço em `m()` moedas, `g()` gemas ou `nv()` prêmio de nível; sem preço, já é da pessoa. Cabelo, barba, pele e olhos são sempre grátis.
- `boneco.js`: `FORMA` diz o que cada forma cobre e quanto afasta as peças de cima; `APERTA`, o chapéu; `MAO`, o que a mão segura (ver Objetos na mão); `vestir(visual)` monta tudo.
- `vida.js`: parado, pulo, aceno, comemoração e os gestos da Connect Shop (`GESTOS`, `gesto(b, nome, u)`: cada um é uma volta que emenda na seguinte). `connect-play.html` tira 14 quadros de cada um; a Jornada os usa ao vivo.

## Esculpir

`bash tools/avatar/prepara.sh` monta `/tmp/av` (os caminhos são esses) e compila. Servir a pasta: `cd /tmp/av && python3 -m http.server 8140`.

- `corpo.cpp` e `p_*.cpp`: uma função por forma; `lista.h` diz quais existem. `./esc fim 0 camiseta` faz uma peça; `tudo.sh`, todas (uns 5 minutos). Peça comum aos dois corpos: `./esc bin 1 o_redondo` e copiar para `fim/x-o_redondo.bin`.
- Costura funda em pano fino abre fresta: até 0,0016 no sulco. Peça menor que 3 mm pede grade menor e `erro` baixo. Dobra em casca (barra oca) entra pela folga (`extra` em `blusa`), nunca subtraída por fora: some a espessura e a barra fica furada.
- Onde o corpo dobra, a malha tem pontos de sobra (`parab`, em `main.cpp`): triângulo grande no quadril vira corda no pulo e a calça aparece por cima da camisa. Roupa nova que dobra entra em `roupa()` e, se passar de uma perna à outra, em `saiao()`.
- Calça tem vão entre as pernas (`entreP`) e barra que cobre o calcanhar.
- `visual.py` (visual inteiro, várias vistas), `sorteia.py` (visuais sorteados com as regras do criador) e `grande.py` (peça sozinha, ampliada). **Olhar as três antes de publicar:** os defeitos aparecem na combinação, não na peça. E olhar também com os braços erguidos e no ar (`sorteia.py foto 30 7 c3 "b.pose(A.pulo(b,.52,0))"`; `A.festa(b,1,.5)` é a comemoração): parado, quase tudo parece certo.
- `atravessa.py`: veste 924 combinações, parado, agachado, no ar e comemorando, e mede quanto a peça de baixo aparece por cima da de cima (uns 5 minutos). Aponta também o que é normal (mão na frente da calça, calça dentro da bota): abaixo de uns 3%, em geral, é isso; acima, olhar.
- `miniaturas.py mini` (antes, para refazer só um lugar, copiar os `.webp` do app para `mini/`, porque `leva.py` apaga o que não estiver lá; prêmio de nível: `premio.py mini <peça>`), `padroes.py mini` e `icones.py` (moedas, gemas e baús grandes): fotos. Depois, `python3 tools/avatar/leva.py /tmp/av`.

## Objetos na mão (2/1/2027, pedido do Roger)

- `MAO`, em `boneco.js`: `f` e `n` dizem onde o objeto fica na mão; `at`, lugar fixo no chão; `E` ou `D`, a pose do braço, com `d: [base, meio]`, quanto os quatro dedos fecham. O polegar não mexe.
- **Bíblia, refeita no mesmo dia à tarde** (ele achou errada a primeira, em que a mão só encostava por cima da capa): a palma fica atrás do livro, os quatro dedos dobram por baixo e fecham na borda, e a cruz aparece inteira. `ff` corrige a mão mais curta do corpo feminino. `gp`: o livro fica de pé e a capa se vira para onde a palma olha, para não atravessar o braço nas palmas, no pulo e na dança. `lz` leva o antebraço para a frente quando a manga é grossa (`grossa`: casacos e túnica), e com o braço erguido o livro se afasta do pano.
- Pedidos dele: a Bíblia vai na mão, com o braço para baixo, ao lado do corpo, nunca na frente dele; a bola aparece inteira, ao lado do corpo; o braço da prancha não pode parecer torto (passa por trás, e os dedos seguram a borda de fora).
- Roupa larga e saia rodada afastam o braço sozinhas (`lg`, `sa`), e a manga grossa empurra a prancha para a frente (`lz`). Pose nova: olhar com casaco longo, saia rodada, túnica com manto e nos dois corpos.
- `testa_mao.py` experimenta uma pose sem mudar o arquivo: `python3 testa_mao.py foto q,q3,ql bb_vinho "{l:'E',...}"`, ou `-` para a que está valendo; `'px_sol|{"sobre":"ca_longo"}'` troca a roupa. `mao_roupas.py` mostra a mão com muitas roupas de uma vez, parado ou num gesto (`A.festa`, `A.pulo`, `A.gesto`): olhar casaco longo, camisa social, moletom, túnica, camiseta larga e os dois corpos. As vistas `mf`, `mo` e `ml` chegam perto da mão.
- Boné: a aba nasce na borda da copa (`BocaB`, em `p_chapeu.cpp`), calculada para cada ângulo em volta da cabeça. Altura própria para a aba abria uma brecha com a testa aparecendo. Cabelo debaixo de chapéu não faz sombra: a sombra saía do cabelo solto e marcava o pano.

## Peça nova

1. Só cor ou estampa nova: uma linha em `itens.js`. Forma nova: função em `p_*.cpp`, `lista.h`, `FORMA`, e a seção dela em `SEC`, na Jornada.
2. `cp` de `web/` para `/tmp/av/web`, `miniaturas.py` do lugar, `leva.py`. Mudança só de código, sem peça nova: `leva.py js`.
3. `python3 tools/jornada/testa.py` confere arquivo, miniatura, preço e regras, com 700 toques sorteados; `tools/testes/jornada.py`, a Jornada dentro do app.

## Regras

- Opções prontas, sem foto nem texto livre (menores no grupo). Sem roupa de banho e sem nada transparente.
- Nada vendido por dinheiro, baú com conteúdo fixo e mostrado antes (Lei 15.211/2025, art. 20).
- Sem marca de verdade: o time, a letra e os logos são nossos.

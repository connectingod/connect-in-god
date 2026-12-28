# Avatar em 3D da Jornada (28/12/2026, pedido do Roger de 27/12)

Boneco próprio da pessoa, esculpido em código, com 303 peças (101 de graça). Substitui o avatar em camadas 2D, que saiu do app. Só na prévia do administrador, junto com a Jornada.

O pedido dele: avatar em 3D; mais roupas, acessórios, óculos escuros e coloridos e cabelos; **sem escolher a cor da roupa** (cada peça já vem com as cores prontas, e por isso há mais peças); camisas de botão, polo e roupa de praia com estampa, **sem sunga, biquíni nem maiô**; recompensas pequenas no caminho e grandes só na hora de receber.

## No app

- `jogos/avatar/avatar.js` (motor e catálogo), `*.bin` (peças: `0-` corpo masculino, `1-` feminino, `x-` serve aos dois), `t-<lugar>-<corpo>.webp` (miniaturas, 8 por linha, 168 px), `p-<peça>-<corpo>.webp` (prêmios de nível, grandes), `padrao-` e `rosto-` (figura de quem ainda não criou o avatar). **Tudo gerado por `leva.py`: não mexer ali.**
- Só é baixado depois que o mapa aparece. Cada visual pede de 6 a 12 peças, cerca de 80 KB cada uma. Usa `3d/three-0.188.0.js`, que ganhou `SkinnedMesh`, `Skeleton`, `Bone` e `ShadowMaterial` (lista em `tools/3d/three-partes.js`).
- `AVV`, em `jogos/jornada.html`, é a versão de tudo da pasta. `leva.py` e `tools/publicar.sh` carimbam.
- Visual guardado em `cig-jogos` › `jor.av`: `{v:3, sx, pele, iris, L:[masculino, feminino]}`, cada corpo com `cab, cabc, bar` e um id por lugar (`LUG`). `cig-jog-fig` é a figura do cartão e `cig-jog-ro`, o rosto redondo; a chave antiga, `cig-jog-av`, é apagada.
- Visual do avatar antigo: `V2`, `V2C` e `doisD` trocam cada peça pela mais parecida. **Id de peça não muda nem é reaproveitado:** fica guardado no aparelho de quem usa.
- Sem WebGL, a pessoa escolhe pelas miniaturas. Sem internet, fica a figura parada, com aviso. Celular lento baixa a nitidez sozinho, só no criador (`ajusta.k`).
- Um desenhista só (`Palco`), que passa do mapa para o criador (`leva`). No mapa, uns 30 quadros por segundo, e só com o avatar à vista.

## Fontes (`web/`)

- `motor.js`: leitura das peças, esqueleto de 23 ossos, peso de cada ponto pela posição (roupa e corpo no mesmo lugar dobram igual) e cinemática.
- `tecido.js`: materiais, relevo de cada tecido e o sombreador. `uCo` esconde o que está por baixo de outra peça; `uAp` e `uTk` encostam a peça de baixo no corpo, na direção de fora para dentro (encolher pela normal vira o pano fino do avesso); `uCh` e `uCm` apertam o cabelo sob o chapéu.
- `estampa.js`: tecidos que se repetem (`TEC`), desenhos da frente e das costas (`ART`) e jeans, pintados em canvas. Nada baixado, nada de marca. Texto da Bíblia exato, na Bíblia Livre.
- `itens.js`: catálogo. `cima, sobre, baixo, int, pe, chap, ocu, pes, bri, rel, pul, cos, mao`; preço em `m()` moedas, `g()` gemas ou `nv()` prêmio de nível; sem preço, já é da pessoa. Cabelo, barba, pele e olhos são sempre grátis.
- `boneco.js`: `FORMA` diz o que cada forma cobre e quanto afasta as peças de cima; `APERTA`, o chapéu; `MAO`, o que a mão segura; `vestir(visual)` monta tudo.
- `vida.js`: parado, pulo, aceno e comemoração.

## Esculpir

`bash tools/avatar/prepara.sh` monta `/tmp/av` (os caminhos são esses) e compila. Servir a pasta: `cd /tmp/av && python3 -m http.server 8140`.

- `corpo.cpp` e `p_*.cpp`: uma função por forma; `lista.h` diz quais existem. `./esc fim 0 camiseta` faz uma peça; `tudo.sh`, todas (uns 5 minutos). Peça comum aos dois corpos: `./esc bin 1 o_redondo` e copiar para `fim/x-o_redondo.bin`.
- Costura funda em pano fino abre fresta: até 0,0016 no sulco. Peça menor que 3 mm pede grade menor e `erro` baixo.
- `visual.py` (visual inteiro, várias vistas), `sorteia.py` (visuais sorteados com as regras do criador) e `grande.py` (peça sozinha, ampliada). **Olhar as três antes de publicar:** os defeitos aparecem na combinação, não na peça.
- `miniaturas.py mini`, `padroes.py mini` e `icones.py` (moedas, gemas e baús grandes): fotos. Depois, `python3 tools/avatar/leva.py /tmp/av`.

## Peça nova

1. Só cor ou estampa nova: uma linha em `itens.js`. Forma nova: função em `p_*.cpp`, `lista.h`, `FORMA`, e a seção dela em `SEC`, na Jornada.
2. `cp` de `web/` para `/tmp/av/web`, `miniaturas.py` do lugar, `leva.py`.
3. `python3 tools/jornada/testa.py` confere arquivo, miniatura, preço e regras, com 700 toques sorteados; `tools/testes/jornada.py`, a Jornada dentro do app.

## Regras

- Opções prontas, sem foto nem texto livre (menores no grupo). Sem roupa de banho e sem nada transparente.
- Nada vendido por dinheiro, baú com conteúdo fixo e mostrado antes (Lei 15.211/2025, art. 20).
- Sem marca de verdade: o time, a letra e os logos são nossos.

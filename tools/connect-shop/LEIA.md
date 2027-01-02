# Connect Play: a área (ranking, conquistas, Connect Shop e perfil com o quarto)

Página `jogos/connect-play.html`, no app desde 1º/1/2027, só na conta do administrador. Abre em `#pl-sh` (`plAbre`, no index.html), que passa `window.CIGP`; sozinha, só mostra um aviso. Um visual só, escuro, em qualquer tema. As contas de nível, pontos e ranking ficam no index.html: ver `tools/jogos/LEIA.md`. Decisões do Roger e o que falta: `tools/guia/pendencias-jogos.md`.

## Como a página funciona

- `CIGP`: `dados()` (tudo o que a tela mostra: nível, temas, meses, conquistas), `vizinhos` (pessoas inventadas), `emb` e `mold` (desenhos), `exemplo`, `ranking`, `moldura` e `vistos` (gravam a escolha), `abre(jogo, quer)` (abre por cima, em `#jg-sh`), `toque()` (o botão voltar do Android conta com os toques), `pronto()` e `fecha()`. O app chama na página `atualiza(parte)` ao voltar de um jogo, `volta()` antes de fechar, `fimJogo()` no fim da partida e `solta()` ao sair.
- Guardado em `cig-jogos`, só no aparelho: `cp` (de verdade) ou `cpx` (Ver exemplo) tem `tem` (itens), `uso`, `med`, `tro` e `rec`; moedas e gemas são as da Jornada (`jor` ou `jorx`). `valida` arruma dado estragado e só deixa em uso o que é da pessoa.
- **Barra das partes (`#ab`), desde 2/1/2027:** fixa embaixo, fora da rolagem (`#sc` termina em `--ba`, a altura dela). O app pinta a faixa de baixo do iPhone da mesma cor (`#pl-sh`, no index.html): mudar uma cor pede mudar a outra. As colunas da esquerda e da direita precisam somar o mesmo, senão o rosto sai do meio. `marca()` põe `body.ini` em Jogos, a única parte com a prévia e o cartão do nível. Com uma folha aberta, `FUN` esconde do leitor de tela a página e a barra.
- **Escudos:** `esc` desenha com o número; `escL`, com a logo (`escl-1` a `escl-8`), só na lista das Conquistas.
- **Conquistas, desde 2/1/2027:** `receber()` monta o bloco Para receber (três itens à vista; `data-rec="*"` recebe tudo) e `cqp` guarda a divisão aberta (`ins`, `med` ou `emb`); `vai('cq','med')` abre direto numa delas. `D.novos` só zera quando Emblemas aparece.
- **Ranking:** `foraT(L)` mostra a própria pessoa abaixo do 10º lugar.
- **Loja:** `agora()` escolhe o melhor de cada parte que o saldo paga; `perto()`, os três mais próximos. Uma gema vale 50 moedas só para pôr em ordem (`vale`).
- Aba Jogos: `J_A` (abertura), `J_S` (setembro) e `J_D` (sem data, título Mais para a frente).
- Partes em `DR`: `rJog`, `rRk`, `rPf`, `rCq` e `rLj`. Folha que sobe: `abre(html, nome)`. Entrega da medalha: `entrega`; no progresso de verdade é só demonstração.
- **Avatar:** as comemorações são 14 quadros tirados do boneco em 3D da própria pessoa (`pede`, `quadros`), guardados no Cache Storage (`cig-play`) até o visual mudar. Enquanto não ficam prontos, aparece a figura parada (`.st`). `sp(gesto, 1)` desenha.
- Medidas do quarto em `--q` (1% da largura, posto por `mede`): `cqw` não existe antes do iOS 16.
- `jogos/play/`: imagens e `efeitos.js` (sons e partículas, usados também pelos jogos e pela Jornada). `tools/publicar.sh` carimba a versão (`PLV`).
- Número dentro de selo, botão ou medalha: conferir com `tools/testes/centro.py`. Em 1º/1/2027 o Roger viu o nível torto no escudo: a regra `.nv img`, do controle, pegava também a imagem do escudo.
- Testes: `tools/testes/play.py`, `jogos.py`, `linha.py` e `jornada.py`. `confere.py` compara cada trecho citado com `books/`.

## O quarto

- `ren/quarto.py`: uma câmera só (900 x 1170) para tudo. Cada peça sai sozinha, no lugar dela, com a própria sombra, e por isso qualquer combinação encaixa. `par-*` e `pis-*` são a sala; `bri-*` é só a luz da peça, somada por cima do fundo (`mix-blend-mode:screen`); `mi-*` é a peça para o cartão da loja. `med` grava `q/medidas.json`, com o lugar da imagem da televisão, dos lugares da parede e da estante, do pôster, da janela, do avatar e do bicho. `ren/monta.py` junta as camadas para conferir antes. `ren/tudo.sh` refaz tudo (uns 40 minutos).
- `ren/poster.py`: os nove pôsteres, com a arte do app. `quarto_img.py`: corta as camadas e escreve `quarto.js` (`QR` lugar de cada camada, `QM` medidas), que entra na página.
- Na página: `quarto(P, o)` desenha; `gente(k)` junta os dados de uma pessoa; `painel(P)` os números; `fJog(k)` o painel de outra pessoa; `fPonto(k, i)` o que trocar num ponto. `S.uso.pa` (3 lugares) e `S.uso.es` (até 6) guardam o que vai na parede e na estante: `m:` medalha, `c:` conquista, `e:` emblema, `o:` enfeite, `t:` troféu.
- **Instrumentos (`mus`), desde 2/1/2027, pedido do Roger:** onze, um de cada vez, todos pagos (o quarto começa sem nenhum, `COMECO.mus` vazio). Modelados em `ren/instr.py`; `MUS` traz o giro, a escala e o deslocamento de cada um, e `LUG`, o lugar no chão. Até uns 88 cm de altura e 1,1 m de largura: mais do que isso cobre a última prateleira ou sai do quarto. O instrumento ocupa o lugar do bicho, que passa para `QM.bicho2`, à esquerda, espelhado. `prova_instr.py tudo 560 12` tira uma foto de prova em segundos.
- Peça nova: função em `quarto.py`, linha em `PECAS`, linha em `LOJA`, `python3 quarto.py <peça> 32 900`, `python3 quarto.py mi-<peça>` e `quarto_img.py <peça>,<outra>`, que põe só elas em `jogos/play/` e na página (`QR` e `QM`), sem refazer o resto. Sem nomes, `quarto_img.py` refaz tudo e precisa de todas as imagens de `ren/q/`. `marca` (logo) procura `tools/logo/gen.py` duas pastas acima: copiar também para `/home/claude/logo/`. `outfit800.ttf` sai da fonte Outfit (fonttools e brotli).

## Imagens (`ren/`, em Blender por código)

`pip install bpy` (usado o 5.3.1 com Python 3.13; poucos segundos por peça). Os caminhos apontam para `/home/claude/previa`: copiar esta pasta para lá. As imagens finais saem em `site/img/` e vão para `jogos/play/`.

- `pecas.py` lê as partes dos bonecos prontos (`personagens/*.bin`) e as desenha sozinhas: os bichos e quase todos os objetos já estavam esculpidos. `itens.py` faz as da loja; `loja.py`, a barraca.
- `trof.py`: medalhas, troféu, pódio, prateleira e insígnias (`GL`, um desenho por conquista, em cinco faixas). `trof.py medl` faz as três medalhas ainda não ganhas, com a logo (336 x 416, webp 86); a barraca (`loja.py 1100 72`) tem a logo no selo. `trof.py escl` faz os oito escudos com a logo (`marca` lê os traços de `tools/logo/gen.py`; pede `shapely` e `svgpathtools`): se a logo mudar, refazer. Saída em 300 px, webp 86. `cenas.py`: as seis vistas (pede `kit.py`, de `tools/jornada`, e `ver.py`, de `tools/personagens`, em `/tmp/ar/esc`). `ctl.py`: cores do controle.
- `grupo.py`: avatares das pessoas inventadas (`av-*`, `ro-*`), com `tools/avatar/prepara.sh` e a porta 8140. Rosto com a câmera `[.30,.035,2.02,[0,1.468,0],24]`, para não cortar o cabelo.
- `tenda.py`: a moldura da tenda, que o quarto substituiu. `imagens.py` converte tudo.

## Ao abrir a todos

- Ranking de verdade: regras novas no Firestore, um documento por pessoa, lido só quando alguém toca, para não gastar a cota. Só @, avatar e dados dos jogos: sem nome completo, idade, foto, texto livre ou último acesso. As regras devem recusar total acima do máximo possível, porque a conta é feita no celular.
- Medalha do mês automática (decisão do Roger): sem servidor no plano gratuito, cada celular lê os dez primeiros do mês já encerrado, na primeira abertura depois da virada, e entrega o que for da pessoa, uma vez só. Os pontos do mês encerrado não podem mudar.
- Progresso, compras, medalhas e data de início precisam ir para `S` e o backup (`clCobre`), junto com o resto do Connect Play.
- Tirar os avisos de prévia, Ver exemplo e a comparação do quarto.

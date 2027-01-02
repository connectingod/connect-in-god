# Prévia de 28/12/2026: ranking do mês e do ano, conquistas e Connect Shop

Pedido do Roger: montar a prévia agora e **só dar continuidade depois dos personagens em 3D do Quem sou eu?**. Nada disto está no app. Página para ele ver: artefato privado `9aaca147-ccfc-4677-b3d5-7ba561d9886e` (Prévia do Connect Play). Regras, preços e decisões em aberto: `claude/connect-play.md`, no projeto.

Respostas do Roger em 1º/1/2027: o nome é Connect Shop; preços e prêmios ficam como estão; a tenda do avatar é separada do Meu secreto; as medalhas aparecem só no Connect Play, num perfil próprio, com as conquistas dos jogos e a data em que a pessoa começou a usar o Connect Play. O perfil entrou na prévia no mesmo dia (`rPf`, `#perfil`, aberto pelo rosto do avatar no alto).

## Segunda rodada, 1º/1/2027: quarto do jogador

Pedidos do Roger no mesmo dia, todos na prévia:
- **Quarto gamer no lugar da tenda.** É o perfil do Connect Play. Todos começam com o mais simples (TV de tubo, banquinho, caixotes, lâmpada no fio) e melhoram cada peça na loja, com moedas ou gemas. Medalhas, conquistas e emblemas vão para a parede e a estante, no lugar que a pessoa escolher.
- **Painel do jogador.** Tocar em qualquer pessoa do ranking abre o quarto e os números dela. Vale para todos.
- **Metais e pedras.** Conquistas em cinco faixas (bronze, prata, ouro, esmeralda e diamante) e escudo do nível, um por arena (bronze, prata, ouro, platina, esmeralda, safira, ametista e diamante). Medalha do ranking continua só em ouro, prata e bronze.
- **Aba Jogos sem loja e sem tenda**, trajetória com 164 px de altura (eram 352) e o perfil no botão do meio, com o rosto do avatar. Montar avatar fica no perfil.

Como o quarto é feito:
- `ren/quarto.py`: uma câmera só (900 x 1170) para tudo. Cada peça sai sozinha, no lugar dela, com a própria sombra, e por isso qualquer combinação encaixa. `par-*` e `pis-*` são a sala; `bri-*` é só a luz da peça, somada por cima do fundo (`mix-blend-mode:screen`); `mi-*` é a peça para o cartão da loja. `med` grava `q/medidas.json`, com o lugar da imagem da televisão, dos lugares da parede e da estante, do pôster, da janela, do avatar e do bicho. `ren/monta.py` junta as camadas para conferir antes. `ren/tudo.sh` refaz tudo (uns 40 minutos).
- `ren/poster.py`: os nove pôsteres, com a arte do app. `quarto_img.py`: corta as camadas e escreve `site/quarto.js` (`QR` lugar de cada camada, `QM` medidas).
- Na página: `quarto(P, o)` desenha; `gente(k)` junta os dados de uma pessoa; `painel(P)` os números; `fJog(k)` o painel de outra pessoa; `fPonto(k, i)` o que trocar num ponto. `S.uso.pa` (3 lugares) e `S.uso.es` (até 6) guardam o que vai na parede e na estante: `m:` medalha, `c:` conquista, `e:` emblema, `o:` enfeite, `t:` troféu.
- Peça nova: função em `quarto.py`, linha em `PECAS`, linha em `LOJA`, `quarto_img.py`.

## O que há aqui

- `site/`: a página inteira. `dados.js` tem as pessoas de exemplo, os prêmios (`PRM`, `PRA`), as conquistas (`CONQ`, `PRC`) e o catálogo da loja (`LOJA`, `CATS`); `previa.js`, as telas; `emblemas.js` é cópia do index.html; `img/` são as imagens finais.
- `ren/`: de onde vêm as imagens, em Blender por código (`pip install bpy`, usado o 5.3.1 com Python 3.13; poucos segundos por peça). Os caminhos apontam para `/home/claude/previa`: copiar esta pasta para lá.
  - `pecas.py` lê as partes dos bonecos prontos (`personagens/*.bin`) e as desenha sozinhas: os bichos e quase todos os objetos já estavam esculpidos. `itens.py` faz as da loja; `loja.py`, a barraca; `tenda.py`, a moldura da tenda.
  - `trof.py`: medalhas, troféu, pódio, prateleira e insígnias (`GL`, um desenho por conquista, em três metais). `cenas.py`: as seis vistas (pede `kit.py`, de `tools/jornada`, e `ver.py`, de `tools/personagens`, em `/tmp/ar/esc`). `ctl.py`: cores do controle.
  - `grupo.py`: avatares de exemplo e quadros das comemorações (14 por movimento), com `tools/avatar/prepara.sh` e a porta 8140. No app, as comemorações devem ser poses do próprio avatar, como `A.festa`, e não quadros prontos: as contas estão em `AN`.
- A moldura da tenda (`tenda.py`) não é mais usada desde 1º/1/2027: o quarto entrou no lugar.
- `imagens.py` converte para `site/img/`. `confere.py` compara cada trecho citado com `books/`. `toques.py` abre tudo em três tamanhos de tela (servir `site/` na 8150); as três queixas de largura em 320 px são da silhueta do Quem sou eu?, cortada de propósito.

## Ao levar para o app

- Ranking: trocar a semana (`cpSem`) pelas quatro partes do mês; o mês soma as partes, e o ano, os meses. Pede regras novas no Firestore.
- Medalha do mês automática (decisão do Roger, 1º/1/2027): sem servidor no plano gratuito, cada celular lê os dez primeiros do mês já encerrado, na primeira abertura depois da virada, e entrega o que for da pessoa, uma vez só. Os pontos do mês encerrado não podem mudar, e as regras devem recusar total acima do máximo possível, porque a conta é feita no celular.
- A aba Prêmios vira Conquistas; os emblemas e as molduras de hoje entram nela. As abas passam a quatro.
- Perfil do Connect Play: só o que é dos jogos, sem leitura, XP, sequência, nome completo ou idade. Hoje `cpPerfil` mostra os emblemas (`#pfh-cp`) e a moldura (`#pf-md`) no Perfil do app: com a decisão dele, os dois passam para o perfil novo.
- Data de início: ninguém a guarda hoje. Gravar na primeira entrada no Connect Play aberto, uma vez só, junto com o progresso e no backup.
- Progresso, compras, medalhas e tenda precisam ir para `S` e o backup (`clCobre`), junto com o resto do Connect Play.
- O quarto e os números de cada um são vistos por todos (decisão do Roger, 1º/1/2027). Só @, avatar e dados dos jogos: sem nome completo, idade, foto, texto livre ou último acesso. Um documento por pessoa no Firestore, com regras novas, lido só quando alguém toca, para não gastar a cota.
- As medidas do quarto usam `cqw` (iOS 16 em diante). Para o iOS 15, pôr a largura do quarto numa variável de CSS pelo JavaScript.

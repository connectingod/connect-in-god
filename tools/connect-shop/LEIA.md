# Prévia de 28/12/2026: ranking do mês e do ano, conquistas e Connect Shop

Pedido do Roger: montar a prévia agora e **só dar continuidade depois dos personagens em 3D do Quem sou eu?**. Nada disto está no app. Página para ele ver: artefato privado `9aaca147-ccfc-4677-b3d5-7ba561d9886e` (Prévia do Connect Play). Regras, preços e decisões em aberto: `claude/connect-play.md`, no projeto.

Respostas do Roger em 1º/1/2027: o nome é Connect Shop; preços e prêmios ficam como estão; a tenda do avatar é separada do Meu secreto; as medalhas aparecem só no Connect Play, num perfil próprio, com as conquistas dos jogos e a data em que a pessoa começou a usar o Connect Play. O perfil entrou na prévia no mesmo dia (`rPf`, `#perfil`, aberto pelo rosto do avatar no alto).

## O que há aqui

- `site/`: a página inteira. `dados.js` tem as pessoas de exemplo, os prêmios (`PRM`, `PRA`), as conquistas (`CONQ`, `PRC`) e o catálogo da loja (`LOJA`, `CATS`); `previa.js`, as telas; `emblemas.js` é cópia do index.html; `img/` são as imagens finais.
- `ren/`: de onde vêm as imagens, em Blender por código (`pip install bpy`, usado o 5.3.1 com Python 3.13; poucos segundos por peça). Os caminhos apontam para `/home/claude/previa`: copiar esta pasta para lá.
  - `pecas.py` lê as partes dos bonecos prontos (`personagens/*.bin`) e as desenha sozinhas: os bichos e quase todos os objetos já estavam esculpidos. `itens.py` faz as da loja; `loja.py`, a barraca; `tenda.py`, a moldura da tenda.
  - `trof.py`: medalhas, troféu, pódio, prateleira e insígnias (`GL`, um desenho por conquista, em três metais). `cenas.py`: as seis vistas (pede `kit.py`, de `tools/jornada`, e `ver.py`, de `tools/personagens`, em `/tmp/ar/esc`). `ctl.py`: cores do controle.
  - `grupo.py`: avatares de exemplo e quadros das comemorações (14 por movimento), com `tools/avatar/prepara.sh` e a porta 8140. No app, as comemorações devem ser poses do próprio avatar, como `A.festa`, e não quadros prontos: as contas estão em `AN`.
- `imagens.py` converte para `site/img/`. `confere.py` compara cada trecho citado com `books/`. `toques.py` abre tudo em três tamanhos de tela (servir `site/` na 8150); as três queixas de largura em 320 px são da silhueta do Quem sou eu?, cortada de propósito.

## Ao levar para o app

- Ranking: trocar a semana (`cpSem`) pelas quatro partes do mês; o mês soma as partes, e o ano, os meses. Pede regras novas no Firestore e o botão de confirmar o resultado no painel.
- A aba Prêmios vira Conquistas; os emblemas e as molduras de hoje entram nela. As abas passam a quatro.
- Perfil do Connect Play: só o que é dos jogos, sem leitura, XP, sequência, nome completo ou idade. Hoje `cpPerfil` mostra os emblemas (`#pfh-cp`) e a moldura (`#pf-md`) no Perfil do app: com a decisão dele, os dois passam para o perfil novo.
- Data de início: ninguém a guarda hoje. Gravar na primeira entrada no Connect Play aberto, uma vez só, junto com o progresso e no backup.
- Progresso, compras, medalhas e tenda precisam ir para `S` e o backup (`clCobre`), junto com o resto do Connect Play.
- A tenda dos outros não aparece para ninguém. No ranking, os outros veem @, nível, avatar, faixa, medalhas e pontos.

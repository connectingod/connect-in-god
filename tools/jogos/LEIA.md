# Imagem do Connect Play

`controle.c` desenha o controle (formas matemáticas e caminhos de luz, sem modelo de marca) e `monta.py` tira o grão e acerta os tons.

1. Passar `icon.png` para cinza, 256 x 256, um byte por ponto (letras claras, cruz e círculo em tom médio, fundo quase preto): `icone.gray`.
2. `gcc -O3 -march=native -ffast-math controle.c -o controle -lm -lpthread`
3. `./controle 1040 760 300 icone.gray f.rgba` (cerca de 3 minutos; com 24 amostras, 2 segundos, para prova). Os três números opcionais no fim são os ângulos.
4. `python3 monta.py f.rgba 1040 760 f.png`, recortar pela transparência, reduzir para 680 px de largura e salvar em `jogos/controle.webp` (qualidade 82).

Versão colorida, usada com a área aberta (`jogos/controle-cor.webp`, 27/12/2026): um canal por vez, com o ícone daquele canal em cinza (`i0.gray` vermelho, `i1.gray` verde, `i2.gray` azul): `CANAL=0 ./controle 1040 760 200 i0.gray f0.rgba`, depois 1 e 2; `python3 monta-cor.py f0.rgba f1.rgba f2.rgba 1040 760 f.png`; mesmo recorte e tamanho. As cores ficam em `COR`.

# Jogos do Connect Play

Cada jogo é uma página de `jogos/`, sozinha (HTML, CSS e JS num arquivo), baixada só no toque e aberta em `#jg-sh` por `jgAbre('<nome do arquivo sem .html>')`.

- O app passa `window.CIGJ` à página: `persV` (versão das imagens de `personagens/`), `som()` (interruptor Sons do app), `pronto()` (tira o Abrindo; sem ele, vem o aviso de falha), `fecha()`, `tres(chave)` (personagem em 3D por cima do jogo) `ler(livro 0 a 65, capítulo)`, que fecha o jogo e abre a leitura, `fim(tema, pontos, descobertos)`, chamado uma vez no fim da partida e **antes** de o jogo guardar o recorde (`descobertos`: quantos personagens ou fatos novos a partida trouxe) (devolve o que mudou no nível, no ranking e nos prêmios), `quer` (`'avatar'` quando a Jornada deve abrir só o criador; senão vazio), `aviso(texto)` (aviso do app, para mostrar depois de fechar), `nivel()` (nível, pontos que faltam e total) e `abre('jog'|'pre'|'rk'|'jor')`, que fecha o jogo e mostra os Jogos, os Prêmios, o Ranking ou a Jornada. Fora do app, a página só mostra que o jogo não está aberto. Ela define `fim3d()`, chamada ao fechar, para soltar o som.
- O X é do app (`#jg-x`): deixar livre o canto de cima, à direita, 56 px. Página que tenha janela própria define `volta()`: o X a chama primeiro e só fecha tudo se ela devolver false. As margens do iPhone também são do app: dentro da página, `safe-area` vale zero.
- Progresso em `cig-jogos`, uma chave por jogo (`qse`, Quem sou eu?; `lin`, Linha do tempo) e `cp` para a área, só no aparelho. Quem grava relê antes e muda só a sua chave. Antes de abrir a todos: levar para `S` e o backup (`clCobre`), senão some ao reinstalar no iPhone.
- Jogo novo na área: uma linha em `CP_G` (chave, arquivo e nome), o progresso por tema em `cpQt`, o cartão em `cpJog`, e tirar o jogo de `CP_J`. Guardar sempre `des` (o que já foi feito), `best` e `bd` por tema, `m`, `n` e `r`. As duas páginas repetem o estilo comum e os sons: a partir do terceiro jogo, vale juntar num arquivo só, com `?v=` carimbado por `publicar.sh`.
- Pontos separados do XP. Sem relógio e sem contato entre pessoas.
- Texto da Bíblia: só Bíblia Livre, com trecho exato. A KJA depende de perguntar à Abba Press.

## Nível, prêmios e ranking (27/12/2026, na prévia)

Código no index.html, de `CP_T` até `cpRk`; estilo no último bloco (`cp-`, `ph-md`, `ph-cp`).

- Total: soma do melhor resultado de cada tema em cada jogo, em qualquer modo: até 300 por partida no fácil, 400 no médio e 500 no difícil. Jogo novo deve usar os mesmos tetos. Repetir só soma a diferença, se melhorar. Mais 25 pontos por personagem descoberto no Quem sou eu? e 10 por fato encaixado na Linha do tempo (`CP_DS`), uma vez só (28/12/2026, aprovados pelo Roger): entram na hora (`cpTot`), mesmo com a partida pela metade. O ranking da semana não conta esses pontos. Os números também aparecem escritos nas páginas dos jogos (Como jogar e fim da partida): mudar nos dois lugares. Jogo novo com algo a descobrir entra em `CP_DS`. Fora do XP.
- Nível (`cpNv`): 300 pontos para o 2, e cada um pede 150 a mais que o anterior (750, 1.350, 2.100, 3.000...; o nível n pede 300(n-1) + 75(n-1)(n-2)). Só número, sem nome nem medalha, e sem último nível: quem limita é o total possível. Hoje os dois jogos dão 15.535 pontos, nível 13 (Quem sou eu?: 3.000 e mais 1.025 dos 41 personagens; Linha do tempo: 7.000 e mais 4.510 dos 451 fatos). Com os 201 personagens em 14 temas, 23.535, nível 17; com os oito jogos da abertura, 41.535, nível 23, se os outros seis tiverem seis temas. Era 150 e 50 até 27/12/2026, e o Roger achou fácil demais. Depois da abertura, não subir esses valores: a pessoa cairia de nível.
- Prêmios: tema completo dá o emblema (`cpEmb`, seis lados) e a moldura da foto (`cpMold`), mostrados no perfil por `cpPerfil`. Basta completar o tema em um dos jogos (`cpTem`): todos os personagens no Quem sou eu? ou todos os fatos na Linha do tempo, em qualquer modo. Cada jogo completo acende uma estrela no cartão do tema; `vis` guarda `tema-jogo`, para o aviso sair uma vez. O que já foi ganho fica, mesmo que o tema cresça depois (`cpTem` olha também `vis`): a estrela continua acesa e a barra mostra o que falta. Desenhos em `CP_EM` e `CP_MO`: O começo, árvore; patriarcas, tenda; filhos de Jacó, roupa colorida; Egito a Canaã, mar aberto; juízes, chifre e tocha; reis, coroa; reino dividido, coroa partida; outras terras, pirâmides; profetas, rolo e fogo; Provas de Fé, grande peixe; Perto de Jesus, barco; Os doze, peixes na rede; Igreja Primitiva, fogo; Viagens e cartas, mapa. A moldura não vai para os comentários.
- Ranking: melhor resultado de cada tema na semana, de domingo a sábado (`cpSem`, `cp.sem`). Aparece só quem participa (`cp.rk`), com @, nível e pontos; dez primeiros e a linha da pessoa. `CP_EX` são pessoas inventadas.
- Ver tudo liberado (`cp.ex`): exemplo com todos os temas completos, só na tela; não muda o progresso.
- Os 14 temas (aprovados pelo Roger em 28/12/2026) estão em `CP_T`, na ordem da Bíblia. `L` são os personagens de `T`, do Quem sou eu?; vazio quer dizer que o tema ainda não chegou àquele jogo, e o cartão do prêmio mostra só a Linha do tempo. Tema novo entra em `CP_T`, `CP_L`, `CP_EM` e `CP_MO`.

## Quem sou eu? (`jogos/quem-sou-eu.html`)

- `P`: um personagem por chave de `personagens/` (`n` nome, `s` sexo, `c` cor do fundo, `v` trecho e referência, `p` seis pistas, da mais difícil para a mais fácil, com a referência, e `o`, observação opcional que aparece em Onde a Bíblia conta isso). Desde 27/12/2026 são os 41 personagens em 3D do app, em seis temas. Personagem sem boneco não entra: precisa ser esculpido antes (`tools/personagens`). `T`: temas, com os personagens (`L`) e os outros nomes que aparecem como opção (`m`, `f`).
- Partida de cinco, primeiro quem ainda não foi descoberto. Cada pista a mais e cada erro baixam o valor. A silhueta fica mais nítida a cada pista.
- Modos (`MOD`, 27/12/2026, pedido do Roger): fácil, 3 pistas (da 4ª à 6ª), 4 nomes e 60, 40, 20; médio, 5 pistas (da 2ª à 6ª), 6 nomes e 80, 65, 50, 35, 20; difícil, 5 pistas (da 1ª à 5ª, sem a que entrega), 8 nomes, 100, 80, 60, 40, 20 e silhueta escondida nas duas primeiras. Estrelas com 20%, 50% e 80% do máximo. O modo escolhido fica em `m`, o do recorde em `bd`. Partida parada fica em `R` e volta em Continuar.
- Personagem ou pista nova: rodar `python3 tools/jogos/confere.py -v`, que confere o trecho com `books/` e mostra os versículos de cada pista para ler. Da 4ª à 6ª, a pista só pode servir para aquele personagem, entre todos os nomes do tema (o fácil começa na 4ª). O verificador também confere os temas com `CP_T` e se os nomes das opções existem na Bíblia Livre.
- Teste: `tools/testes/jogos.py`.

## Linha do tempo (`jogos/linha-do-tempo.html`, 27/12/2026)

- A linha começa com um fato no lugar; a pessoa toca no ponto em que o fato de baixo entra. O erro diz se foi antes ou depois e fecha os lugares daquele lado; na última tentativa, o fato vai para o lugar certo sem pontos.
- Desde 28/12/2026 (pedido do Roger, para o jogo não acabar rápido): 451 fatos nos 14 temas, de 27 a 37 em cada um (eram 113 em seis). Encaixar todos leva cerca de 67 partidas no médio (eram 22) e 71 no difícil, sem nenhum erro.
- `T`: temas, com os fatos em ordem (`E`: id, frase de até 55 letras, imagem, referência). A imagem é a chave de um personagem ou `*nome` de uma figura de `SB` (85 desenhos nossos, viewBox 48, com a cor do fundo). Quando um personagem novo ficar pronto, trocar a figura dele pelo boneco e pôr a cor em `COR`. O id fica guardado em quem já acertou (`des`, `tema-id`): não mudar nem reaproveitar. Fato novo entra na posição certa e soma em `CP_L`, no index.html.
- Só entram fatos cuja ordem o texto deixa clara. Jó, Joel, Obadias, Naum, Habacuque e Sofonias ficaram de fora (o texto não diz a época ou a deixa em dúvida), e o jogo avisa. Também ficaram de fora fatos em que os Evangelhos ou os livros não deixam a ordem clara: Simeão no Templo e os magos, a cura de Bartimeu e Zaqueu, a expulsão dos vendedores, a visita de Jetro, Miqueias e Oseias. Febe entra entre Éfeso e Trôade porque Paulo escreve aos romanos a caminho de Jerusalém (Rm 15:25). Jonas vem antes de Daniel por causa de 2 Reis 14:25.
- Modos: fácil, 5 fatos espalhados pela linha, 60 e 30; médio, 8 fatos, 50 e 25; difícil, 10 fatos vizinhos, uma tentativa, 50, sem referências na tela. O sorteio (`sorteia`) prefere os que a pessoa ainda não encaixou.
- Ver a linha (`completa`): a linha inteira do tema, com os que faltam escondidos e o botão para ler o capítulo.
- `confere.py` verifica referências, imagens, figuras, ordem dentro do mesmo livro (menos Jeremias, que não segue a ordem do tempo), `CP_L`, os temas iguais a `CP_T` e classe `cp-`/`ph-` sem estilo no index.html. `publicar.sh` só publica se ele não reclamar. Teste: `tools/testes/linha.py`.

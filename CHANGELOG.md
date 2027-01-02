# Histórico de mudanças – Connect in God 2027

Registro das mudanças já publicadas, por data. O guia de trabalho fica em `CLAUDE.md`; aqui fica o que já foi feito, para consulta. Cada nova publicação com mudança visível acrescenta uma entrada aqui e um item em `NOVIDADES` no index.html.

## Atualização de 2/1/2027 (Versículo embaralhado, terceiro jogo do Connect Play, na prévia), sem mudança no Firestore

- **Pedido do Roger:** deixar mais dois jogos prontos antes dos personagens que faltam, para abrir o Connect Play em fevereiro com quatro. Ele aprovou começar por este. Sem item em `NOVIDADES`: só o administrador vê.
- **O jogo:** o versículo aparece em peças fora da ordem; a pessoa toca nelas na ordem da Bíblia, e o texto se forma no papel. 336 versículos da Bíblia Livre nos 14 temas, cada um com uma frase de quem fala ou quando. Fácil (lê antes, poucas partes), médio (peças menores) e difícil (palavra por palavra, três que não são do versículo, sem a referência). Cada erro tira 10 pontos. Os montados ficam na lista do tema, com o botão para abrir o capítulo.
- **Pontos:** até 300, 400 e 500 por partida, como nos outros, e 10 por versículo montado, uma vez só. Tema completo aqui também dá o emblema e a moldura. Os três jogos chegam a 27.495 pontos, nível 18, na quarta arena.
- **Aba Jogos:** cartão do jogo; Caça-palavras em Chega na abertura; Quiz, Memória, Forca e Mapa em Depois da abertura, um por mês. **Perfil do Connect Play:** quantos versículos a pessoa montou; a arena passou para uma faixa própria.
- **Código:** `jogos/comum.css` e `jogos/comum.js` para os próximos jogos, e `jogos/figuras.js`, com as figuras que estavam na Linha do tempo.
- **Testado:** `versiculo.py` (3.389 conferências: todos os versículos nos três modos, 42 partidas inteiras em 390 e 320 pontos, erros, continuar, lista, prêmios, dado estragado e teclado), `jogos.py` (2.978), `linha.py` (3.063), `play.py` (355) e `jornada.py` (273) sem falhas; `confere.py` (os 336 textos iguais à Bíblia Livre). Falta conferir no iPhone: o motor do Safari não estava disponível aqui.

## Atualização de 2/1/2027 (Quem sou eu?: Adão, Eva, Caim, Abel e Sete em 3D, e o tema O começo, na prévia), sem mudança no Firestore

- **Pedido do Roger:** esculpir o grupo 5 e pôr no jogo sem mostrar antes. O tema O começo precisa de cinco personagens, e o grupo tinha quatro: ele escolheu trazer Sete, do grupo 17. Sem item em `NOVIDADES`: só o administrador vê. Não entraram na galeria de personagens favoritos.
- **Adão** dá nome ao elefante, à arara e à tartaruga. **Eva** ouve a serpente, come o fruto, o jardim escurece, e depois vem a luz com Gênesis 3:20. **Caim** leva a oferta, espera, o semblante dele cai, e vem a pergunta de Gênesis 4:7; a cena para aí. **Abel** solta o cordeiro, que corre até a mãe, levanta as mãos, e vem a luz com Gênesis 4:4. **Sete** planta um broto junto a um tronco cortado, e ele vira árvore (símbolo nosso). Nenhuma violência é mostrada. Cada página traz os versículos e diz o que é imaginação ou símbolo.
- **Jogo:** de 60 para 65 personagens, com seis pistas cada um, e o oitavo tema, O começo, com emblema e moldura. Hebreus entrou nos livros das referências.
- **Linha do tempo:** cinco fatos ganharam o boneco: o fruto (Eva), as túnicas de peles (Adão), as ofertas (Caim), o nascimento de Sete e o começo de invocar o nome do Senhor (Sete). A figura do fruto, sem uso, saiu.
- Os dois jogos chegam agora a 17.135 pontos, ainda no nível 14 (o 15 pede 17.850).
- **Testado:** partida inteira do tema novo, em 390 e 320 pontos, na Bíblia Livre e na KJA, abrindo cada um em 3D pelo jogo; `jogos.py` (2.978 conferências, agora também com O começo e Os filhos de Jacó nos três modos), `linha.py` (3.063), `play.py` (355) e `jornada.py` (273) sem falhas; as cinco ações, duas vezes cada e com Reduzir movimento; os 41 favoritos abertos com o visor novo e as ações dos grupos 1 a 4. `acoes.py` passou a comparar o fim da cena com 150 fotos do descanso, porque a ovelha que pasta passava do limite sem estar fora do lugar. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Bíblia na mão do avatar, instrumentos no quarto e quadrado Notas de louvor, na prévia), sem mudança no Firestore

- **Pedido do Roger, com foto do iPhone dele.** Sem item em `NOVIDADES`: só o administrador vê.
- **Bíblia na mão:** na versão da manhã, a mão só encostava por cima da capa. Agora a palma fica atrás do livro e os dedos fecham por baixo, na borda, com a cruz inteira à vista e a Bíblia ao lado do corpo. Vale para as duas Bíblias e os dois corpos, parado e nas comemorações.
- **Connect Shop, parte nova Instrumentos:** cajón com pandeiro (120 moedas), violão (180), violino com partitura (260), teclado (350), saxofone (400), violoncelo (450), guitarra (500), contrabaixo (550), harpa grande (6 gemas), bateria com a logo no bumbo (8) e piano de cauda (10). Nenhum de graça. Um de cada vez no quarto, à direita; com ele, o bicho passa para a esquerda. Seis das pessoas inventadas do ranking também têm um. A loja vai a 113 itens, 17.280 moedas e 146 gemas.
- **Jogos:** quadrado Notas de louvor. Entrou em Mais para a frente, sem data; no mesmo dia o Roger aprovou o nome, os preços dos instrumentos e a data, e o título passou a Em dezembro. O jogo não foi começado.
- **Testado:** `play.py` (355 conferências, com as novas do instrumento e do bicho), `jornada.py` (273) e `tools/jornada/testa.py`, sem falhas; `confere.py` (os trechos citados iguais à Bíblia Livre); no olho, a Bíblia com 15 roupas, nos dois corpos e em todas as comemorações, e os onze instrumentos com quartos diferentes, em 390 e 320 pontos. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Quem sou eu?: Dã, Naftali, Gade, Aser e Benjamim em 3D, na prévia), sem mudança no Firestore

- **Pedido do Roger:** esculpir o grupo 4, mostrar antes e, com a aprovação dele, pôr no jogo. Sem item em `NOVIDADES`: só o administrador vê. Não entraram na galeria de personagens favoritos.
- **Dã** ergue a balança até ela ficar reta; pegadas de cavalo vêm pela estrada, a serpente se levanta, e elas voltam. **Naftali** solta a cerva, que corre aos saltos em volta dele, e fala belas coisas. **Gade** aguenta as flechas no escudo, avança e ergue a lança. **Aser** derrama azeite no pão, e ele transborda até o pé dele. **Benjamim** acha o copo de prata no saco, se assusta, e chegam as cinco mudas de roupas e a prata. Cada página mostra os versículos e diz o que é imaginação ou símbolo.
- **Jogo:** de 55 para 60 personagens, com seis pistas cada um. O tema Os filhos de Jacó fica completo, com onze. Nos nomes de enfeite dele sobram José, Manassés e Efraim.
- **Pistas trocadas em Rúben e Zebulom:** com os onze no mesmo tema, a 2ª pista de Rúben (a terra de Gileade) servia também para Gade, e a 2ª e a 3ª de Zebulom (Débora e Cafarnaum), também para Naftali. Entraram os currais da canção de Débora (Jz 5:15-16), o juiz Elom (Jz 12:11) e Cafarnaum com o nome de Naftali na pista.
- **Linha do tempo:** o fato do copo de prata ganhou o boneco de Benjamim.
- Os dois jogos chegam agora a 16.510 pontos, ainda no nível 14.
- **Visor dos personagens:** as pernas de quem usa túnica curta são refeitas a cada personagem (sumiam ao trocar de um para outro na mesma página; no app não acontecia, porque cada página tem um só).
- **Testado:** partidas inteiras com os cinco, em 390 e 320 pontos, na Bíblia Livre e na KJA, abrindo cada um em 3D pelo jogo; `jogos.py` (de novo depois da troca das pistas), `linha.py`, `play.py` e `jornada.py` sem falhas; as cinco ações, duas vezes cada e com Reduzir movimento; os 41 favoritos abertos com o visor novo e as ações dos grupos 1 a 3. Judá passou uma vez do limite de `acoes.py` (0,402 para 0,40): é o balanço dele parado, igual no visor antigo. Falta conferir no iPhone.

## Atualização de 2/1/2027 (logo nas costas do Moletom Connect), sem mudança no Firestore

- **Aprovado pelo Roger:** a logo das costas estava pequena, fora do centro e meio escondida pelo capuz. Agora é maior e fica no centro das costas, logo abaixo dele, nos dois corpos. A miniatura mostra a frente e não mudou. Sem item em `NOVIDADES`: só o administrador vê.
- **Testado:** `tools/jornada/testa.py` sem falhas e fotos de costas e de frente. Falta conferir no iPhone.

## Atualização de 2/1/2027 (logo centralizada no Boné Connect), sem mudança no Firestore

- **Aprovado pelo Roger:** a logo do Boné Connect ficava para o lado, porque vinha com o desvio da camisa, onde ela fica sobre o peito. Agora a figura de boné vai sempre no centro (`pede`, em `boneco.js`; `dx` desloca, se um dia precisar). Miniatura refeita. Sem item em `NOVIDADES`: só o administrador vê.
- **Testado:** `tools/jornada/testa.py` sem falhas e o criador do avatar dentro do app. Falta conferir no iPhone.

## Atualização de 2/1/2027 (troféu inteiro na tela Hoje e correções no avatar), sem mudança no Firestore

- **Pedido do Roger, com fotos do iPhone dele:** troféu cortado no Meu 2027, Bíblia na frente do corpo do avatar, bola cortada, braço torto na prancha e brecha entre a copa e a aba dos bonés. Sem item em `NOVIDADES`: o troféu entrou sem aviso, a pedido dele, e o avatar só o administrador vê.
- **Meu 2027:** o troféu aparece inteiro, da taça à base, de 320 pontos até o tablet.
- **Bíblia:** vai na mão, com o braço esticado para baixo e a cruz da capa à vista. Vale para as duas Bíblias.
- **Bola:** fica inteira ao lado do corpo, presa pela mão, também com casaco, saia e manto. As manchas brancas nos gomos pretos saíram.
- **Prancha:** um pouco mais estreita, na frente do braço, que passa por trás e segura a borda de fora com os dedos. A mão não solta nem no pulo nem nas comemorações.
- **Bonés:** a aba agora nasce na borda da copa, nos quatro bonés e nos dois para trás. Saíram também uns furinhos de sombra na copa.
- **Dedos:** o avatar ganhou juntas nos dedos, e a mão fecha em volta do que segura, inclusive do cajado.
- As miniaturas dos bonés e dos objetos e a imagem do prêmio do nível 8 foram refeitas.
- **Testado:** `trofeu.py` (52 conferências, com a nova, do troféu inteiro), `jornada.py` (273), `play.py` (350) e `tools/jornada/testa.py`, sem falhas; no olho, as peças com roupas largas, nos dois corpos, com vários cabelos e nas comemorações, e o criador do avatar dentro do app. Não deu para testar no motor do Safari nesta conversa. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Quem sou eu?: Rúben, Simeão, Levi, Judá, Issacar e Zebulom em 3D, na prévia), sem mudança no Firestore

- **Pedido do Roger:** esculpir o grupo 3 dos personagens novos e pôr no jogo sem mostrar antes. Sem item em `NOVIDADES`: só o administrador vê. Não entraram na galeria de personagens favoritos.
- **Rúben** se ajoelha, tira uma mandrágora da terra e a ergue. **Simeão** espera amarrado na prisão do Egito, os dias passam pela janela, a luz entra e a corda cai. **Levi** deixa a espada, toca na roupa de linho, e sobem os nomes Gérson, Coate e Merari. **Judá** se ajoelha, diz que é fiador do irmão, ergue o cetro, e o filhote de leão ruge. **Issacar** descansa, se espreguiça e baixa o ombro para levar a carga de novo. **Zebulom** puxa o barco até o cais, amarra e acena. Cada página mostra os versículos e diz o que é imaginação ou símbolo. A matança de Siquém só é lembrada pela espada.
- **Jogo:** de 49 para 55 personagens, com seis pistas cada um. Aparece o sétimo tema, Os filhos de Jacó, com emblema e moldura que já existiam. Nesse tema só há nomes de homem nas opções: uma mulher seria descartada na hora.
- **Linha do tempo:** quatro fatos ganharam o boneco: as mandrágoras (Rúben), Simeão preso no Egito, Judá fiador e Judá no lugar de Benjamim. Siquém continua com a figura da espada, e os nascimentos, com Lia.
- Os dois jogos chegam agora a 16.385 pontos, ainda no nível 14.
- **Para os próximos grupos:** `corpo.h` monta o homem inteiro a partir de medidas, `retratos.sh` faz as imagens de uma vez, e a cena de cada um é declarada no JSON (`cena`). Tudo anotado no fim de `tools/personagens/LEIA.md`.
- **Testado:** `acoes.py` com as seis ações do começo ao fim, duas vezes e com Reduzir movimento, `jogos.py`, `linha.py`, `play.py` e `jornada.py` (sem falhas), `p7c.py` (os 41 antigos com o visor novo), partidas inteiras do tema novo nos três modos e a abertura dos seis pelo jogo, em 390 e 320 pontos, na Bíblia Livre e na KJA. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Quem sou eu?: Arão, Saul, Barnabé e Filipe em 3D, na prévia), sem mudança no Firestore

- **Pedido do Roger:** esculpir o grupo 2 dos personagens novos e pôr no jogo sem mostrar antes. Sem item em `NOVIDADES`: só o administrador vê. Não entraram na galeria de personagens favoritos.
- **Arão**, com as vestes de sumo sacerdote, deixa a vara com as outras onze, e de noite só a dele floresce e dá amêndoas. **Saul**, atormentado, melhora quando a harpa toca. **Barnabé** se ajoelha, deixa a bolsa no chão, e as moedas viram pão, mantas e azeite para quem precisava. **Filipe, o evangelista**, corre até a carruagem e pergunta: Tu entendes o que estás lendo? Cada página mostra os versículos e diz o que é imaginação.
- **Jogo:** de 45 para 49 personagens, com seis pistas cada um: Do Egito a Canaã passa a 8, Os Reis de Israel a 8 e A Igreja Primitiva a 9. Os quatro saíram dos nomes de enfeite. Filipe aparece com o complemento, para não ser confundido com o apóstolo.
- **Linha do tempo:** oito fatos ganharam o boneco. A vara que vira cobra continua com a figura, porque Arão ainda não era sacerdote.
- Os dois jogos chegam agora a 15.735 pontos, ainda no nível 14.
- **Para os próximos grupos:** peças e ajudas novas em `homem.h` e no visor, anotadas no fim de `tools/personagens/LEIA.md`.
- **Testado:** `acoes.py` com as quatro ações do começo ao fim, duas vezes e com Reduzir movimento, `jogos.py`, `linha.py`, `play.py` e `jornada.py` (sem falhas), `p7c.py` (os 41 antigos com o visor novo) e a abertura dos quatro pelo jogo, em 390 e 320 pontos, na Bíblia Livre e na KJA. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Quem sou eu?: Isaque, Ismael, Jacó e Esaú em 3D, na prévia), sem mudança no Firestore

- **Pedido do Roger:** esculpir o grupo 1 dos personagens novos e pôr no jogo sem mostrar antes. Sem item em `NOVIDADES`: só o administrador vê. Não entraram na galeria de personagens favoritos.
- **Isaque** sobe o monte com a lenha, pergunta pelo cordeiro, e o carneiro aparece no arbusto. **Ismael** atira duas flechas e acerta o alvo. **Jacó** sonha com a escada, levanta a pedra e derrama o azeite. **Esaú** troca a primogenitura pelo guisado. Cada página mostra os versículos e diz o que é imaginação.
- **Jogo:** Os Patriarcas passa de 7 para 11 personagens, com seis pistas cada um, e o jogo, de 41 para 45. Os quatro saíram dos nomes de enfeite; entrou Matusalém. Quem já tinha completado o tema fica com o emblema.
- **Linha do tempo:** sete fatos ganharam o boneco no lugar da figura. Saiu a figura da panela, que ficou sem uso.
- Os dois jogos chegam agora a 15.635 pontos, nível 14.
- **Para os próximos grupos:** `homem.h`, com cabelo, barba, pernas e chão prontos, e o passo a passo no fim de `tools/personagens/LEIA.md`.
- **Testado:** `jogos.py`, `linha.py`, `play.py`, `jornada.py` (sem falhas), `acoes.py` com as quatro ações do começo ao fim, duas vezes e com Reduzir movimento, `p7c.py` (os 41 antigos com o visor novo) e a abertura dos quatro pelo jogo, na Bíblia Livre e na KJA. Falta conferir no iPhone.

## Atualização de 2/1/2027 (atalhos de Conquistas em cor, troféu no Meu 2027 e cartão do troféu mais baixo), sem mudança no Firestore

- **Pedido do Roger**, com fotos do iPhone: os atalhos do alto de Conquistas (Nível, Troféu, Sequência, Livros e Selos) se confundiam com os cartões ao rolar; ver o troféu também no Meu 2027; e decidir se o cartão do troféu estava grande demais (deixou a escolha com o Claude). Sem item em `NOVIDADES`: o troféu foi publicado sem aviso, a pedido dele, e um item agora o anunciaria.
- **Atalhos:** fundo e contorno no laranja do app. O da parte que está na tela fica cheio e muda sozinho com a rolagem (antes só mudava com o toque). A barra ganhou linha e sombra quando fica presa no alto. O toque em Troféu parava com o alto do cartão escondido atrás da barra: corrigido.
- **Meu 2027:** dois quadros do mesmo tamanho, o anel com os dias e o troféu na estante com os capítulos, enchendo de ouro. O toque abre os 66 livros. Imagens próprias, menores (`trofeu/*-p.webp`, 55 KB as três).
- **Cartão do troféu:** de cerca de 560 para 250 pontos de altura, com o troféu à esquerda e o texto à direita. Só enquanto não é conquistado: quando a pessoa termina a Bíblia, a estante grande aparece como antes.
- **Testado:** em 390, 375 e 320 pontos, claro e escuro: rolagem, toque em cada atalho, teclado, troféu na Hoje, Bíblia concluída, 2ª leitura, exemplo do administrador e plano ajustado. `trofeu.py` e a `regressao.sh` não foram rodados nesta conversa. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Connect Play: Conquistas em três divisões, Loja mais curta e logo na barraca e nas medalhas, na prévia), sem mudança no Firestore

- **Aprovado pelo Roger**, das sugestões que ele pediu. Sem item em `NOVIDADES`: só o administrador vê.
- **Conquistas:** bloco Para receber no alto, com até três itens, um botão em cada e Receber tudo. Abaixo, três divisões: Conquistas, Medalhas (sala de troféus e escudos) e Emblemas (os 14 em grade, no lugar da fileira que rolava para o lado). A página passou de cerca de 2.840 para 1.400 pontos. Emblema novo também aparece no bloco, e o aviso da barra só some depois que a pessoa vê o emblema. No fim da partida, Ver o prêmio abre direto em Emblemas.
- **Ranking:** quem está abaixo do 10º lugar se vê logo depois da lista, com a posição e quantos pontos faltam para entrar entre os dez. Na prévia há só nove pessoas inventadas, então a linha ainda não aparece para o Roger.
- **Loja:** a barraca ficou com pouco mais da metade do tamanho, com a frase ao lado. Novo bloco Dá para comprar agora: o melhor de cada parte que as moedas e as gemas já pagam, até seis; sem nada ao alcance, Falta pouco, com os três mais próximos. As listas repetidas viraram quadradinhos, com quantos a pessoa já tem. A página passou de cerca de 5.400 para 2.100 pontos.
- **Logo:** no selo da barraca, que também cresceu, e no centro da medalha ainda não ganha. Na primeira vitória, a logo dá lugar ao número.
- **Corrigido:** em celular de 320 pontos com 10 mil moedas ou mais, o título Connect Play saía cortado.
- **Testado:** `play.py` (ampliado: as três divisões, receber tudo, 23º lugar, loja com cinco saldos), `centro.py`, `jogos.py`, `linha.py`, `jornada.py` e `voltar_and.py`. Falta conferir no iPhone.

## Atualização de 2/1/2027 (Connect Play: mais quatro jogos em setembro, na prévia), sem mudança no Firestore

- **Pedido do Roger:** pôr em setembro quatro jogos dos PDFs dele, com os quadradinhos iguais aos outros. Entraram Quem falou isso?, Batalha de memorização, Qual livro sou eu? e Decifre o versículo (no PDF, Código Secreto, nome de um jogo de tabuleiro vendido no Brasil). Só os quadradinhos: nenhum jogo foi começado. Sem item em `NOVIDADES`: só o administrador vê.
- **Telas menores:** nos celulares de 360 pontos ou menos, o texto dos quadradinhos de setembro diminui um pouco, e nos de 320 o ícone vai para cima, para nenhum nome partir no meio da palavra.
- **Testado:** `play.py` (confere também os 14 quadradinhos e se algum nome parte) e `centro.py`.

## Atualização de 2/1/2027 (Connect Play: barra embaixo e logo nos escudos, na prévia), sem mudança no Firestore

- **Pedido do Roger**, que deixou a escolha com o Claude. Sem item em `NOVIDADES`: só o administrador vê.
- **Barra das partes:** saiu do meio da página e ficou fixa embaixo, ao alcance do polegar, como a do app. Não sai do lugar ao rolar, e a faixa de baixo do iPhone tem a mesma cor.
- **Prévia e cartão do nível só em Jogos:** Ranking, Conquistas, Loja e Perfil começam no alto, já no conteúdo. Antes, a pessoa tocava na aba e continuava vendo os mesmos dois cartões.
- **Escudos das Conquistas:** os oito com a logo do app em relevo (letras brancas, cruz dourada), em cartões maiores, e os ainda não alcançados mais visíveis. No cartão do nível, no perfil e no ranking continua o escudo com o número ou liso: o número é a informação, e a logo não se lê em tamanho pequeno.
- **Testado:** `play.py` (ampliado: barra parada, fim da página livre do rosto, escudos com a logo), `centro.py`, `jogos.py`, `linha.py`, `jornada.py` e `voltar_and.py`. O teste do painel de outra pessoa falhava também na versão anterior: tocava na linha da própria pessoa quando ela estava em 4º lugar; corrigido. Falta conferir no iPhone.

## Atualização de 2/1/2027 (nomes das visualizações anteriores), sem mudança no Firestore

- **Pedido do Roger:** liberar, em Quem viu os vídeos, os nomes de quem assistiu antes de 2/1/2027, às 0h04. Até ali a privacidade dizia que o app não mostrava quem assistiu. Ele confirmou que avisa o grupo por fora do app e não quis aviso dentro. Sem item em `NOVIDADES`.

## Atualização de 1º/1/2027 (troféu da Bíblia completa, ranking mensal no painel e quem viu os vídeos), sem mudança no Firestore

- **Pedidos do Roger**, sem aviso aos usuários e sem item em `NOVIDADES`, a pedido dele.
- **Troféu da Bíblia completa:** a conquista mais importante do app, em Conquistas, logo abaixo do nível. Taça de ouro em 3D com a logo do app, uma Bíblia ao lado, o número da vez na placa e a data numa etiqueta da estante. Cada leitura completa dá um troféu. Antes disso, ele aparece apagado e se enche de ouro conforme os capítulos lidos. Ao tocar, abre a janela com os 66 livros e o dia em que cada um foi concluído.
- **Ler a Bíblia de novo:** os selos começam apagados na leitura seguinte, e o troféu guarda os 66 da anterior. O registro já está pronto; o recomeço entra com o app de 2028.
- **Ranking mensal no painel:** aba Ranking, por leitura, XP e sequência, mês a mês, com todos os usuários. Cada celular passa a enviar o XP e os capítulos do mês dentro de `members.meses`.
- **Quem viu os vídeos:** botão no Resumo do painel e toque no contador do vídeo (só na conta do administrador). Mostra nome, data e hora. As visualizações feitas até esta publicação ficam só no total: a privacidade dizia que o app não mostrava quem assistiu. O texto foi atualizado.
- **Testado:** `trofeu.py` e `ranking.py` (novos), `regressao.sh`, simuladores de meses de uso, leitor de tela e motor do Safari. As três falhas de `p9.py` já existiam na versão anterior (o teste ainda espera o anúncio de dezembro, que saiu, e não conta com o parabéns de aniversário). Falta conferir no iPhone.

## Atualização de 1º/1/2027 (Connect Play novo: ranking do mês e do ano, conquistas, Connect Shop e quarto do jogador, na prévia), sem mudança no Firestore

- **Pedido do Roger:** levar para a conta dele a página que estava só na prévia, depois de corrigir o que estava torto. Sem item em `NOVIDADES`: só o administrador vê.
- **Área nova:** página própria, `jogos/connect-play.html`, no lugar da janela `#v-play`. Jogos, ranking do mês e do ano, perfil com o quarto, conquistas de bronze a diamante com escudo de nível, e a loja Connect Shop, com 102 itens. Nível, pontos, moedas, gemas, compras e quarto são os de verdade; as outras pessoas do ranking são inventadas. Ver exemplo mostra tudo cheio, à parte.
- **Ranking:** o da semana saiu. O mês tem quatro partes, e o ano é a soma dos meses. A medalha só começa com o ranking de verdade.
- **Saíram do Perfil do app** os emblemas e a moldura dos jogos, que ficam só no perfil do Connect Play (decisão dele).
- **O que se compra funciona fora da loja:** o avatar da pessoa faz a comemoração escolhida no quarto, no pódio e no fim da partida; o som toca quando ela vence; o rastro e o companheiro aparecem na Jornada.
- **Alinhamentos corrigidos:** o número do nível no escudo (a imagem estava 5 px para a direita), o rosto do meio das abas (estava 6 px fora do centro da tela e encostava no nome Perfil), o boneco e o número cortados na trajetória, a emenda visível no mapa, as cabeças cortadas nos rostos do ranking, os números das caixas em alturas diferentes e cinco ícones dos jogos que ainda vêm.
- **Guia técnico dividido** por assunto em `tools/guia/`; o `CLAUDE.md` passou de 153 mil para 11 mil letras. Nada foi apagado.
- Limpeza: saiu o anúncio do período de teste, que já tinha acabado em 30/12/2026, com a imagem dele.
- **Testado:** `play.py` (novo), `jogos.py`, `linha.py`, `jornada.py`, `centro.py` (novo, mede o que está fora do centro), `regressao.sh` e leitor de tela. Falta conferir no iPhone.

## Atualização de 28/12/2026 (10 pontos por fato encaixado na Linha do tempo, na prévia), sem mudança no Firestore

- **Aprovado pelo Roger**, para as pessoas irem mais longe nos níveis: cada fato encaixado vale 10 pontos, uma vez só, também para os já encaixados. Fato fora do lugar e fato repetido não somam. Sem item em `NOVIDADES`: só o administrador vê.
- **Máximo:** com os dois jogos de hoje, do nível 11 para o 13; com os 201 personagens, do 15 para o 17; com os oito jogos da abertura, do 21 para o 23.
- O fim da partida mostra quais fatos são novos e quanto eles somaram. A regra está em Como jogar e na faixa do controle.
- **Testado:** `linha.py`, `jogos.py` e `jornada.py`.

## Atualização de 28/12/2026 (Linha do tempo com 14 temas e pontos por personagem descoberto, na prévia), sem mudança no Firestore

- **Pedido do Roger:** a Linha do tempo também deve crescer, para o jogo não acabar rápido. Ele aprovou no mesmo dia a divisão em 14 temas, os 25 pontos por personagem descoberto e as arenas de cinco em cinco níveis. Sem item em `NOVIDADES`: só o administrador vê.
- **Linha do tempo:** de 113 para 451 fatos e de 6 para 14 temas. Novos: O começo, Os filhos de Jacó, Os juízes, O reino dividido, Reis de outras terras, Os profetas, Os doze e Viagens e cartas; os seis antigos também cresceram. Encaixar tudo no médio passou de 22 para cerca de 67 partidas. Cada fato novo foi conferido com a Bíblia Livre, na referência indicada.
- **Figuras:** 85 desenhos nossos para os fatos em que ainda não há personagem em 3D.
- **Prêmios:** oito emblemas e oito molduras novos. O que já foi ganho fica, mesmo que o tema cresça. Cartão mais baixo para tema ainda não ganho; no perfil, os emblemas ocupam duas fileiras.
- **Pontos:** cada personagem descoberto no Quem sou eu? vale 25, uma vez só, também para os já descobertos. O máximo de hoje passou do nível 8 para o 11.
- **Testado:** `tools/testes/linha.py` (os 14 temas nos três modos e em duas telas), `jogos.py`, `jornada.py` e `tools/jogos/confere.py`.

## Correção de 28/12/2026 (Connect Play: ranking, molduras e emblemas desarrumados, na prévia), sem mudança no Firestore

- **Erro da publicação anterior, do mesmo dia:** ao encurtar o cartão do avatar, a edição apagou sem querer 13 linhas de estilo. Ficaram desarrumados o ranking, as molduras dos prêmios, os emblemas no perfil e o cartão da Linha do tempo. Só na conta do administrador.
- **Consertado** com as linhas da versão `8bee153`, sem outra mudança. Os testes não viam esse tipo de erro: agora `tools/jogos/confere.py` reclama de classe `cp-` ou `ph-` sem estilo, e `tools/publicar.sh` não publica enquanto ele reclamar.
- Sem item em `NOVIDADES`: só o administrador vê.

## Atualização de 28/12/2026 (Connect Play: página mais compacta e mais peças à vista no avatar, na prévia), sem mudança no Firestore

- **Pedido do Roger, depois de perguntar a opinião do Claude.** Sem item em `NOVIDADES`: só o administrador vê.
- **Montar o avatar:** quatro peças por fileira, só com a figura e o preço. O nome aparece embaixo do boneco ao tocar. No iPhone, passou de três para oito peças inteiras à vista, e a lista de camisas ficou quase com a metade do tamanho. O boneco continua do mesmo tamanho.
- **Só as minhas:** virou uma chave na linha da primeira seção, no lugar de dois botões numa linha própria. Seção sem nenhuma peça da pessoa agora tem uma frase explicando.
- **Meu avatar:** faixa de 92 pontos de altura, com o rosto do boneco (era um cartão de 193).
- **Trajetória:** cartão de 348 pontos (era 428). O primeiro jogo subiu 183 pontos na página.
- **Testado:** `tools/testes/jornada.py` (com a lista de peças em três telas), `jogos.py`, `tools/jornada/testa.py` e o motor do Safari em computador.

## Atualização de 28/12/2026 (Connect Play: trajetória em destaque e avatar fora da Jornada, na prévia), sem mudança no Firestore

- **Pedidos do Roger, depois de conferir a prévia no iPhone.** Sem item em `NOVIDADES`: só o administrador vê.
- **Controle compacto:** o cartão grande virou uma faixa baixa, com temporada, nível e pontos, acima dos botões Jogos, Prêmios e Ranking. Aparece nas três partes. Tocar nela explica os pontos.
- **Trajetória em destaque:** no lugar do cartão grande entrou um pedaço do mapa de verdade, com o avatar na pedra em que a pessoa está, a pedra seguinte, as recompensas e o botão Ver a trajetória.
- **Avatar fora da Jornada:** cartão Meu avatar, com moedas e gemas, que abre o criador direto. Salvar volta ao Connect Play com a figura nova. O botão redondo do mapa continua, com um lápis; o balão "Toque aqui para criar o seu avatar", que cobria o mapa, saiu.
- **Defeito corrigido:** o nome da arena 1 ficava atrás do botão Jogar e a tela não rolava mais. Agora há uma sobra embaixo, e o nome aparece inteiro. Escolher uma arena na lista também deixava o nome escondido, nas oito. O alto da tela passou a dizer o número da arena.
- **Testado:** `tools/testes/jornada.py` (ampliado: nome das oito arenas em quatro telas, avatar fora da Jornada, sem internet, sem WebGL, voltar do Android, destaque em oito níveis), `jogos.py`, `linha.py` e o motor do Safari em computador.

## Atualização de 28/12/2026 (dois erros na Bíblia Livre), sem mudança no Firestore

- **Gênesis 49:21:** "Naftali, serva solta" passou a "Naftali, cerva solta".
- **Ester 4:1:** o segundo nome, "Mordecai", passou a "Mardoqueu", como no resto do livro.
- Aprovado pelo Roger, só esses dois. `BOOK_CACHE` subiu para `cig-livros-v12`, para o celular buscar o texto novo. Sem item em `NOVIDADES`, a pedido dele.

## Atualização de 28/12/2026 (avatar em 3D: roupa em movimento, na prévia), sem mudança no Firestore

- **Defeito achado na revisão do avatar:** com os braços erguidos (na comemoração, no pulo e ao segurar a prancha), o lado do casaco, do colete e do manto acompanhava o braço e rasgava. Nas camisas largas, uma ponta do tecido saltava na lateral.
- **Também corrigido:** calça e bermuda com as duas pernas grudadas no meio; calça justa que deixava o calcanhar de fora; túnica e armadura atravessando o manto, que agora abre para baixo; saia do vestido e jardineira aparecendo por cima da jaqueta; coxa furando o casaco comprido e a saia jeans no pulo; luz errada na axila; e a beirada escura do corte degradê na nuca.
- **Braços na comemoração e no pulo:** mais abertos, sem passar por dentro do cabelo.
- **Peças:** 70 arquivos refeitos (roupas e corpo), com mais pontos onde o corpo dobra. A pasta passou de 17,7 para 18,4 MB. Miniaturas refeitas.
- **Teste novo:** `tools/avatar/atravessa.py` veste 924 combinações em quatro poses e mede quanto a peça de baixo aparece por cima da de cima.
- **Testado:** `atravessa.py`, `tools/testes/jornada.py`, `tools/jornada/testa.py`, 60 visuais sorteados, parados e no ar, e o motor do Safari em computador. Sem item em `NOVIDADES`: só o administrador vê.

## Atualização de 28/12/2026 (Connect Play: avatar em 3D e recompensas menores, na prévia), sem mudança no Firestore

- **Pedido do Roger:** avatar em 3D, com mais roupas, acessórios, óculos e cabelos; roupas já com as cores prontas, sem escolher a cor; camisas de botão, polo e roupa de praia com estampa, sem sunga, biquíni nem maiô; bonecos com acabamento muito bom; e as recompensas pequenas no caminho, grandes só na hora de receber. Sem item em `NOVIDADES`: só o administrador vê.
- **Avatar:** corpo e rosto esculpidos de novo, com pálpebras que piscam, mãos com dedos, tecidos com relevo e estampas próprias. Gira com o dedo, chega perto da peça escolhida, acena, comemora e pula de pedra em pedra.
- **Guarda-roupa:** 303 peças, 101 de graça. Camisetas, praia, polo, social, regatas, casacos, jaquetas, moletons, blazers, mantos, jeans, bermudas, shorts, saias, vestidos, jardineiras, túnicas, a armadura de Efésios 6, calçados, chapéus, óculos, colares, relógios, mochilas, violão, Bíblia, bola, prancha e cajado. 25 cortes de cabelo em 14 cores, 5 barbas, 8 tons de pele e 6 cores de olhos, sempre grátis.
- **Recompensas:** no caminho, ocupam cerca de um terço da área de antes e, depois de recebidas, ficam menores, com um visto. Ao tocar, moedas, gemas, peça ou baú aparecem grandes no meio da tela.
- **Quem já tinha avatar:** cada peça antiga vira a mais parecida, e as compradas ou ganhas continuam da pessoa.
- **Biblioteca 3D:** `3d/three-0.188.0.js` ganhou os ossos do avatar. As 36 páginas em 3D foram abertas com ela, sem erro.
- **Saiu do repositório:** folhas do avatar em 2D e as ferramentas dele.
- **Lista de personagens novos do Quem sou eu?:** 160 em 32 grupos, no documento `claude/quem-sou-eu-personagens.md` do projeto. Nada mudou no jogo ainda.
- **Testado:** `tools/testes/jornada.py` (com avatar antigo, sem internet e sem WebGL), `tools/jornada/testa.py` (todas as peças e 700 toques), `jogos.py`, `linha.py`, cerca de 150 visuais sorteados olhados um a um e o motor do Safari em computador. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Connect Play: Jornada, com arenas, avatar, loja e recompensas, na prévia), sem mudança no Firestore

- **Pedido do Roger:** pôr no app, só na conta dele, as arenas, o criador de avatar, a loja e as recompensas que ele viu na prévia. Sem item em `NOVIDADES`: só o administrador vê.
- **Jornada:** cartão novo na aba Jogos, que abre o caminho das arenas com o nível de verdade da pessoa. O avatar pula as pedras quando o nível sobe, e o fim da partida leva até lá.
- **Avatar:** homem ou mulher, tom de pele, cabelo, roupas, calçados e acessórios. Parte é grátis, parte custa moedas ou gemas, e oito peças são prêmio de um nível.
- **Recompensas:** uma ao lado de cada pedra, para tocar e receber: moedas, gemas, uma peça ou um baú de conteúdo fixo, que aparece antes. Nada é vendido por dinheiro.
- **Ver tudo liberado:** abre um exemplo à parte, com os botões de subir e descer de nível e moedas de teste, sem mexer no progresso.
- **Folha do jogo:** o X agora fecha primeiro o que estiver aberto dentro da página (criador, arenas, prêmio) e só depois a página.
- **Não mudou:** os pontos de cada nível. A decisão sobre oito jogos e quatro arenas ficou para depois, a pedido dele.
- **Testado:** `tools/testes/jornada.py` (novo), `jogos.py`, `linha.py`, `tools/jornada/testa.py` e o motor do Safari em computador. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Connect Play: níveis mais difíceis, na prévia), sem mudança no Firestore

- **Pedido do Roger:** passar de nível estava muito fácil. O nível 2 passou de 150 para 300 pontos, e cada nível seguinte pede 150 a mais que o anterior (antes, 50). Com os dois jogos de hoje, o máximo passou do nível 14 para o 8. Sem item em `NOVIDADES`: só o administrador vê.
- **Números:** pontos a partir de mil aparecem com ponto (1.150), no cartão, no ranking e no fim das partidas.
- **Testado:** `jogos.py` e `linha.py`, com os valores novos, sem falhas. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Connect Play: segundo jogo, Linha do tempo, na prévia), sem mudança no Firestore

- **Pedido do Roger:** mais um jogo na conta dele, à escolha do Claude. Sem item em `NOVIDADES`: só o administrador vê.
- **Linha do tempo:** a pessoa encaixa cada acontecimento no lugar certo da história. 113 fatos nos seis temas do Quem sou eu?, com a referência e o boneco de quem participa. Três modos, com os mesmos tetos de 300, 400 e 500 pontos.
- **Ver a linha:** cada tema mostra a própria linha, que se completa conforme a pessoa acerta, com botão para ler o capítulo.
- **Pontos e prêmios:** nível, ranking e emblemas passaram a somar os dois jogos. Completar o tema em um deles dá o emblema e a moldura; cada jogo completo acende uma estrela.
- **Corrigido:** o emblema ganho numa partida só aparecia no perfil depois de reabrir o app.
- **Testado:** `tools/testes/linha.py` (novo, com uma partida inteira em cada modo de cada tema, em dois tamanhos de tela), `jogos.py`, `confere.py` e leitura de tela com axe-core. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Quem sou eu?: três modos, 41 personagens e seis temas, na prévia), sem mudança no Firestore

- **Pedido do Roger:** modos fácil, médio e difícil, mais personagens e o tema A Igreja Primitiva. Sem item em `NOVIDADES`: só o administrador vê.
- **Modos:** fácil, 3 pistas, 4 nomes e até 300 pontos; médio, 5 pistas, 6 nomes e até 400; difícil, 5 pistas mais difíceis, 8 nomes, silhueta escondida no começo e até 500. Quem ganha três estrelas recebe o convite para o modo seguinte.
- **Personagens:** de 14 para 41, todos os que já têm boneco em 3D no app. Cada um com seis pistas (os 14 antigos ganharam uma, para o difícil).
- **Temas:** entraram Do Egito a Canaã, Provas de Fé, Perto de Jesus e A Igreja Primitiva, cada um com emblema e moldura próprios.
- **Início do jogo:** escolha do modo no alto, um cartão por tema e, embaixo, a coleção de quem já foi descoberto.
- **Observações no texto:** a resposta avisa quando a ligação vem de outro livro ou da tradição (Joquebede em Êxodo 2, Levi e Mateus, João em Patmos).
- **Testado:** `tools/testes/jogos.py`, com uma partida inteira em cada modo de cada tema, em dois tamanhos de tela; `tools/jogos/confere.py`, que passou a conferir temas e nomes. Pistas lidas uma a uma com os versículos de `books/`. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Connect Play: nível, prêmios e ranking na prévia), sem mudança no Firestore

- **Pedido do Roger:** ter ranking e pôr já na conta dele o que foi sugerido para a abertura, para ver na prática. Sem item em `NOVIDADES`: só o administrador vê.
- **Nível:** um só para o Connect Play inteiro, em número simples, com barra e quanto falta. Soma o melhor resultado de cada tema; repetir a partida não soma.
- **Prêmios:** tema completo dá um emblema, que aparece no perfil, e uma moldura para a foto. Dois de cada, desenhados por nós: Os Patriarcas (tenda e estrelas) e Os Reis de Israel (coroa).
- **Ranking da semana:** de domingo a sábado, dez primeiros e a linha da pessoa, só com @, nível e pontos. Só aparece quem escolhe participar, e dá para sair. Na prévia, as outras pessoas são inventadas, a tela avisa, e nada sai do celular.
- **Fim da partida:** mostra o que mudou no nível e no ranking e o prêmio ganho.
- **Ver tudo liberado:** chave no alto da janela, com um exemplo de tudo ganho, sem mexer no progresso.
- **Corrigido:** a janela do Connect Play podia ficar vazia na tela se fosse chamada fora da conta do administrador (nenhum botão levava a isso).
- **Limites:** o progresso continua só no aparelho. O ranking de verdade pede regras novas no Firestore, e pontos calculados no celular podem ser burlados.
- **Testado:** `tools/testes/jogos.py`, ampliado (contas do nível, semana, prêmios, ranking, exemplo, perfil, dado estragado, quem não é administrador), em cinco tamanhos de tela, claro e escuro; leitura de tela com axe-core; `video_previa.py`. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (Connect Play: prévia e primeiro jogo), sem mudança no Firestore

- **Pedido do Roger:** ver um jogo pronto e a janela do Connect Play, só na conta dele. Sem item em `NOVIDADES`: os outros usuários continuam com o cartão em preto e branco e o cadeado.
- **Janela:** cartão do menu em cores, tela Connect Play com a temporada, o jogo para jogar agora, os sete da abertura e os quatro de setembro, cada um com desenho próprio. Controle colorido refeito a partir do mesmo modelo.
- **Quem sou eu?:** a silhueta de um personagem em 3D fica mais nítida a cada pista. Cinco por partida, seis nomes, de 100 a 20 pontos. Temas Os Patriarcas (Gênesis) e Os Reis de Israel (1 Samuel a 2 Reis), sete personagens em cada um. Na resposta, um trecho da Bíblia Livre e a referência das cinco pistas; no fim, estrelas e o botão para ler o capítulo. Partida interrompida continua de onde parou.
- **Regras seguidas:** pontos fora do XP, sem relógio, sem contato entre usuários, só Bíblia Livre.
- **Limites:** o progresso fica só no aparelho, e a página do jogo está no repositório, que é público: a trava esconde na tela.
- **Testado:** `tools/testes/jogos.py` (partidas inteiras em cinco tamanhos de tela, claro e escuro, voltar do Android, sem rede, dado estragado, quem não é administrador) e `video_previa.py`. Pistas conferidas com `books/` por `tools/jogos/confere.py`. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (foto nova na capa da Palavra), sem mudança no Firestore

- **Pedido do Roger:** melhorar a foto dele na capa da Palavra da semana de 1º de janeiro. Viu duas prévias e escolheu a segunda. Sem item em `NOVIDADES`: até 1º/1/2027 só o administrador vê o vídeo.
- **Foto:** outro momento do mesmo vídeo, com a cabeça reta e os olhos na câmera; luz e cor corrigidas (`tools/capas/luz.py`), sem retoque no rosto. O rosto ficou um pouco à esquerda, para o botão de assistir não cobrir a boca em tela pequena.
- **Arquivos:** nomes novos (`pal-2027-01-01-v2`), para o celular não mostrar a antiga; as anteriores saíram do repositório. O vídeo e o que já foi curtido ou comentado não mudam.
- **Testado:** `video_previa.py`.

## Atualização de 27/12/2026 (último ensaio da virada), sem mudança no Firestore

- **Pedido do Roger:** ensaiar mais uma vez a noite de 31/12 e a primeira semana de janeiro, corrigindo o que aparecesse, sem avisar os usuários. Sem item em `NOVIDADES`.
- **Corrigido, primeira abertura de 2027:** depois do aviso da virada e do passo a passo, a abertura parava. Quem abrisse no dia 2 ou depois só via "Seu plano foi ajustado" na abertura seguinte, e os parabéns de aniversário e de batismo ficavam para mais tarde ou se perdiam. Agora vem tudo em seguida.
- **Corrigido, aniversário atrasado:** quem fez aniversário nos últimos dias de dezembro perdia a mensagem, porque a virada zera os dias de leitura. Aniversário e batismo pendentes na mesma abertura agora aparecem um depois do outro.
- **Corrigido, imagem de aviso:** no cadastro novo, ela podia abrir enquanto o cadastro era salvo, junto com o passo a passo. Agora espera o fim dele.
- **Corrigido, painel do líder:** quem ainda não abriu o app em 2027 continuava com leituras, XP, nível e sequência do período de teste, na frente de quem já começou. Agora aparece zerado. Só na tela: o registro no servidor não muda.
- **Testado:** 390 e 320 px, com e sem internet; app aberto na meia-noite, inclusive com carta sendo escrita; jejum em andamento; cadastro novo nos dias 1 e 3; todas as telas nos dias 1 e 8; vídeos verdadeiros de janeiro entrando e saindo na data. Teste novo: `tools/testes/virada_casos.py`. Repetidos `virada`, `avisos_ab`, `restjan`, `niver`, `niver_painel`, `cadastro`, `dono`, `semdados`, `p4`, `offline/off` e `offline/virada_off`, sem falha. Em `p9.py`, duas conferências antigas acusam o esperado (imagem de janeiro no ar e aniversário antes do batismo).

## Atualização de 27/12/2026 (aviso de imagem da primeira semana de janeiro), sem mudança no Firestore

- **Pedido do Roger:** uma imagem nova no lugar da do período de teste, na primeira semana de janeiro. Ele escolheu a terceira de três propostas, começando no dia 1º. Sem item em `NOVIDADES`: só aparece em janeiro.
- **Imagem:** "Janeiro já está no app", com leitura do dia (Gênesis 1 a 22), Palavra da semana, livros do mês e backup.
- **Datas:** de 1º a 7/1/2027, uma vez por dia em cada celular. A do período de teste continua até 30/12, às 10h.
- **Junto:** cada anúncio pode ter `alt`, o texto lido pelo leitor de tela.
- **Testado:** 50 conferências num teste avulso, em 390 e 320 px: entrada e saída dos dois anúncios, ordem no dia 1º (virada, passo a passo e, por último, a imagem), uma vez por dia e botão de fechar. Os testes gerais não foram repetidos.

## Atualização de 27/12/2026 (vídeo dos livros sem espelhamento e capa nova), sem mudança no Firestore

- **Pedido do Roger:** corrigir os nomes dos livros, que apareciam espelhados no vídeo de Indicações de janeiro, e deixar os livros da capa mais parecidos com os do vídeo. Aprovado por ele antes de publicar. Sem item em `NOVIDADES`: até 1º/1/2027 só o administrador vê o vídeo.
- **Vídeo:** só a filmagem foi invertida. A abertura, a logo (alto, à esquerda) e o nome (embaixo, à esquerda) continuam no lugar; o fundo que ficava atrás deles, do outro lado, foi refeito. Som e duração iguais.
- **Como veio na gravação:** o segundo livro aparece de cabeça para baixo de 36 a 38 s e do lado certo por volta de 40 s.
- **Capa e miniatura:** livro creme com gota, chama e uvas, e livro azul-marinho com a porta laranja aberta. Desenhos próprios (`oleoclaro` e `portaazul` em `tools/capas`), sem copiar as capas.
- **Arquivos:** nomes novos (`rec-2027-01-v2`), para o celular não mostrar o antigo; os anteriores saíram do repositório.
- **Testado:** `video_previa.py`.

## Atualização de 27/12/2026 (aviso do backup), sem mudança no Firestore

- **Pedido do Roger:** corrigir o "Backup pendente" que podia continuar amarelo com tudo salvo. Sem aviso nem item em `NOVIDADES`, a pedido dele.
- **Defeitos:** uma conferência que falhava deixava o aviso amarelo mesmo depois de dar certo; o envio que falhava não marcava nova tentativa; o texto pedia internet com o celular conectado; um dia sem mudanças já virava pendência; e um envio parado, sem dar erro, aparecia como salvo.
- **Agora:** o aviso volta ao verde sozinho, o envio é repetido sozinho e o texto só pede internet quando o celular está sem conexão. Nos outros casos diz "tentando de novo".
- O conteúdo do backup e as regras contra perda de dados não mudaram.
- **Testado:** `aviso_backup.py` (19 conferências), `sim4.js` com um e dois aparelhos e com celular cheio (perda 0), `p2b.py`, `p2c.py`, `fraca.py`, `cheio.py`, `virada.py`, `restjan.py`, `offline/off.py`, `foto_perdida.py` e `fotos.py`. Leituras por abertura iguais (12, em `cota.py`).

## Atualização de 27/12/2026 (cartão das fotos mais compacto), sem mudança no Firestore

- **Pedido do Roger:** o cartão Fotos do Púlpito no backup, em Configurações, tinha texto demais. Ajuste pequeno, sem item em `NOVIDADES`.
- Todas as situações passaram a uma frase curta, por exemplo "Foto perdida em “Amor de Deus”". A explicação inteira continua no sermão.
- **Testado:** `foto_perdida.py` e `fotos.py`, em 390 e 320 px, claro e escuro.

## Atualização de 27/12/2026 (aniversários no painel), com regras novas no Firestore

- **Pedido do Roger:** ver no painel quem faz aniversário, com a data de nascimento completa. Sem pergunta, aviso nem item em `NOVIDADES`, a pedido dele; muda a página de privacidade.
- **Painel › Resumo:** quadro Aniversários, com os de hoje, os próximos 7 dias e o mês (botão). A ficha da pessoa mostra a data e a idade.
- **Quem entra:** todos, cada um quando abrir o app atualizado. O app tinha dito aos cadastros anteriores que a data "não aparece para ninguém"; a deles só entrou depois que o Roger confirmou que avisou os usuários, por fora do app (`NASC_ANT`).
- **Textos:** cadastro, perfil e privacidade dizem que o líder vê a data.
- **Testado:** `niver_painel.py` (51 conferências), `niver.py` (105) e as regras no simulador do Google (lista fixa com 100, 0 falhas, e pedidos sorteados).

## Atualização de 27/12/2026 (parabéns de aniversário), sem mudança no Firestore

- **Pedido do Roger:** todos recebem os parabéns no dia do aniversário. Sem item em `NOVIDADES`, a pedido dele.
- Ao abrir o app no dia: janela com o nome, bolo e papel picado, uma vez por ano. Na Hoje, um cartão com Números 6:24-26 (na tradução da pessoa) fica o dia inteiro.
- Quem não abriu no dia recebe a mensagem até 7 dias depois. Quem nasceu em 29/2 recebe em 28/2 nos anos comuns.
- Tudo no celular, pela data do perfil. Não diz a idade, não avisa o líder nem o grupo, e não chega com o app fechado.
- **Testado:** `niver.py` (105 conferências: datas, virada do ano, ano bissexto, recarga, KJA, 390 e 320 px, claro e escuro). Os testes gerais não foram repetidos.

## Atualização de 26/12/2026 (foto perdida do Púlpito), sem mudança no Firestore

- **Pedido do Roger:** corrigir a foto que não está nem no celular nem na conta. Sem item em `NOVIDADES`, a pedido dele. A chave Fotos do Púlpito no backup continua em Configurações (decisão dele).
- **Defeito:** a foto sumia da tela, continuava ocupando uma das vagas do sermão, não havia como tirá-la, e o aviso "1 foto não está neste celular nem no backup" nunca saía.
- **Agora:** no sermão e na lista de pregações aparece o quadro Foto perdida, com Tirar (pergunta antes e lembra de abrir o app em outro aparelho, onde a foto pode estar). Só a foto sai: o sermão e a pregação ficam. O aviso em Configurações diz de qual sermão ou pregação ela é.
- Só conta como perdida depois que a conta responde que não a tem: sem internet ou sem resposta, nada muda na tela.
- **Corrigido junto:** o aviso do cartão Fotos do sermão ficava atrasado quando a foto chegava da conta com a tela aberta.
- **Testado:** `foto_perdida.py` (40 conferências, 390 e 320 px, claro e escuro, conta sem resposta, sem backup, modo pregação). O `fotos.py` e os testes gerais não foram repetidos.

## Atualização de 26/12/2026 (vídeos de janeiro, com capas e prévia), sem mudança no Firestore

- **Pedido do Roger:** pôr o primeiro vídeo oficial da Palavra da semana ("Deus nos fez para dominar, e não para sermos dominados") e o de Indicações de livros (Óleo Fresco, Fogo Santo, Vinho Novo; O Líder Acolhedor) para 1º/1/2027, com capa própria, e deixar os dois visíveis já hoje só na conta dele. Sem item em `NOVIDADES`, para não antecipar os vídeos a quem usa o app.
- **Datas:** a Palavra fica na Hoje de 1º a 7/1 e depois só na lista; as Indicações, o mês de janeiro inteiro.
- **Capas:** Palavra com o tema, a pessoa e o nome no canto; livros com o título e os nomes. Modelo em `tools/capas`, para os próximos. Miniatura própria nas listas.
- **Prévia:** vídeo que ainda não entrou aparece só para o administrador, com "Prévia · entra em 1º de janeiro". Ali não conta visualização, XP nem assistido. Vale para todos os próximos.
- **Junto:** o botão de assistir passou para o canto de baixo, à direita, e a duração para o alto, para não cobrir a capa; nas telas de lista a capa aparece inteira (16:9); "1 de janeiro" virou "1º de janeiro".
- Os vídeos vieram em HEVC, que muitos Androids não abrem no navegador, e foram convertidos para H.264 em 720p: 161 MB viraram 12, e 82 viraram 10.
- **Visto e avisado ao Roger:** no vídeo dos livros, o nome dos livros aparece espelhado (câmera da frente). O vídeo foi publicado como veio.
- **Testado:** `video_previa.py` (47 conferências: conta comum, prévia, saída da conta, virada, fim da semana e do mês, 320 px, tema escuro). Os testes gerais (`regressao.sh`) não foram repetidos nesta mudança.

## Atualização de 26/12/2026 (fotos do Púlpito no backup), com regras novas no Firestore

- **Pedido do Roger:** guardar as fotos do Púlpito (sermões e pregações) no backup da conta. Sem item em `NOVIDADES` nem janela no app, a pedido dele.
- Cada foto vai em um documento próprio, em `backups/{uid}/fotos`, numa cópia de até 300 KB, porque o backup inteiro não pode passar de 1 MB. Ao entrar na conta em outro celular, elas chegam sozinhas. Apagar a foto, o sermão ou a pregação apaga também a da conta, e Desativar o backup apaga todas.
- O cartão Fotos do sermão e o de foto do culto dizem se a foto vai para o backup ou fica só no celular. Configurações ganhou a chave Fotos do Púlpito no backup.
- Quem já tinha fotos escolhe: o app dizia que elas ficavam só no celular, então nenhuma vai sem a pessoa tocar em Incluir no backup da conta. Política de Privacidade atualizada.
- Até 150 fotos por conta, para uma pessoa só não ocupar o espaço gratuito do app inteiro.
- Regras coladas pelo Roger em 26/12/2026, 22h08. Sem elas, as fotos continuariam só no celular.
- **Corrigido no caminho:** Desativar o backup agora traz primeiro as fotos que só estavam na conta.
- **Testado:** `fotos.py` (64 conferências: outro celular, internet que cai, exclusão, tirar e pôr de novo, regras não coladas, fotos antigas, duas pessoas no mesmo celular, 320 px e tema escuro), regras no simulador oficial do Google (100 fixas e 2.500 sorteadas), app com a biblioteca oficial (62) e os testes gerais. Gasto por abertura igual: 12 leituras (uma a mais por dia para quem tem fotos).

## Atualização de 26/12/2026 (conferência do que entrou depois dos testes extras), sem mudança no Firestore

- **Pedido do Roger:** testar o que foi publicado depois da última bateria (abrir sem internet, avisos pelo painel e conta com e-mail), corrigir o que aparecesse e não avisar os usuários. Sem item em `NOVIDADES`.
- **Corrigido, conexão que não voltava:** quando a biblioteca do Firebase não carregava na abertura (internet fraca), o app abria, mas a entrada na conta e o backup só voltavam ao fechar e abrir de novo, mesmo com a internet de volta. Quem estava criando a conta ficava lendo "Sem conexão com o servidor". Agora `fbVolta` religa sozinho. O motor do Safari guarda a falha e recusa a segunda tentativa na mesma página: ali o app recarrega, só na Hoje ou na entrada, com a pessoa parada e nada aberto, no máximo duas vezes por abertura.
- **Corrigido, Configurações:** nesse mesmo caso, quem já tinha backup via "Ativar backup automático" e o aviso de que os dados estavam só no celular. Agora aparece "Backup ligado · esperando a internet".
- **Corrigido, meia-noite sem internet:** `viraDia` não recarrega o app sem internet se o celular ainda não tem a cópia do `sw.js` (daria a página de erro do navegador).
- **Texto:** em Pedido de oração, "backup Google" virou "backup da sua conta".
- **Testado:** os 30 testes gerais que não tinham sido repetidos nas três mudanças, antes e depois da correção; conta com e-mail (136 conferências no Chrome e 8 no motor do Safari); sem internet (19 e 8); avisos (29); regras no simulador oficial (114, mais 3.000 pedidos sorteados e 72 fixos); app com a biblioteca oficial (58); cruzamentos entre as três funções (19); virada do ano sem internet (7); teclado nas telas novas (32); acessibilidade; todos os botões das telas novas; 900 toques seguidos; gasto do banco (12 leituras por abertura, uma a mais, dos avisos; no dia 1º, com 200 pessoas muito ativas, 43,4 mil das 50 mil).
- Falta o que só dá para ver em celular de verdade: a chegada do e-mail de confirmação e o modo avião no iPhone.
- Testes novos: `semfb.py`, `offline/volta_wk.py`, `offline/virada_off.py`, `email/cruza.py` e `email/teclado.py`.

## Atualização de 26/12/2026 (entrada com e-mail ligada), sem mudança no Firestore

- O Roger colou as regras (18h51), ligou E-mail/senha no console e mandou publicar. O botão Continuar com e-mail passa a ser fixo (`EM_FIXO=true`) e o "Não tem Gmail?" saiu. Novidade `n20261226t`.
- PDF da tela inicial e guia das funções corrigidos, com os passos conferidos pelo Roger: no iPhone, Compartilhar › Ver Mais › Adicionar à Tela de Início; no Android, três pontinhos › Instalar e criar atalho › Instalar (se não funcionar, Criar atalho; ordem pedida por ele em 26/12/2026). Os dois citam a conta com e-mail.

## Atualização de 26/12/2026 (conta com e-mail e senha), com regras novas no Firestore

- **Pedido do Roger:** deixar pronta a entrada com e-mail, além do Google.
- Entrada: Continuar com e-mail, com criar conta (senha de 8 letras ou mais), confirmar o e-mail por link, entrar e Esqueci a senha. Enquanto o e-mail não é confirmado, nada é gravado no banco. Em Configurações, quem usa senha tem Trocar a senha.
- O botão só aparece depois que E-mail/senha é ligado no console do Firebase; até lá a tela de entrada fica como era.
- Regras: `isGoogle` virou `temConta`, que também aceita e-mail confirmado; `members.conta` aceita `email`; o painel não abre por senha, só pela conta Google. O texto inclui `mural/avisos`.
- Quem sai e entra na mesma conta, no mesmo celular, não vê mais a pergunta do backup quando não há nada a decidir.
- Política de Privacidade e painel atualizados: conta Google ou e-mail e senha.
- Testado com a biblioteca oficial e os simuladores do Google: 140 conferências do app no Chrome e 8 no motor do Safari (pessoa nova, outro celular, senha errada, e-mail errado, confirmação com o app fechado, mesmo e-mail no Google e na senha, duas pessoas no mesmo celular, e-mail do líder com senha) e 114 das regras. Falta o teste com e-mail de verdade, depois de ligado no console. Os testes de `base.py` não foram repetidos. Sem item em `NOVIDADES` até a entrada estar ligada.

## Atualização de 26/12/2026 (avisos pelo painel), com regras novas no Firestore

- **Pedido do Roger:** escrever e enviar avisos do grupo pelo próprio painel, sem depender de uma versão nova do app.
- Painel › Avisos para o grupo: título, mensagem (até 1.000 letras, com link), prévia, confirmação, corrigir e excluir. O aviso vai para a aba Avisos do sininho, com contador, e sai depois de 10 dias.
- Regras: entrou `mural/avisos` (lê quem entrou com o Google, só o líder escreve). O resto das regras é igual. Sem elas, o app segue normal e o painel avisa que faltam.
- Gasto: uma leitura por abertura e no máximo uma a cada 9 minutos com o app em uso.
- Testado: 32 conferências das regras no simulador oficial do Google e 29 do app (envio com rede lenta sem duplicar, dois aparelhos, correção, exclusão, prazo, 320 px, tema escuro). Novidade `n20261226s`.

## Atualização de 26/12/2026 (abrir sem internet), sem mudança no Firestore

- **Pedido do Roger:** o app abrir sem internet pelo ícone.
- `sw.js` guarda no celular a última versão do app, as letras, a biblioteca do Firebase e as imagens dos personagens já vistas. Com internet, a rede continua vindo primeiro; a cópia entra sem internet, com o servidor fora do ar ou quando a rede passa de 4 s sem responder. Uma versão mais antiga nunca troca a mais nova.
- A tradução em uso é baixada aos poucos (`bibBaixa`), a partir do livro da leitura do dia, e as Configurações mostram quantos livros já estão guardados.
- Sem internet, quem já tem conta entra direto, sem esperar 9 s, e recebe um aviso. O que fizer fica no celular e segue para o backup quando a conexão volta com o app aberto.
- Testado: 19 conferências no Chrome e 8 no motor do Safari (WebKitGTK), mais o desligamento por `SW_ON=false` e a entrada de pessoa nova. Falta conferir no iPhone, em modo avião. Os testes de `base.py` não foram repetidos nesta mudança.
- Testes novos em `tools/testes/offline/`. Novidade `n20261226r`.

## Atualização de 26/12/2026 (sete testes extras), sem mudança no Firestore

- **Pedido do Roger:** movimento do dia 1º, backup de um ano, celular lento e internet fraca, painel cheio, português, acessibilidade e regras no simulador oficial, corrigindo o que aparecesse.
- **Corrigido, limite do Firestore no dia 1º:** abrir os comentários baixava todos os comentários, todas as curtidas e todas as fotos, a cada vez. Com 50 pessoas muito ativas, o dia gastaria 44 mil das 50 mil leituras gratuitas; com 200, 653 mil. Agora vêm os 25 mais recentes, com o botão Ver comentários anteriores, a curtida vem só como número e o que já foi buscado fica no aparelho. A mesma pessoa passou de 3.268 para 214 leituras no dia, e 200 pessoas gastam cerca de 43 mil. O registro do painel, gravado três vezes a cada abertura, agora vai uma vez.
- **Corrigido, tela em branco com internet fraca:** o app esperava as letras do Google antes de mostrar qualquer coisa. Se elas demoravam 8 s, a tela ficava 9 s em branco; se não respondiam, ficava em branco sem prazo. Agora a primeira imagem aparece em 0,3 s. O mesmo nas 35 páginas em 3D e na dos personagens.
- **Corrigido, backup em celular antigo:** iPhone antes do iOS 16.4 não abria um backup feito num celular novo e oferecia substituí-lo, e gravava sem compactar, o que podia passar do limite. O app ganhou a compactação própria. Backup recusado por tamanho agora diz o motivo, em vez de pedir internet.
- **Corrigido, painel:** tocar duas vezes em Mostrar mais pedia as mesmas fotos de novo. Nome comprido sem espaço saía da ficha. Conferido com 300 e 1.000 pessoas: números, busca, filtros, ordens e fichas.
- **Corrigido, textos compridos sem espaço** (nome, motivo do jejum, apelido nos comentários): quebram a linha em vez de sair da tela.
- **Acessibilidade:** ao abrir uma janela, o foco do leitor de tela ficava na tela de trás. Agora entra na janela, não sai dela e volta ao botão ao fechar. O cartão da sequência, na Hoje, dizia só "Ver conquistas": agora diz a sequência, as vidas e o nível. Curtir e Comentários dizem a quantidade. Etiquetas da Bíblia ilustrada e botão Pregar com tons mais escuros, para ler melhor. Com a letra do sistema 1,3 vez maior, nada é cortado.
- **Português:** todas as palavras do app e das páginas em 3D passaram por dicionário e por regras de crase, concordância, repetição e pontuação; os textos das telas foram lidos por inteiro, e as páginas em 3D, por amostra. Corrigidos: "respondeu ao seu comentário", "Assistir às recomendações", "se lembram desta promessa" (três páginas em 3D), a frase repetida do plano ajustado e o aviso do Perfil sobre o que o líder vê, que estava incompleto.
- **Regras do banco no simulador oficial do Google** (feito depois que o Roger liberou o endereço, no mesmo dia; sem nova versão do app): 10 mil pedidos sorteados, com a mesma resposta do nosso avaliador em todos, todas as partes das regras avaliadas e 72 situações fixas certas, entre elas limite de leituras pela data, silenciamento que vence sozinho, bloqueio, privacidade do backup e dos pedidos de oração. As regras publicadas não precisam mudar. O app também passou com a biblioteca oficial do Firebase ligada aos simuladores (58 conferências, três pessoas e um celular novo). Nosso avaliador contava emoji como um caractere; o Google conta dois, como o app: acertado em `regras.py`.
- Testes novos: `dia1.py`, `coment.py`, `cheio_ano.py`, `lenta.py`, `painel_mil.py`, `leitor.py`, `letra_sis.py`, `compridos.py`, `emul.py`, `regras_emul.py` e `real_fb.py`. Novidade `n20261226q`.

## Atualização de 26/12/2026 (teste geral e ensaio da virada), sem mudança no Firestore

- **Pedido do Roger:** ensaiar a virada e testar o app inteiro, botão por botão, corrigindo o que aparecesse.
- **Corrigido, cadastro pedido de novo:** no celular sem espaço, que guarda as marcas pequenas e não os dados (`cig-v1`), `gateNext` pedia o cadastro a cada abertura, porque só buscava o backup se ele ainda não estivesse ligado. Agora busca sempre que não há dados e a conta está conectada. O backup nunca foi apagado nem sobrescrito nesse caso.
- **Corrigido, Salmo 119 e Cantares:** `clean` tirava só os colchetes, e o nome da letra ("Nun: Tua palavra é lâmpada...") ou de quem fala ("Ela: Beije-me...") aparecia colado ao versículo citado sozinho (versículo de vida, cards, pesquisa, temas, versículo de apoio). Agora sai na citação (`semLetra`) e continua na leitura do capítulo. Palavra suprida, como "Dizendo:", fica. Quem já tinha salvado um versículo de vida do Salmo 119 é acertado em `lifeTr`. Nenhum arquivo das Bíblias mudou.
- **Corrigido, aviso vencido:** sem vídeo publicado, as telas Palavra da semana e Recomendações continuariam dizendo "chega em 1º de janeiro" depois da data. A partir de 1º/1/2027 dizem "em breve".
- **Corrigido, privacidade:** Carta para mim e data de nascimento diziam "só você vê", o que não é exato, porque o backup não é criptografado. Agora dizem quem não vê: o painel do líder e as outras pessoas.
- **Corrigido, visual:** o nome Automático, em Configurações › Aparência, encostava na borda em celular de 320 px.
- **Testado:** virada (18 conferências) e volta de quem só abre depois (2, 5 e 20/1, 15/3, 20/12 e 2028); 38 anos de uso simulados (sequência, vidas e XP contra um modelo independente, sem diferença); robô com 816 toques, um em cada botão, recarregando o app a cada um: em julho, no painel do Roger, em 1º/1 e na KJA; uso contínuo com 7.700 toques seguidos em doze situações; as 365 leituras nas duas traduções, versículo por versículo; 29 telas em quatro datas, dois tamanhos e dois temas; motor do Safari (41 telas); navegadores de 2023; deitado, tablet, computador e 280 px; as páginas em 3D e os 41 personagens.
- **Testes novos:** `passeio.py`, `ano.py`, `secreto.py`, `volta.py`, `letra119.py`, `temas.js` e `videos_teste.py` (vídeos de mentira, que voltam a dar serviço a `p6.py`, `p8.py`, `cont.py`, `cota.py` e `letra.py`). Novidade `n20261226p`.

## Atualização de 26/12/2026 (rolagem do primeiro acesso e aspas dos versículos), sem mudança no Firestore

- **Primeiro acesso travado** (dois usuários avisaram o Roger): a janela de cadastro ficou mais alta que a tela com os campos novos (gênero em 20/12, data de nascimento em 25/12) e só rolava com o teclado aberto. Medido: o botão Começar ficava fora da tela em todos os tamanhos testados, de 320 x 568 a 430 x 932.
- **Correção:** a janela rola sempre, com o dedo, com ou sem teclado. O botão fica fixo embaixo, à vista. Fechar o teclado não joga a tela de volta para o alto. Quando falta um campo, a janela vai até ele e o destaca em vermelho até ser preenchido (antes voltava ao começo). No primeiro acesso, o cursor não vai mais sozinho para um campo fora da tela.
- As outras janelas do mesmo tipo (`.modal`) também passaram a rolar quando não cabem.
- **Aspas** (pedido do Roger): `clean` tirava toda aspa do fim do versículo, mesmo a que fechava uma fala começada no meio dele. Afetava 2.223 versículos na KJA e 120 na Bíblia Livre, na Pesquisa, nos cards, no versículo de vida, no versículo do dia e nas páginas em 3D; a leitura do capítulo não era afetada. Agora só sai a aspa que ficou sem par, porque a fala vem do versículo anterior ou segue no próximo, e o par que abraça o versículo inteiro (`aspas`). Nenhum arquivo das Bíblias mudou.
- Testado: `cadastro.py` (novo, com toque de verdade e teclado simulado, em oito tamanhos; na versão anterior ele falha), motor do Safari, as 62 mil comparações de versículos, e os testes de conta, leitura, perfil e janelas. `p3a.py` e `dono.py` ganharam a data de nascimento, obrigatória desde 25/12. Novidade `n20261226o`.

## Atualização de 26/12/2026 (Raquel e Lia nos personagens, passo a passo revisado), sem mudança no Firestore

- **Raquel e Lia** (pedido do Roger): duas personagens novas na galeria do perfil, que passa a ter 41. Cada uma com rosto, roupa, cenário, versículos e ação próprios, no padrão das outras.
- **Raquel, "Chamar o rebanho":** pastora de cajado, lenço lilás e vestido verde-claro, ao lado do poço de pedras (Gn 29:2-10). Ela chama, as ovelhas vêm beber e ela se ajoelha para acariciar a menor. No texto foi Jacó quem tirou a pedra do poço: ele não aparece, e a página diz isso.
- **Lia, "Louvar ao Senhor":** véu cor de mostarda e vestido azul, com trigo e mandrágoras (Gn 30:14). Anoitece, e uma lâmpada se acende para cada filho: Rúben, Simeão, Levi e Judá. Em Judá ela ergue a sua, louva, e amanhece (Gn 29:32-35). As lâmpadas são símbolo nosso, e a página diz isso.
- Citações conferidas por programa com `books/`; quem lê na KJA vê os mesmos versículos na KJA.
- **Passo a passo revisado** (pedido do Roger): os oito passos foram conferidos com o app atual. Faltava o Meu secreto, que entrou no passo 7, junto do Perfil. No passo 4, a frase do plano ajustado ficou mais curta, porque o texto passava 2 pontos da tela no celular menor.
- Galeria: "Escolha entre N personagens em 3D" agora conta a lista sozinho.
- Regras do Firestore iguais: `members.personagem` já aceitava qualquer nome de até 30 letras.
- Testado: `acoes.py` (novo), `p7c.py` com as 41, `perfil.py`, `letra.py`, `nav.py` e `p5b.py`; galeria, capa do perfil e passo a passo em 390 e 320 px, claro e escuro. Os dados de teste ganharam a data de nascimento, porque a janela Complete seu perfil fazia `p5b.py` falhar; `letra.py` continua parado no vídeo de teste, retirado em 26/12 (ver pendências do CLAUDE.md). Novidade `n20261226n`.

## Atualização de 26/12/2026 (segunda revisão das duas Bíblias), sem mudança no Firestore

- **Pedido do Roger:** ler as duas traduções atrás de erros de digitação e ortografia e corrigir. Bíblia Livre: 341 versículos. KJA: 233 versículos e 24 títulos de seção (os títulos não tinham entrado na revisão de 23/12).
- **Como foi feito:** todas as palavras (cerca de 1,47 milhão) passaram por dicionário, frequência, concordância, porquês, crase, hífen, pontuação e nomes próprios, e cada versículo foi comparado por programa com outras três traduções. Os trechos suspeitos, uns 12 mil, foram lidos um a um. Os 3.039 títulos da KJA foram lidos por inteiro. Não foi uma leitura corrida de cada versículo: ainda pode haver erro que forma palavra existente e frase possível.
- **Bíblia Livre, os mais sérios:** "água" no lugar de "águia" (Dt 28:49; 32:11; Ap 12:14), "mão por meio" (agora "mão por mão", Êx 21:24; Dt 19:21), "saltam de alegram" (Jó 3:22), "outiva" (agora "oitava", 1Cr 24:15), "minhão mão" (At 7:50), "eles de desfarão" (Sl 37:20), "outro reino inferior ao;" (agora "ao teu;", Dn 2:39). Também "meio dia" (agora "meio-dia"), "Contudo isso" (agora "Com tudo isso"), ponto que faltava no fim do versículo e o mesmo nome escrito de dois jeitos.
- **KJA, só defeito evidente:** acentos da ortografia antiga (veem, creem, leem, deem, voo, pelos, heroicos), hífen (Todo-Poderoso, bem-sucedido, recém-nascido, não judeus), aspas sem o ponto, travessão, porquês, crase e nomes trocados na digitação (Zelade por Zedade, Acrabrim por Acrabim). Vocabulário e estilo não foram mexidos.
- As dúvidas da KJA que ficaram sem mexer e a lista completa das correções estão no documento `claude/kja-correcoes.md` do projeto.
- Citações iguais ao livro corrigidas em Juízes 3:9 e Daniel 2:39 (Bíblia ilustrada) e nas páginas 3D da arca de Noé, da cama de Ogue e de Jerusalém. `BOOK_CACHE` subiu para `cig-livros-v11`.
- Testado: os 132 arquivos abrem com o mesmo número de capítulos e versículos; `biblia.js` com as mesmas duas falhas de antes (não são do texto dos livros); leitura nas duas traduções. Novidade `n20261226m`.

## Atualização de 26/12/2026 (painel de usuários em três partes), sem mudança no Firestore

- **Resumo, Pessoas e Números** (pedido do Roger, aprovado por prévia), porque a página ficaria longa com a entrada dos usuários: com 120 pessoas, cerca de 16 telas de celular; agora, a parte mais longa abre com pouco mais de duas. O título, as três partes e o botão Atualizar ficam fixos no alto.
- **Pessoas:** por último acesso, em grupos que abrem e fecham (Hoje, Nos últimos 7 dias, De 7 a 30 dias, Mais de 30 dias), de 20 em 20. Na busca, nos filtros e nas outras ordens, uma lista só, também de 20 em 20. O último acesso aparece curto (hoje, 09:12; ontem; há 5 dias), e a data completa fica nos detalhes.
- **Filtros:** Precisam de atenção (3 dias ou mais, igual ao Resumo) no lugar de Afastados (7 dias); Ativos hoje saiu, porque virou grupo; filtro sem ninguém não aparece. A marca App desatualizado saiu da lista e continua no filtro e nos detalhes.
- **Menos leituras no Firebase:** a lista só é baixada de novo depois de 5 minutos ou em Atualizar (antes, a cada abertura e a cada troca de mês), e só são buscadas as fotos de quem está na tela.
- Conexão, login e erro aparecem acima das três partes (`#ad-msg`).
- Só o administrador vê; sem novidade no sininho.

## Atualização de 26/12/2026 (sem o vídeo de teste na Hoje), sem mudança no Firestore

- **Tela Hoje sem vídeo** (pedido do Roger): saiu o vídeo de teste de dezembro, e a tela fica sem vídeo até ele mandar o de 1º de janeiro. `PALAVRAS` ficou vazia; o vídeo e o pôster foram apagados do repositório.
- A tela Palavra da semana, no menu, continua dizendo que o primeiro vídeo chega em 1º de janeiro. Os 5 XP de quem assistiu ficam até a virada.
- Novidade `n20261226l`.

## Atualização de 26/12/2026 (o menino na manjedoura, na ação de Maria), sem mudança no Firestore

- **Noite em Belém** (sugestão do Claude, aprovada pelo Roger): cai a noite, a cena escurece um instante e Maria está com o menino no colo, enrolado em panos com a mesma listra azul; ela o nina, deita-o na manjedoura (Lc 2:7) e leva as mãos ao coração (2:19). Antes, só os panos dobrados iam para a manjedoura.
- O nascimento não é mostrado. Sem auréola e sem Maria ajoelhada. A miniatura parada e a imagem da galeria não mudaram.
- O texto de O resto é imaginação foi refeito: o rosto de Jesus e o lugar não são descritos, e José e os pastores (Lc 2:16) não aparecem.
- Testado: `jesus_pers.py`, `p7c.py`, dentro do perfil em 390 e 320 px, claro e escuro. Falta conferir em celular de verdade. Novidade `n20261226k`.

## Atualização de 26/12/2026 (Jesus nas ações dos personagens), sem mudança no Firestore

- **Cinco personagens do perfil** (pedido do Roger): onde antes havia só uma luz, agora aparece Jesus. Pedro (Mt 14:29-31): ele chama, segura a mão e levanta Pedro da água. Mateus (Mt 9:9): chama ao lado da mesa e põe a mão no ombro dele. Maria Madalena (Jo 20:14-16): fica atrás dela, chama pelo nome, e ela não o toca (20:17). Marta (Lc 10:41-42): fala com ela, que para e ouve. Lázaro (Jo 11:43-44): chama com o braço erguido antes de ele sair.
- Boneco novo no mesmo estilo dos 39 (`tools/personagens/jesus.cpp`, `personagens/jesus.bin`, 0,68 MB), fora da galeria e baixado só quando uma dessas ações começa. Sem internet, a cena segue só com a luz, como antes.
- O chão da miniatura cresce para o lado, a câmera abre um pouco e depois volta. A ação de Lázaro passou de 11 para 12,6 segundos.
- Os textos de O resto é imaginação dos cinco foram refeitos: a Bíblia não descreve o rosto nem a roupa dele, a mão no ombro de Mateus é imaginação, Jesus entrou no barco com Pedro, e a irmã de Marta não aparece.
- Estêvão continua só com a luz do alto: ali é a visão da glória de Deus.
- Testado: `jesus_pers.py` (novo), `p7c.py`, dentro do perfil em 390 e 320 px, claro e escuro. Falta conferir em celular de verdade. Novidade `n20261226j`.

## Atualização de 26/12/2026 (Jesus nas cenas de Jerusalém e crucificação), sem mudança no Firestore

- **Jesus em `jerusalem.html`, vista No chão** (pedido do Roger): no monte das Oliveiras, montado no jumentinho, com ramos e roupas no caminho (Lc 19:35-37); no pátio do Templo, com a mesa do cambista virada (Jo 2:14-16); no Getsêmani, de joelhos, com os três dormindo mais perto (Lc 22:41).
- **Crucificação** (pedido do Roger, depois de o Claude apontar a ressalva dos menores): lugar novo, o Gólgota, visto de longe, do lado das mulheres de Mc 15:40, durante as trevas. Sem feridas, sem sangue e sem cravos, com pano na cintura; perto da cruz, a mãe dele e o discípulo (Jo 19:25-26). Figura nova `jesuscruz.bin`.
- A barra Você está aqui ficou na ordem dos acontecimentos, com oito lugares. O Ver em 3D de O letreiro e as horas da cruz e de A porta Formosa abre direto na cena.
- Testado: os oito lugares dentro do app, nas duas traduções, claro e escuro, 390 e 320 px. Falta conferir em celular de verdade. Novidade `n20261226i`.

## Atualização de 26/12/2026 (revisão das 90 ilustrações 2D), sem mudança no Firestore

- Revisão pedida pelo Roger: textos, contas, distâncias, 231 referências abertas uma a uma, frases entre aspas (existem na Bíblia Livre ou na KJA), ajustes da KJA e os 90 desenhos, claro e escuro.
- **Armadura de Deus:** o soldado segurava o escudo com a mão direita e a espada com a esquerda. Trocado, porque os romanos usavam o contrário.
- **Vinho novo e odres velhos:** a roupa velha parecia uma camiseta de hoje; virou uma túnica daquele tempo.
- **Textos:** a última semana ocupa cerca de um terço de Mateus (antes, "quase um terço"); em Jerusalém, "Largura da cidade murada" (antes, "Área"); no mar de fundição, a conta diz que desconta a espessura; nas horas da cruz e no vale dos ossos secos, três referências ganharam o nome do livro, para não parecerem de outro.
- **Bíblia Livre, Êxodo 14:16:** "os filhos de Israel entre" virou "entrem" (concordância). `BOOK_CACHE` subiu para `cig-livros-v10`.
- Novidade `n20261226h`.

## Atualização de 26/12/2026 (ilustrações novas, grupo 5 de 5), sem mudança no Firestore

- Túmulo vazio (Jo 20) e porta Formosa (At 3): desenho comum, versículos nas duas traduções e 3D. Naufrágio de Paulo (At 27): o desenho já existia e ganhou o 3D. São 90 ilustrações, 38 delas com o botão 3D.
- **Túmulo:** história em sete momentos (Maria Madalena no escuro, a corrida, Pedro entra, o outro discípulo crê, os dois anjos, "Maria!" e o recado aos discípulos), a sala por dentro (banco e nichos) e as duas pedras, fechadas e abertas. Os anjos são só luz. Figuras novas: Pedro, João e Maria Madalena.
- **Naufrágio:** oito momentos, do vento brando até a praia de Malta, o navio cortado ao meio, o tamanho dele, as 276 pessoas e o prumo medindo o fundo (na KJA, em metros).
- **Porta Formosa:** sétimo lugar da vista No chão de `jerusalem.html`, às três da tarde, com o botão Ver a cena (Pedro estende a mão, o homem se levanta, anda e salta). A porta leste do pátio das mulheres passou a ficar aberta, com degraus na frente. O texto diz que o lugar é discutido e aponta as outras duas portas.
- **Pedra do túmulo em Jerusalém:** agora aparece a pedra em forma de tampão, a mais comum daquele tempo, e o botão Pedra redonda troca pela outra.
- Testado: 90 desenhos em 390 e 320 px, claro e escuro, nas duas traduções; as três páginas dentro do app; as 38 páginas em 3D abertas em seguida. Falta conferir em celular de verdade. Testes: `hist3d.py` e `jer_porta.py` (novo). Novidade `n20261226g`.

## Atualização de 26/12/2026 (Jesus nas ilustrações, Moisés e Davi), sem mudança no Firestore

- **Jesus nas ilustrações em 3D** (pedido do Roger; antes a regra era não desenhar): ele aparece no poço de Jacó, no tanque de Betesda, na multiplicação dos pães e no cenáculo. Figura nova `3d/jesus.bin`, sem auréola, com a mesma roupa da figura do barco e da casa do século I. Cada página diz que a Bíblia não descreve o rosto nem a roupa dele.
- **Cenáculo:** ponto novo no fim da história, com Jesus e os doze à mesa (Lc 22:14, 19).
- **Betesda:** Jesus chega, fala com o homem e vai embora depois da cura (Jo 5:13).
- **Personagens favoritos:** a ação de Moisés passou a ser Abrir o mar (Êx 14:16, 21-22) e a de Davi, Derrubar Golias (1Sm 17:48-50, sem a espada e sem ferimento). O braço direito dos dois foi refeito com juntas.
- Correção: nas cenas em que a câmera dá a volta, o boneco saía do quadro no primeiro segundo.
- Testado: as quatro páginas dentro do app, nas duas traduções, claro e escuro, 390 e 320 px; as duas ações no perfil. Falta conferir em celular de verdade. Novidade `n20261226f`.

## Atualização de 26/12/2026 (estante e som da porta), sem mudança no Firestore

- **Arrumar objetos não abria em Personalizar** (achado por um usuário e pelo Roger): a janela abria atrás de Meu escritório, porque vinha antes dela no HTML e as duas têm a mesma altura. O mesmo valia para tocar num objeto da lista. A ordem foi trocada.
- O aviso curto (`.toast`) não bloqueia mais o toque no que está embaixo dele; na tela pequena ele cobria os objetos por 3 segundos.
- **Som da porta no iPad:** não apareceu defeito no código (o som sai nos dois sentidos em iPad e iPhone simulados), mas ele ficou 1,7 vez mais forte e espera até 3 segundos o aparelho acordar o áudio (antes, 1,5). Testar os sons agora diz se o app tocou e, no iPad, onde fica o Modo Silencioso.
- Testes novos: `estante_mv.py` (toque de verdade na posição da tela), `porta_som.py` e `janelas_cima.py`; o robô `crawl.py` acusa janela que abre escondida. Novidade `n20261226e`.

## Atualização de 26/12/2026 (ilustrações novas, grupo 4 de 5), sem mudança no Firestore

- Cenáculo preparado (Lc 22), poço de Jacó (Jo 4) e tanque de Betesda (Jo 5): desenho comum, versículos nas duas traduções e 3D. Letreiro e horas da cruz (Jo 19): desenho comum, e o botão Ver em 3D abre direto o Gólgota de `jerusalem.html`. São 88 ilustrações, 35 delas com o botão 3D.
- **Cenáculo:** ninguém aparece. A sala é arrumada da limpeza do fermento até acenderem as lâmpadas. Modo Os lugares compara esteiras no chão, mesa em U e a mesa comprida dos quadros; modo A casa mostra o prédio por fora, com a escada, e sem o teto.
- **Poço de Jacó:** a conversa do meio-dia até "vinde ver" (Jesus não é desenhado), a descida de 41 metros com um prédio de 13 andares ao lado e o mapa do caminho por Samaria e pelo Jordão.
- **Betesda:** a cura vista do lado em que Jesus estava, do homem deitado até o encontro com os líderes no sábado. Modo Como era: os dois tanques, as cinco entradas contadas, os degraus e o chão cortado (13 metros). A nota explica por que João 5:4 falta nas cópias mais antigas.
- **Letreiro e horas da cruz:** as três línguas (reconstruídas de João 19:19), a linha das horas de Marcos 15 e as diferenças entre os Evangelhos. Sem a cena, como combinado.
- Testado: 88 desenhos em 390 e 320 px, claro e escuro, nas duas traduções; as páginas dentro do app, com barra, peças e história até o fim; todas as páginas em 3D abertas em seguida. Falta conferir em celular de verdade. Novidade `n20261226d`.

## Atualização de 26/12/2026 (ilustrações novas, grupo 3 de 5), sem mudança no Firestore

- Casa na rocha e casa na areia (Mt 7:24-27): desenho comum, versículos nas duas traduções e 3D. Multiplicação dos pães (Mc 6): 3D para o desenho que já existia. Vinho novo e odres velhos (Lc 5:36-39): desenho comum, e o botão Ver em 3D abre direto a peça dos odres de `objetos-jesus.html`. São 84 ilustrações, 31 delas com o botão 3D.
- **As duas casas:** da obra ao fim da tempestade, com chuva, enchente e vento nas duas. No modo Por baixo, o chão aparece cortado: o homem cava até a rocha, as pedras sobem e, do outro lado, a água leva a areia. Ninguém se machuca: o dono sai antes da queda, e o texto diz que isso é do desenho.
- **Os pães:** cinco mil homens de verdade na cena (30 grupos de cem e 40 de cinquenta), mais as famílias. Jesus não é desenhado: a cena é vista do lado em que ele estava. Modos Quantos eram? e A conta (200 denários dariam 2.400 pães, pela Mishná, Peá 8:7).
- `il3dAbre` passa `peca` (campo novo e opcional em `IL_3D`), para uma ilustração abrir o 3D de outra já numa peça.
- Nota do oleiro: ficou escrito que o barro, no texto, é o povo de Israel, e que a aplicação à vida de cada um é aplicação.
- Testado: 84 desenhos em 390 e 320 px, claro e escuro, nas duas traduções; as páginas dentro do app, com barra, peças e história até o fim; todas as páginas em 3D abertas em seguida. Falta conferir em celular de verdade. Novidade `n20261226c`.

## Atualização de 26/12/2026 (ilustrações novas, grupo 2 de 5), sem mudança no Firestore

- Oleiro (Jr 18) e vale dos ossos secos (Ez 37): desenho comum, versículos nas duas traduções e 3D. Rio de Ezequiel (Ez 47): 3D para o desenho que já existia. São 82 ilustrações, 28 delas em 3D.
- **Oleiro:** o vaso é uma forma só, que muda na mão do oleiro (sobe, estraga, volta a ser bola e vira outro vaso). Passo a passo do barro ao forno, e a roda aberta para ver o par de pedras.
- **Vale dos ossos secos:** dos ossos juntos direto para o povo de pé, sem mostrar corpos, como combinado. Mapa do exílio e da volta.
- **Rio de Ezequiel:** Ezequiel e o homem do cordel atravessam a água nas quatro medições; o mar Morto antes e depois; mapa em relevo de Jerusalém ao mar Morto.
- **Correção no desenho do rio de Ezequiel:** as distâncias usavam o côvado comum. A visão usa o longo (Ez 40:5), então passaram a 520 m, 1 km, 1,6 km e 2,1 km. A tabela continua com os dois.
- Correção nas multidões das páginas do grupo 1: com Reduzir movimento, o detalhe das pessoas agora acompanha a câmera; o cinto não atravessa mais o manto.
- Testado: 82 desenhos em 390 e 320 px, claro e escuro, nas duas traduções; as páginas dentro do app, com barra, peças e história até o fim. Falta conferir em celular de verdade. Novidade `n20261226b`.

## Atualização de 26/12/2026 (ilustrações novas, grupo 1 de 5), sem mudança no Firestore

- Pedido do Roger: fazer em grupos as ilustrações do parecer de 23/12/2026. Grupo 1: sonhos de Faraó (Gn 41), travessia do mar (Êx 14) e muralhas de Jericó (Js 6), cada uma com desenho comum, versículos nas duas traduções e página em 3D. São 80 ilustrações, 25 delas em 3D.
- **Sonhos de Faraó:** o primeiro sonho, o segundo sonho e os catorze anos, com os celeiros enchendo e esvaziando. As vacas gordas viram luz, em vez de serem comidas.
- **Travessia do mar:** a história da noite inteira, a caminhada pelo fundo e o mapa com os três lugares mais citados.
- **Jericó:** as treze voltas, a ordem da fila e um pedaço do muro cortado, com o que as escavações acharam e a discussão da data. Sem cena de luta; a casa de Raabe fica em pé.
- **Ver a história:** botão que faz a cena andar sozinha, com a câmera junto. Ao tocar na cena, a câmera fica livre e a história continua.
- Bases novas para os próximos grupos: `3d/historia.js`, `3d/cenario.js`, povo em quatro níveis de detalhe e versículos copiados direto de `books/` por `tools/3d/versos.py`.
- Testado: 80 desenhos em 390 e 320 px, claro e escuro, nas duas traduções; as três páginas dentro do app, com barra, peças e história até o fim; deitado, computador e Reduzir movimento. Falta conferir em celular de verdade. Novidade `n20261226a`.

## Atualização de 25/12/2026 (sons da porta no Meu secreto), sem mudança no Firestore

- Pedido do Roger: som de porta fechando e de porta abrindo nos botões Fechar a porta e Abrir a porta.
- A porta agora gira pela dobradiça: fecha em 0,45 s, junto com a batida e o trinco, e se abre de novo em 1 s, com o trinco e o rangido. Antes ela deslizava para fechar, e a tela só sumia ao abrir.
- Sons feitos em código (`portaSom`), sem gravação de terceiros. Seguem Sons do app e entram no teste das Configurações. Escrever no caderno, de dentro do quarto, sai sem som.
- Com Reduzir movimento, a porta não gira, mas o som toca.
- Testado: um som por toque (mesmo com dois toques seguidos), Sons do app desligado, abrir no meio da animação, claro e escuro. Volume e duração medidos; falta ouvir num celular de verdade. Novidade `n20261225i`.

## Atualização de 25/12/2026 (Meu secreto: canto de oração e caderno), sem mudança no Firestore

- Pedido do Roger: começar o Meu secreto já com o canto de oração e um caderno em que a pessoa escreve a oração e deixa a data. O escritório completo continua para o meio de 2027.
- **Entrada:** cartão Meu secreto no Meu perfil. O canto de oração usa a cor de parede de Minha estante, a janela segue a hora e, na parede, um relógio digital com o horário (pedido do Roger, no lugar da cruz da prévia).
- **Caderno de oração:** data de hoje ou anterior, frases para começar, rascunho guardado, editar, excluir, lista por mês e filtro Todas, Orando e Respondidas. A resposta de Deus tem data e texto opcional, e cada uma vira uma pedra ao lado da mesa, até 12 (Josué 4).
- **Fechar a porta:** tela escura, Mateus 6:6 na tradução da pessoa e música opcional. Sem relógio, meta, XP ou registro de tempo, de propósito.
- As orações ficam no celular e no backup da conta (decisão do Roger, sabendo que o backup não é criptografado). Não vão ao painel nem somem na virada para 2027. Privacidade e dados cita o caderno.
- Testado em 6 tamanhos de tela (320 a 700 px), temas claro e escuro, com teclado simulado, comparação e ida e volta do backup, virada para 2027, botão voltar do Android e Reduzir movimento. Novidade `n20261225h`.

## Atualização de 25/12/2026 (abertura com os círculos e a sigla; Connect Play depois da Bíblia), sem mudança no Firestore

- **Abertura** (pedido do Roger): só na parte do versículo, parte de um círculo no canto superior direito e parte de outro no inferior esquerdo, em grafite, como no ícone, e a sigla CG com a cruz embaixo. Entram com o versículo e somem junto com ele. A parte da logo não mudou. Com o celular deitado, a sigla não aparece, por falta de altura.
- **Menu:** o cartão do Connect Play saiu de "Minha vida com Deus" e foi para depois da Bíblia, com o título Jogos (sugestão do Claude, aprovada pelo Roger). Ler a Bíblia e Bíblia ilustrada voltam para a primeira tela.
- Defeito antigo achado no teste: com Reduzir movimento ligado no celular, a abertura ficava preta, sem versículo. Agora o versículo, os círculos e a sigla aparecem parados.
- Testado com os 32 versículos da abertura em 8 tamanhos de tela (nada se encosta), com toque para pular e reabertura depois de atualização. Novidade `n20261225g`.

## Atualização de 25/12/2026 (Connect Play no menu, fechado), sem mudança no Firestore

- Pedido do Roger: cartão largo no menu, do tamanho de duas vagas, depois de Meus livros e Púlpito, para a futura área de jogos. Em preto e branco enquanto estiver inativo, com Em breve, Projeto em desenvolvimento e o cadeado fechado no canto direito superior.
- O toque não abre nada: o cadeado balança e aparece a mensagem de que o projeto está em desenvolvimento.
- Imagem do controle original, feita em código (`tools/jogos`), sem modelo de marca: a cruz do ícone no lugar do direcional e o CG no centro. O círculo claro do cadeado é o círculo do canto do ícone.
- Testado em 5 telas (320 a 700 px), temas claro e escuro. Novidade `n20261225f`.

## Atualização de 25/12/2026 (botão do personagem no perfil), sem mudança no Firestore

- Defeito visto pelo Roger no iPhone: o botão da capa do Meu perfil (Fazer o rosto brilhar, Soltar a pomba...) não respondia; só tocando no boneco ele abria. A faixa da foto (`.ph-r`) sobe 62 px por cima da capa e tampava o botão. O de repetir a ação, com a capa aberta, e o Escolher personagem tinham o mesmo problema.
- Agora só os botões da faixa recebem o toque. Um toque no botão abre o personagem de corpo inteiro, e a ação começa 0,6 s depois de ele aparecer (antes, 1,5 s).
- O teste anterior tocava no meio do boneco, por isso não pegou. Testado com toque no próprio botão: 39 personagens, 4 larguras, e procura de botões tampados em 25 telas (nenhum outro). Novidade `n20261225e`.

## Atualização de 25/12/2026 (comentar assistindo, personagem no perfil, data de nascimento), com regras novas no Firestore

- Cinco pedidos do Roger. Regras novas (`tools/firestore.rules`): `members.faixa` e `feedback.resp` sem limite, publicadas pelo Roger em 25/12/2026, às 22h07.
- **Personagem no Meu perfil:** o botão da capa agora traz a ação (Soltar a pomba, Girar a funda...). A capa cresce, o boneco aparece de corpo inteiro com o fundo escolhido pela pessoa e faz a ação sozinho; dá para repetir, girar e aproximar. Os versículos ficam no botão do livro.
- **Resposta do suporte** sem limite de caracteres. O texto em andamento não se perde mais quando a lista se atualiza sozinha.
- **Data de nascimento** obrigatória no cadastro e no perfil; quem já usa o app é perguntado ao abrir. A janela de pendências mostra só os campos que faltam. A data fica no aparelho e no backup da pessoa; ao painel vai só a faixa (até 11, 12 a 15, 16 e 17, 18 a 24, 25 a 34, 35 a 49, 50 ou mais), com gráfico, total de menores de 18 e a linha em cada pessoa. Privacidade e dados atualizada.
- **Comentários com o vídeo na tela**, na Hoje, na tela de vídeos e nas recomendações de livros: o vídeo sobe para o alto sem parar e o campo de comentar fica fixo embaixo. Com o teclado aberto, o vídeo diminui.
- Defeito achado no teste: na tela de vídeos, os comentários abriam atrás do player (ainda não havia vídeo oficial, então ninguém tinha visto). Corrigido.
- **Logo antiga** trocada pela atual no lacre das cartas (Hoje, Minhas cartas, escrita, abertura e passo a passo) e na imagem do anúncio do período de teste.
- Testado em telas de 390 e 320 px, nos temas claro e escuro, com teclado simulado, regras antigas e novas. Falta conferir em iPhone e Android de verdade. Novidade `n20261225d`.

## Atualização de 25/12/2026 (Ouvir e relógio do jejum), sem mudança no Firestore

- **Ouvir** (sugestão recebida pelo suporte, aprovada pelo Roger): mudar a velocidade continua da palavra em que a voz está; antes, o versículo recomeçava. O mesmo vale para pausar e tocar. Vários toques seguidos no botão fazem uma troca só.
- Velocidade nova: 1,1x (agora são 0,8, 1, 1,1, 1,2 e 1,5).
- A tela fica livre quando a pessoa rola o texto: não volta mais sozinha para o versículo ouvido. O botão Voltar ao versículo aparece quando ele está fora da tela, e trazer o texto de volta com a mão também retoma o acompanhamento. No fim do áudio, com a tela livre, o app não rola até o botão de concluir.
- **Jejum** (pedido do Roger): passou de 24 horas, o círculo completo fica e outro menor começa por dentro; de novo em 48, 72 e assim por diante, na aba Jejum e no cartão da Hoje. Até sete círculos. Depois de 24 horas, saem os tracinhos das horas e o sol e a lua vão mais para dentro.
- Testado com voz simulada, com e sem o aviso de cada palavra, e o relógio de 0 a 250 horas em telas de 390 e 320 px. Falta conferir a voz num iPhone e num Android de verdade. Novidade `n20261225c`.

## Regras do Firestore de 25/12/2026 (publicadas pelo Roger às 21h32)

- Curtidas, visualizações, comentários e fotos de perfil só podem ser lidos por quem entrou com a conta Google.
- Fotos e nomes de usuário (@) só podem ser consultados um por vez; não dá mais para listar todos.
- O app não mudou. Comentários de antes de 20/12 podem aparecer sem o @.

## Atualização de 25/12/2026 (duas pessoas no mesmo celular), sem mudança no Firestore

- Pedido do Roger: quando outra conta Google entra num celular que já tem dados, a tela "Estes dados são seus?" (`#dn`) oferece Começar do zero, Trazer para a minha conta ou Entrar com outra conta. Antes, os dados da primeira pessoa iam direto para a conta da segunda.
- Até a resposta, nada vai para a conta nova: nem backup, nem registro no painel, nem foto. Se o app for fechado no meio, a pergunta volta ao abrir.
- Começar do zero tira do celular os dados da outra pessoa. O que ainda não estava no backup dela fica guardado só neste celular e volta quando ela entrar de novo, assim como o rascunho da carta. Sem espaço para guardar, avisa e não apaga nada.
- Sair da conta envia antes para o backup o que faltava (até 6 segundos).
- Defeito achado no teste: ao sair da conta, a pessoa era gravada uma segunda vez no painel, pela sessão sem conta da tela de entrada. Corrigido.
- Privacidade e dados, em Sua conta, explica a pergunta. Teste novo: `tools/testes/dono.py`. Falta conferir em celular de verdade. Novidade `n20261225b`.

## Atualização de 25/12/2026 (botão voltar do Android), sem mudança no Firestore

- No Android, o botão voltar do celular fechava o app inteiro, mesmo com uma leitura aberta. Agora fecha a janela de cima, depois a tela do menu, depois leva para a Hoje. Na Hoje, sem nada aberto, avisa "Toque em voltar de novo para sair", e o toque seguinte sai.
- Numa confirmação, voltar vale como Cancelar. O cadastro obrigatório continua aberto, e o passo a passo volta um passo.
- No iPhone nada muda: o código só roda no Android.
- Testado em 13 telas do menu, nas 4 abas e em 23 janelas, e também com o botão voltar do próprio Chrome. Falta conferir num Android de verdade.
- Item novo na novidade `n20261225a`.

## Atualização de 25/12/2026 (revisão geral, segunda parte), sem mudança no Firestore

- **Virada do ano:** a janela que explica por que as leituras e o XP zeraram se perdia quando o app se atualizava sozinho na abertura (1,5 s depois de abrir) ou era fechado antes de ela aparecer. O mesmo valia para o aviso de plano ajustado e o de sequência recomeçada. Agora ficam guardados até a pessoa fechar a janela.
- **Noite de 31/12:** a leitura aberta antes da meia-noite e concluída depois era zerada junto com as de dezembro. Agora vale como o dia 1 de 2027.
- **Uso do banco:** cada abertura do app baixava todas as curtidas, visualizações e comentários do vídeo, e o gasto crescia com o quadrado do número de pessoas: com umas 60 a 80 pessoas ativas por dia (estimativa, com 2 a 4 aberturas cada), o limite gratuito (50 mil leituras por dia) acabaria e o app ficaria sem servidor até a madrugada. Agora a barra pede só as contagens, os comentários vêm ao abrir a janela, as fotos ficam 24 h no aparelho e as notificações e as caixas do painel buscam só o que é novo. Medido com 200 pessoas: de 687 leituras por abertura para 11, e o número não cresce mais com o grupo.
- **Internet fraca:** comentário, mensagem ao suporte e pedido de oração saíam repetidos quando a pessoa tentava de novo, porque a primeira tentativa ainda chegava depois. Agora sai um só, e o que chega atrasado aparece como enviado.
- **Sem internet:** a janela de comentários dizia "Ainda não há comentários", a barra mostrava zeros e as notificações sumiam. Agora a janela diz que está sem conexão e oferece tentar de novo, e o resto continua como estava.
- **Celular que perdeu os dados com a conta ainda conectada:** o app pedia o cadastro de novo; agora traz o backup sozinho. Depois de trazer, não comemora mais um nível que a pessoa já tinha.
- Perfil: cada botão Salvar grava só a sua parte (um nome digitado e abandonado entrava ao salvar o batismo). Batismo não aceita data futura.
- Barra de comentários: espera a conta Google conectar; antes, em quem acabava de entrar, podia ficar escondida até reabrir o app. Se os comentários chegam com a pessoa já escrevendo, o campo continua aberto.
- Modo pregação: palavra muito comprida no título ou no tópico não passa mais da tela.
- **Celular sem espaço:** quando ele recusava a gravação, o app não dizia nada e, na abertura seguinte, gravava a cópia velha por cima do backup bom. Agora avisa e, ao reabrir, traz da conta o que já tinha sido enviado. Na simulação, a versão anterior perdeu 65 itens em 300 aberturas; a nova, nenhum.
- Testado: ensaio da noite da virada com um e dois celulares, idas e voltas entre telas, envio sem sinal e com sinal voltando, conta sem dados no celular, pessoa nova em 1º/1, 20/1 e 20/12/2027, letra da leitura no máximo em tela de 320 px, robô de toques em quatro datas e o SDK oficial do Firebase sem conexão. Falta conferir no iPhone.
- Novidade `n20261225a`.

## Atualização de 23/12/2026 (revisão geral), sem mudança no Firestore

- Pedido do Roger: testar cada função e cada aba e corrigir o que estivesse errado. Feito por partes, da de maior risco para a de menor (código, datas e dados, conta, leitura, abas, menu, Bíblia e 3D, pessoas e painel).
- **Backup com a mesma conta em mais de um aparelho:** abrir e fechar um celular parado gravava os dados velhos dele por cima do backup mais novo. Agora o app confere antes do primeiro envio de cada abertura e traz os dados da conta, envia os daqui ou pergunta. Na simulação com dois aparelhos, a versão anterior perdeu 308 itens em 300 aberturas; a nova, nenhum.
- **Celulares antigos:** no iPhone com iOS anterior ao 16.4 o app não abria (uma expressão em Ouvir a leitura derrubava o código inteiro) e, antes do 17.5, abria sem fundos e sem cores, também nos painéis das ilustrações em 3D. Corrigido e testado em navegadores antigos de verdade.
- Ao abrir o app, nenhuma aba vinha marcada na barra de baixo. O anúncio abria por cima do pedido de backup e do lembrete da entrada; agora espera.
- Tela de entrada: o título Privacidade e dados ficava claro sobre claro.
- Trocar de conta no mesmo celular: o @ da outra pessoa ficava até reabrir o app. Agora é conferido na hora.
- Jejum já feito: aceitava data futura, período de meses e o mesmo jejum duas vezes, com XP em todos. Agora recusa.
- Sermão: tópico com mais de uma linha aparecia cortado; o campo cresce com o texto.
- Buscas das anotações, dos sermões e do painel: agora ignoram acento, como a da Bíblia.
- Retrospectiva: as anotações e os livros lidos de dezembro de 2026 entravam nos números de janeiro e de dezembro de 2027. No XP já não entravam.
- Sequência: em país com horário de verão, mostrava um dia a menos no dia seguinte à mudança.
- Lembrete entre 23h45 e 23h59 (arquivo do Android e do computador e link do Google Agenda): o fim vinha antes do começo.
- Painel: os botões de moderação e os de responder ficavam colados. Celular bloqueado não tenta mais gravar backup.
- `tools/publicar.sh` não publica mais se houver no código o que derruba os iPhones antigos.
- Testado: todas as telas e janelas de 280 a 1440 px, claro e escuro, no Chrome, no motor atual do Safari e no de 2024; todos os botões, um a um; 77 ilustrações nas duas traduções, 22 páginas em 3D e 39 personagens; oito anos de uso sorteado; três celulares ao mesmo tempo com as regras reais do banco; e textos com código em todos os campos. Falta conferir no iPhone.
- Novidade `n20261223tg`.

## Atualização de 23/12/2026 (arrumar objetos da estante), sem mudança no Firestore

- Pedido do Roger: a pessoa escolhe onde fica cada objeto. Antes, o app punha os objetos nas pontas das prateleiras, uma de cada lado, e os do começo da fileira separavam os livros.
- Tela nova Arrumar objetos: tocar no objeto e no lugar, ou arrastar. Lugares: entre dois livros, cantos e meio do espaço livre de cada prateleira, e três posições na mesa e em cima da estante.
- O objeto fica preso ao lugar escolhido, mesmo quando entram livros novos. Quem já tinha objetos nas prateleiras passa a vê-los no canto direito até escolher.
- Objeto não abre mais prateleira vazia sozinho. O limite continua sendo um objeto por prateleira, na soma, mas a pessoa pode pôr mais de um na mesma.
- O aviso de prêmio ganhou um botão só, Escolher o lugar. A aba Decoração perdeu o seletor Mesa, Em cima e Prateleira.
- Corrigido: duas novidades do sininho tinham o mesmo código (`n20261223ob`); a dos 16 objetos passou a `n20261223bj`.
- Testado no navegador simulado de 320 a 1024 px, claro e escuro, com toque e arraste, virada para 2027, imagem de compartilhar e milhares de arrumações sorteadas. Falta conferir no iPhone.
- Novidade `n20261223ao`.

## Atualização de 23/12/2026 (registrar pregação), sem mudança no Firestore

- O Roger pediu sugestões para a janela, viu a prévia e aprovou os sete itens, mais as duas decisões abaixo.
- Janela nova que sobe de baixo, com o púlpito na cor do sermão e Salvar sempre à vista dizendo o que falta. Sermão por cartões, dia, igreja e culto com um toque; o resto em Mais detalhes.
- Editar pregação (antes só dava para excluir): tocar no registro. Nome de igreja ou culto parecido com um já usado pergunta se é o mesmo.
- Um registro só: antes, o modo pregação gravava só dentro do sermão e a aba Pregações só na aba, e as contagens não batiam. Agora a janela abre preenchida ao encerrar o cronômetro, com Completar depois e Foi só um ensaio. Os registros antigos foram juntados: mesma data e mesma mensagem viram um; os outros entram na aba para completar.
- XP: 20 por pregação só depois de completa (mensagem, igreja e culto). Pregações de dezembro completadas em 2027 não dão XP.
- Corrigido: o título do formulário e o X ficavam escondidos atrás da barra do Púlpito; era possível registrar pregação com data futura.
- Saíram o formulário antigo, o campo de minutos em Vezes que preguei e os estilos sem uso.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com teclado simulado, virada para 2027 e reabertura. Falta conferir no iPhone.
- Novidade `n20261223rp`.

## Atualização de 23/12/2026 (livros da Bíblia na estante e objetos para ganhar), sem mudança no Firestore

- Ideia do Roger: quem lê poucos livros no ano deixaria a estante sem uso. Agora cada livro da Bíblia concluído no plano entra na estante, na parte de cima; os livros da pessoa (Meus livros, status Lido) ficam na parte de baixo. Cada parte tem a sua placa, começa com uma prateleira e ganha outra quando enche. O próximo livro da Bíblia aparece tracejado e vai enchendo com os capítulos lidos.
- Objetos da Bíblia para ganhar com a leitura: de 2 para 16. Novos: arca de Noé, tábuas da Lei, trombeta de chifre, funda de Davi, botija de azeite, cetro de ouro, lâmpada de azeite, rolo do livro, vaso do oleiro, grande peixe, pães e peixes, capacete da salvação, âncora e coroa da vida. O candelabro e o leão continuam com a mesma meta. (O pedido dizia "objetos católicos da Bíblia"; foi entendido como "objetos icônicos da Bíblia", e o Roger foi avisado.)
- Lugares: mesa (3), em cima da estante (3) e, agora, dentro da estante, um objeto por prateleira. Todo objeto em pé pode ir para qualquer um dos três; a aba Decoração ganhou a escolha do lugar.
- Imagem de compartilhar com as duas partes e a contagem ("39 da Bíblia, 14 meus"). Painel de Meus livros com os livros da Bíblia também.
- As leituras de dezembro são de teste: na virada para 2027, os livros da Bíblia e os objetos ganhos com elas saem da estante e voltam conforme a leitura.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, nos seis modelos de estante. Falta conferir no iPhone.
- Novidades `n20261223lb` e `n20261223ob`.

## Atualização de 23/12/2026 (estante, cards, nome no perfil e passo a passo), sem mudança no Firestore

- Ideias do Roger, aprovadas nas prévias com três ajustes dele: card com as cores do app no lugar da cor do mês, meta maior para o candelabro e os dois objetos também em cima da estante. A abertura do app não muda (decisão dele).
- Estante: candelabro de ouro ao ler o Pentateuco inteiro (187 capítulos, 27/2 no plano) e leão de ouro ao ler o Antigo Testamento inteiro (929 capítulos, 13/10). Ficam na mesa ou em cima da estante (`EST_BI`, `EST_2L`). Aviso ao concluir a leitura que libera e quadro "Com a leitura da Bíblia" em Decorações para ganhar.
- Cards (`CD_M`, `CD_F`, `cdPede`): fundos Cores do app, Amanhecer, Papel e Noite; tamanhos Story (1080 x 1920) e Feed (1080 x 1350); linhas do versículo equilibradas; endereço do app embaixo do nome. A última escolha fica em `S.prefs`. A retrospectiva e a estante usam os mesmos fundos. Saíram `drawCard`, `ACC` e `cShade`.
- Perfil e alto das Configurações: nome escolhido no lugar do nome completo.
- Passo a passo: o passo 6 junta Palavra da semana, Pedido de oração e Carta para mim (desenho novo `TRD.mais`); os passos 1, 5 e 7 falam do botão Aa, da estante e do suporte. Continuam 8 passos.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro. Falta conferir no iPhone.
- Novidades `n20261223ou`, `n20261223cd` e `n20261223pn`.

## Atualização de 23/12/2026 (janelas com o teclado aberto), sem mudança no Firestore

- Defeito visto pelo Roger no pedido de oração, no iPhone: com o teclado aberto, a janela não rolava até o fim. O iPhone encolhe só a parte visível da tela, e o fim da janela ficava preso atrás do teclado.
- Corrigido em todas as janelas com campo de texto (`kbSync`, `kbVe`, classe `kb` no `html`): a janela ocupa só a parte visível e acompanha a linha em que a pessoa escreve. O botão do rodapé da carta e do sermão vai para o fim do texto enquanto o teclado está aberto.
- Testado com teclado simulado em 13 janelas, em 390 x 844 e 375 x 667. Falta o Roger confirmar no iPhone.
- Novidade `n20261223tc`.

## Atualização de 23/12/2026 (painel do administrador), sem mudança no Firestore

- Última parte da rodada, aprovada pelo Roger nas prévias. Só ele vê, então não entrou em Novidades.
- Painel: mensagens e pedidos de oração primeiro, lado a lado; resumo (`#ad-k`); quem precisa de atenção logo depois; pessoas em uma lista só, com a medalha do nível. Corrigido: o número de mensagens novas estava vermelho sobre vermelho.
- Pessoa (`#adp-sh`): medalha do nível no alto. Corrigido: o resumo usava a letra do texto bíblico. Moderação, caixa de mensagens e pedidos de oração no mesmo padrão.
- Saiu o botão Voltar ao painel de Pedidos de oração, porque a seta do alto faz a mesma coisa.
- Limpeza: saíram 46 regras de estilo e o código da animação antiga da carta, que ficaram sem uso nesta rodada (telas comparadas antes e depois, iguais).
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com os toques de cada tela. Falta conferir no iPhone.

## Atualização de 23/12/2026 (púlpito, ilustração, perfil, vídeos e outras janelas), sem mudança no Firestore

- Quarta parte da rodada, aprovada pelo Roger nas prévias.
- Sermão (`#ser`): Pregar fixo embaixo, Copiar e Excluir em um cartão no fim. Corrigido: o texto encostava nos botões Adicionar tópico e Anexar foto. Modo pregação: tópicos em cartões. Corrigido: o tempo aparecia cortado no botão.
- Ilustração (`#il-sh`), editar perfil (`#pe-sh`) e galeria de personagens com cartões e campos novos.
- Objetivo, opções do objetivo, escolher versículo e compartilhar sobem de baixo. Escolher versículo mostra o passo em uma barra (`#lp[data-st]`).
- Vídeos, comentários em cartões e retrospectiva do mês com anel e ícones (`.fk-h`). O aviso de que todos veem o comentário continua à vista; as outras regras ficam em Ver as regras.
- Cadastro, confirmações, conta suspensa e pedido de nova avaliação no mesmo padrão.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com os toques de cada tela. Falta conferir no iPhone.
- Novidade `n20261223jn`.

## Atualização de 23/12/2026 (pedido de oração e carta), sem mudança no Firestore

- Terceira parte da rodada, aprovada pelo Roger nas prévias.
- Pedido de oração: cena das mãos (`PO_CENA`) no cartão da Hoje e na janela; abas Novo pedido e Meus pedidos (`poAba`); caminho Enviado, Lido e Oração feita (`poPasso`); Com meu nome ou Anônimo em dois botões (`data-poan`); explicação recolhida em Como funciona. Envio, anonimato, concordância e limite de 3 por dia iguais.
- Carta: a escrita sai do cartão da Hoje e abre em tela cheia (`#ct-sh`, `ctEscreve`, `ctPoe`), com a data em que abre, contagem de palavras e o momento de selar (`#ct-ov`). No dia, a carta abre no papel (`cvAbre`). O lugar do cartão na Hoje não mudou.
- Acréscimos aprovados: rascunho guardado só no aparelho até selar (`cig-ct-r`) e frases para começar (`CT_I`).
- Corrigido: a partir de 2027, a carta não aceita mais data de 2026, que a deixaria marcada como carta de teste.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com os toques de cada tela. Falta conferir no iPhone.
- Novidade `n20261223oc`.

## Atualização de 23/12/2026 (entrada, leitura e versículo), sem mudança no Firestore

- Segunda parte da rodada, aprovada pelo Roger nas prévias.
- Tela de entrada: o fundo escuro vira um amanhecer com a Bíblia aberta (`.gc`), botões em cápsula e a concordância em um cartão. O texto de concordância não mudou nenhuma palavra.
- Leitura (`#sheet`): cabeçalho claro com o fio do quanto já foi rolado (`#sh-pg`, `shPg`), tradução, Ouvir e Instrumental em uma linha (`.fj-f`; o Instrumental fica só com o ícone até tocar) e cartão de fim da leitura (`#sh-fim`). A trava para concluir é a mesma.
- Acréscimo aprovado: botão Aa (`#sh-aa`), que muda o tamanho da letra dentro da leitura. Usa o mesmo ajuste das Configurações (`S.prof.fs`).
- Versículo (`#vsm`): a janela sobe de baixo, cores em uma linha com a atual marcada, ações em quadros. O X de tirar o grifo só aparece em versículo grifado.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com os toques de cada tela. Falta conferir no iPhone.
- Novidade `n20261223lt`.

## Atualização de 23/12/2026 (ícones e lista dos níveis), sem mudança no Firestore

- Primeira parte da rodada de níveis, entrada, janelas e painel, aprovada pelo Roger nas prévias.
- Ícones (`LVN`, `lvIcon`): uma cena colorida por nível dentro da medalha, no lugar do símbolo branco (`LVG` saiu). Bronze redondo nos níveis 1 a 4, escudo de prata nos 5 a 8 e medalha de ouro com borda recortada nos 9 a 12. Símbolos que mudaram: Testemunha com o globo (At 1:8), Mensageiro com os montes (Is 52:7), Embaixador como rolo com selo e Bom soldado como capacete, para não repetir a forma do escudo. Nomes, XP, versículos e cores iguais.
- Lista dos níveis (`#lvs`, `.nl`): nível da pessoa no alto (`#lvs-e`), grupos Bronze, Prata e Ouro, níveis que faltam com um pouco da cor e tabela de XP em linhas. Continua abrindo no nível da pessoa. O botão Fechar virou o X do alto.
- Regras comuns das janelas: cabeçalho claro, X igual em todas (`.x`), botões em cápsula, cartões sem contorno e janelas que sobem de baixo (`.fj-b`). As partes seguintes acertam o conteúdo de cada uma.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com os toques de cada tela. Falta conferir no iPhone.
- Novidade `n20261223ni`.

## Atualização de 23/12/2026 (Lembrete, Recomendações, Retrospectiva e Vídeos salvos), sem mudança no Firestore

- Última parte do visual novo das telas que faltavam, aprovada pelo Roger nas prévias.
- Lembrete diário: hora grande, dias em três botões (`#tb-d`; o `#cal-d` continua escondido, porque o código da agenda lê dele), sol e lua que mudam de lugar com a hora (`--sx`, `--sy`), explicações em três linhas com ícone e Criar lembrete em laranja. O arquivo da agenda é o mesmo.
- Recomendações: vídeo do mês primeiro, anel com os assistidos e lista igual à da Palavra da semana (`rcLin`). Sem vídeo, um cartão verde avisa quando chega o primeiro (`.rv-h`).
- Retrospectiva: mês em andamento em cartão largo no alto e próximos meses juntos em um cartão (`#rt-f`).
- Vídeos salvos: os dois botões grandes continuam; a lista fica igual à da Palavra e à das Recomendações.
- Mesmos testes das partes anteriores. Falta conferir no iPhone, principalmente o campo de hora do Lembrete.
- Novidade `n20261223le`.

## Atualização de 23/12/2026 (Minha estante, suporte e Configurações), sem mudança no Firestore

- Terceira parte do visual novo das telas que faltavam, aprovada pelo Roger nas prévias.
- Pedido dele: trocar o vitral com a cruz por outra decoração. Entrou a harpa de Davi (`harpa`, na parede, liberada com 10 livros; dez cordas, como o saltério de Sl 33:2). Quem já tinha o vitral recebe a harpa no mesmo lugar (`estTr`).
- Minha estante: livros, páginas e prateleiras em um cartão, botões em cápsula e as seis decorações de prêmio à vista (`.te-g`; tocar em uma fechada diz quantos livros faltam). A cena não mudou.
- Fale com o suporte: convite no alto (`.su-h`), tipos com ícone cheio e mensagens enviadas em um cartão só, com pergunta e resposta em balões (`.su-b`). Continua uma resposta por mensagem.
- Configurações: conta com foto e nome (`cfTopo`), aparência por miniaturas, frase do tamanho da letra inteira e Sair da conta em um cartão no fim. As opções são as mesmas.
- Mesmos testes das partes anteriores. Falta conferir no iPhone.
- Novidade `n20261223es`.

## Atualização de 23/12/2026 (Notificações e Privacidade), sem mudança no Firestore

- Segunda parte do visual novo das telas que faltavam, aprovada pelo Roger nas prévias.
- Notificações: novidades reunidas por dia (`nvDias`, um `details.nd` por dia, só o mais novo aberto; com até 3 no dia, já vêm com o texto). Em 23/12, com 136 novidades, a tela cai de 47 para menos de 3 telas de rolagem. A aba Avisos continua com o texto aberto. Marca de nova em ponto laranja (`.nv-pt`).
- Privacidade e dados: os 12 assuntos viram uma lista que abre ao tocar (`.pr-i`) e "Seus direitos" fica em destaque no fim. Nenhuma palavra da política mudou. Na tela de entrada (`#gt-pvc`), antes de a pessoa concordar, todos os textos continuam abertos.
- Corrigido: na política aberta pela tela de entrada havia dois botões de voltar, e o segundo não funcionava.
- Mesmos testes da parte anterior, também com a conta do administrador. Falta conferir no iPhone.
- Novidade `n20261223nv`.

## Atualização de 23/12/2026 (passo a passo e avisos), sem mudança no Firestore

- Primeira parte do visual novo das telas que faltavam, aprovada pelo Roger nas prévias.
- Passo a passo em tela cheia (`#tour .mbox.tt`): desenho grande por passo (`TRD`), uma frase e até três tópicos (`TOUR`), barra de progresso no alto, botão de voltar e gesto de arrastar. Os botões não mudam mais de lugar. Continuam oito passos.
- Textos encurtados com a aprovação dele: a regra completa das vidas fica em Conquistas, ao tocar nos corações (`vdRegra`).
- Avisos (`modal`): `AVI` liga cada assunto a uma cena redonda de `CQN` (novas: `aurora`, `vida`, `nuvem`, `rota`), sem o aro dourado, que é só das conquistas. Saíram os ícones antigos de `ICON` que ninguém mais usa (chama, lampada, coroa, estrela, deserto, trofeu).
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, todos os toques. As outras telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone, principalmente o gesto de arrastar.
- Novidade `n20261223pa`.

## Atualização de 23/12/2026 (Bíblia ilustrada), sem mudança no Firestore

- Última parte do visual novo das telas da Bíblia, aprovada pelo Roger nas prévias. Só acabamento: destaque do dia, cores por tipo, filtros e fileiras ficaram como estavam.
- Progresso em cartão com anel (`.it-p`), cartões sem contorno e títulos em letra normal.
- Mesmos testes da parte anterior. Falta conferir no iPhone.
- Novidade `n20261223il`.

## Atualização de 23/12/2026 (Pesquisar na Bíblia), sem mudança no Firestore

- Segunda parte do visual novo das telas da Bíblia, aprovada pelo Roger nas prévias. Continua neutra: temas sem ícone e sem cor.
- Só o botão Buscar fica laranja; testamento, tradução e temas em tons neutros. Temas em cápsulas.
- Resultado: quantos versículos e em quantos livros, um cartão por livro e atalhos por livro (`data-btl`, que carregam até o livro mesmo depois dos 150 primeiros). O grifo aparece no texto, não no cartão inteiro.
- Tema aberto com título, número de passagens e "Todos os temas". Referência em um cartão com o botão de abrir o capítulo. Sem resultado, a tela sugere o que tentar.
- Mesmos testes da parte anterior, também com a KJA (o crédito continua no fim). Falta conferir no iPhone.
- Novidade `n20261223bs`.

## Atualização de 23/12/2026 (Meus grifos e Ler a Bíblia), sem mudança no Firestore

- Primeira parte do visual novo das telas da Bíblia, aprovada pelo Roger nas prévias.
- Meus grifos: total, barra com a proporção das cores e filtro com a quantidade em cada cor (tocar de novo na cor volta a todos); um cartão por livro, com o selo dele, e o versículo com o grifo no próprio texto (`.hl-t`). Atalhos por livro a partir de 4 livros. A dica de como grifar aparece só enquanto não há grifo.
- Ler a Bíblia: cartão azul "Continue de onde parou"; botões Antigo e Novo Testamento (abre no da última leitura); um cartão por divisão. Informação nova, aprovada pelo Roger: a cor do livro enche conforme os capítulos lidos no plano (`chSet`), o livro completo ganha um visto e os capítulos lidos ficam coloridos. Ler por esta tela continua sem marcar a leitura do dia.
- Em 390 px, Ler a Bíblia caiu de 2.253 para cerca de 1.700 pontos. Meus grifos, com 19 grifos, passou de 2.971 para cerca de 3.870.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, vazio, cheio, no período de teste e com a conta do administrador; todos os toques. As outras telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223gl`.

## Atualização de 23/12/2026 (Minhas cartas), sem mudança no Firestore

- Última parte do visual novo das telas do menu, aprovada pelo Roger nas prévias. O envelope com o lacre e as cartas abertas ficaram como estavam.
- "Meu ano em cartas" (`#tk-a`): doze envelopes do ano corrente, pelo mês em que a carta foi escrita: aberta na cor do mês, selada com o lacre, tracejado sem carta. Não mostra o texto de nenhuma carta.
- Mesmos testes da parte anterior. Falta conferir no iPhone.
- Novidade `n20261223ca`.

## Atualização de 23/12/2026 (Minhas anotações e Palavra da semana), sem mudança no Firestore

- Terceira parte do visual novo das telas do menu, aprovada pelo Roger nas prévias.
- Minhas anotações: a última anotação (a do dia mais adiantado do plano) em um cartão amarelo no alto; um cartão por livro da Bíblia, com o selo dele. Busca e atalhos continuam.
- Palavra da semana: capa do vídeo da semana sem texto por cima, com o título embaixo; anel com quantos vídeos a pessoa assistiu; miniatura com visto verde nos assistidos. Em Salvos, só a lista. Enquanto não há vídeo oficial, aparece o aviso de 1º de janeiro, como antes.
- Mesmos testes da parte anterior, com sete vídeos de exemplo na lista. Falta conferir no iPhone.
- Novidade `n20261223nt`.

## Atualização de 23/12/2026 (Púlpito), sem mudança no Firestore

- Segunda parte do visual novo das telas do menu, aprovada pelo Roger nas prévias.
- Sermões: o cartão laranja "Iniciar sermão" continua, com um púlpito desenhado e o texto fora do círculo amarelo; a cor de cada sermão fica no ícone, no texto base e no botão Pregar, com fundo suave.
- Pregações: números em um cartão; lista por ano, com a data em quadrinho, público e decisões em etiquetas (sem decisões, a etiqueta não aparece) e lixeira no lugar do ×. O texto que explica a aba aparece só enquanto não há pregação registrada.
- Corrigidos: a etiqueta "Rascunho" estava sem cor; "pessoas" encostava em "Anexar foto do culto" quando a linha quebrava ali.
- Mesmos testes da parte anterior. Falta conferir no iPhone.
- Novidade `n20261223pu`.

## Atualização de 23/12/2026 (Objetivos e Meus livros), sem mudança no Firestore

- Primeira parte do visual novo das telas do menu. O Roger aprovou todas as prévias e pediu o botão "Ver minha estante" no painel da estante.
- Objetivos: resumo em cartão verde com o anel e o botão Novo objetivo (dourado quando todos foram alcançados); um cartão por situação, com linhas finas; a cor da área só no círculo e no ícone; prazo vencido em vermelho, "O prazo era fevereiro".
- Meus livros: painel da estante com as lombadas dos livros lidos, nas cores de cada pessoa, lugares tracejados para os livros a ler e o botão "Ver minha estante". Três números em um cartão. Na lista ficam os meses com livros e o mês atual; os outros viram botões que abrem o mês já com o formulário. Livro lido não é mais riscado.
- Em 390 px, com sete livros, Meus livros caiu de 1.709 para cerca de 1.560 pontos.
- Saíram as regras de CSS que ficaram sem uso.
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, vazio, cheio, com textos longos, no período de teste e com a conta do administrador; todos os toques. As outras telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223ob`.

## Atualização de 23/12/2026 (menu das três barrinhas), sem mudança no Firestore

- Última tela do visual novo, aprovada pelo Roger nas prévias. Com ela, Plano, Hoje, Conquistas, Jejum e menu estão na linguagem da barra de baixo e do Perfil.
- Funções em cartões de duas colunas, cada uma com a sua cor e um texto curto; lembrete, passo a passo e suporte em lista. Mesma ordem e mesmos grupos de antes. A tela ganhou o título Menu.
- A altura caiu de 2.189 para cerca de 1.720 pontos em 390 px.
- O Roger decidiu manter o número "maior jejum" na aba Jejum (sugestão de trocar por "neste mês", por haver menores no grupo).
- Testado no navegador simulado de 320 a 1100 px, claro e escuro, com conta nova, período de teste e conta do administrador: os 13 itens abrem e voltam para o menu, Como usar o app, X para fechar e os cinco toques em "Criado por Roger Oliveira". As outras 23 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223mn`.

## Atualização de 23/12/2026 (Jejum), sem mudança no Firestore

- Quarta tela do visual novo, aprovada pelo Roger nas prévias.
- Cartão do anoitecer ao amanhecer no lugar do bege, com relógio de 24 horas: sol ao meio-dia, lua à meia-noite e, durante o jejum, um arco do início até agora (volta completa a partir de 24 horas). Não há meta de duração, de propósito.
- Os três números foram para um cartão só. Histórico separado por mês, com o motivo em linha própria e lixeira no lugar do ×.
- O cartão do jejum em andamento na Hoje mudou junto.
- O relógio se acerta ao voltar para o app; antes podia ficar até 30 segundos atrasado.
- Corrigido nos testes: o tempo passava por cima de "6h" e "18h" a partir de 10 horas; botões cortados e tempo quebrado em duas linhas em tela estreita.
- Testado no navegador simulado sem jejum, com jejum começando, atravessando a meia-noite, com 13, 30 e 101 horas, 24 jejuns no histórico e período de teste, de 320 a 1100 px, claro e escuro; iniciar, encerrar pela Hoje, registrar, término antes do início e excluir. As outras 23 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223jj`.

## Atualização de 23/12/2026 (desenhos das conquistas), sem mudança no Firestore

- Pedido do Roger: analisar o desenho de cada conquista e mandar uma prévia. Ele aprovou a prévia inteira, com os selos.
- Doze conquistas de sequência e seis de livros viraram cenas redondas e coloridas. Corrigidos: o pé solto da Lâmpada, a neve no Deserto, a Pomba com uma asa só, os raios cortados da Estrela, a folha de oliveira (é da pomba de Noé, Gn 8:11, não do batismo de Jesus) e Pentecostes sem as pessoas de Atos 2.
- Livros: a cor da medalha antiga virou o fundo da cena. Leitor constante tem cinco livros na pilha, e Biblioteca em construção, quinze na estante.
- Na próxima conquista, o aro laranja enche conforme o progresso. Na janela, o aro dourado só aparece se ela já foi conquistada.
- Selos: borda regular com volume nos 66 livros; as dez divisões completas trocaram a coroa repetida por um símbolo próprio (tábuas, cidade murada, harpa, rolo, trombeta, cruz, barco, carta selada, tinteiro e pena de junco, Alfa e Ômega).
- O ícone da sequência na Hoje e as janelas de conquista nova usam os mesmos desenhos. O passo a passo e alguns avisos continuam com os ícones antigos.
- Os desenhos só se mexem enquanto aparecem na tela, para poupar bateria.
- Testado no navegador simulado com conta nova, período de teste, os 12 níveis e tudo completo, em 320 e 390 px, claro e escuro, com conquista nova de sequência e de livro. As outras 22 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223ds`.

## Atualização de 23/12/2026 (Conquistas), sem mudança no Firestore

- Terceira tela do visual novo, aprovada pelo Roger nas prévias.
- Cartão do nível inteiro na cor do nível, com o canto amarelo do ícone; vidas, Meu XP e Todos os níveis dentro dele. Os nove números foram para um cartão só, cada um com o seu ícone; o que está em zero fica cinza.
- Conquistas de sequência e de livros em medalhas redondas: douradas as conquistadas, com contorno laranja a próxima, cinza as que faltam. A próxima meta fica no alto do mesmo cartão.
- Selos em dois cartões, Antigo e Novo Testamento. Cada divisão tem um anel com os selos já ganhos (ou o selo da divisão, quando completa) e abre com um toque. As que ainda não começaram vêm fechadas (decisão do Roger; antes todas vinham abertas).
- Nada mudou nas regras de XP, níveis, vidas, medalhas e selos.
- Testado no navegador simulado nos 12 níveis, com conta nova, período de teste, conquistas novas e tudo completo, de 320 a 1100 px, claro e escuro, e com o celular deitado. As outras 23 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223cq`.

## Atualização de 23/12/2026 (Hoje), sem mudança no Firestore

- Segunda tela do visual novo, aprovada pelo Roger nas prévias.
- Cartão da leitura com o sol e a Bíblia do botão Hoje da barra, data e setas numa cápsula, botões Ler agora e Ouvir maiores.
- Sequência com os sete dias da semana e o nível com barra de XP, como no Perfil. Pendentes com botão Ler no lugar do quadradinho vazio.
- Palavra da semana com capa limpa e botão de tocar no canto; "Todos os vídeos" virou link. Recomendações de livros logo abaixo, no cartão verde. Com os dois vídeos por ver, a tela fica 5% mais longa que antes.
- Versículo do dia no amarelo do ícone, sem a textura, com "Criar card" ao lado da referência. Meu 2027 com anel e o selo do livro atual. Carta para mim com o envelope de papel e o lacre.
- A ordem dos cartões não mudou. O cartão do jejum em andamento muda junto com a aba Jejum.
- Testado no navegador simulado em 18 situações (período de teste, 1º/1, retrospectiva, vidas em risco, em uso e em recuperação, muitas atrasadas, plano ajustado, dia lido, cartas, jejum em andamento, KJA, pedido de oração e fim do ano), em 320 e 390 px, claro e escuro. As outras 23 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223hj`.

## Atualização de 23/12/2026 (Plano), sem mudança no Firestore

- Pedido do Roger: depois da barra e do Perfil, analisar o layout de cada aba e mostrar prévias. Ele aprovou todas e pediu para começar pelo Plano.
- Meses em botões com o quanto já foi lido; o escolhido fica laranja com o canto amarelo, como na barra de baixo, e aparece na tela mesmo no fim do ano.
- Cartão do mês com anel de progresso, leituras atrasadas e três números; Ver tudo mostra os outros. "Criar imagem da retrospectiva" virou "Criar imagem do mês" (mesma imagem).
- Dias agrupados por semana, de domingo a sábado, com um traço por dia. Só a semana de hoje abre sozinha. Cada dia mostra a data em destaque, o dia do plano e o número de capítulos. A leitura de hoje tem o botão Ler.
- Com dados de março, a tela caiu de 3.216 para cerca de 1.600 pontos de altura, e a leitura de hoje subiu de 2.088 para cerca de 1.050.
- Plano ajustado: o quadrinho mostra o número do dia do plano, porque a data do plano não é a de hoje.
- Testado no navegador simulado em 320, 360, 375, 390, 430, 768 e 1100 px, claro e escuro, com conta nova, período de teste, 1º/1, março, fim de dezembro, atrasos e plano ajustado. As outras 23 telas ficaram iguais às de antes, ponto a ponto. Falta conferir no iPhone.
- Novidade `n20261223pl`.

## Atualização de 23/12/2026 (três versículos da Bíblia Livre), sem mudança no Firestore

- Aprovado pelo Roger, depois de reler as correções da revisão. Não são erros de digitação: mudam a redação da Bíblia Livre, por isso os três aparecem no crédito do texto, no fim da aba Conquistas.
- Levítico 8:31: "Comei a carne à porta" passou a "Cozei a carne à porta". O verbo hebraico é cozinhar; Almeida Corrigida Fiel, Almeida Atualizada e KJA trazem "Cozei". A edição de 2018 e a Reina-Valera 1909 têm "Comei".
- Mateus 22:7: "Então o rei enviou os seus exércitos" passou a "Quando o rei ouviu isto, ficou irado. Então enviou os seus exércitos". A edição de 2018 traz a frase partida: "Quando o rei Então enviou".
- Lucas 11:36: "Então sendo teu corpo todo luminoso" passou a "Então, se teu corpo todo for luminoso". A edição de 2018 traz "Então se sendo teu corpo"; o grego tem o "se".
- Releitura das correções: as 834 da Bíblia Livre e as 176 da KJA, mais as de 21 e 22/12/2026, foram relidas uma a uma; 150 trocas de palavra foram comparadas com outras três traduções. Nenhuma outra mudança foi necessária. Em Oseias 3:3 há divergência entre traduções: ficou "e eu [esperarei] por ti", como na Almeida e na KJA.
- `BOOK_CACHE` subiu para `cig-livros-v9`. Novidade `n20261223tv`.

## Atualização de 23/12/2026 (barra de baixo e Meu perfil), sem mudança no Firestore

- Pedido do Roger: botões da barra de baixo mais modernos e aba Meu perfil mais moderna, atrativa e bonita.
- Barra: a aba aberta fica num botão laranja com o canto amarelo, como o ícone do app, que desliza de uma aba para a outra (`.tb-p`, `tbPos`). Ícones novos, em contorno na aba parada e cheios na aberta: sol nascendo sobre a Bíblia (Hoje), calendário (Plano), medalha (Conquistas), prato com ponteiros de relógio (Jejum) e a foto (Perfil). Cada ícone faz um movimento curto ao abrir a aba; com "reduzir movimento" ligado no celular, nada se mexe. Nas telas do menu, sem aba aberta, o botão some.
- Perfil: personagem favorito em pé na capa, com o nome num botão que abre o 3D (sem personagem, uma silhueta abre a galeria); foto e nome à esquerda; nível com barra de progresso, que abre a lista de níveis; números com ícones; versículo de vida em destaque, com letra que se ajusta ao tamanho do texto; "Por que <personagem>?"; batismo por extenso, com os anos; retrospectiva, com os 12 meses nas suas cores, e vídeos salvos em dois quadros.
- Edição saiu do fim da tela para a folha "Editar perfil" (`#pe-sh`, `peAbre`), aberta pelo botão ao lado da foto, pela própria foto ou pelos itens de "Complete seu perfil". A folha tem uma prévia da capa com a foto. Mesmos campos, ids e botões de salvar.
- O motivo do personagem agora fica guardado por personagem (`S.prof.persWs`): trocar de Davi para Ester não mostra mais o texto de Davi em Ester, e voltar para Davi traz o texto de volta. Só no aparelho e no backup.
- Consertos no caminho: botões de gênero lado a lado no Perfil (estavam um embaixo do outro), texto dos campos na cor normal e a etiqueta 2027 do cabeçalho, que ficava embaixo do sininho em telas de 320 px.
- Passo a passo (`TOUR`) com o texto novo do Perfil. Testado no navegador simulado em 320, 360, 375, 390, 430 e 1100 px, claro e escuro, com perfil cheio e vazio, nome e versículo longos; as outras 20 telas ficaram iguais às de antes. Falta conferir no iPhone.
- Novidade `n20261223pb`.

## Atualização de 23/12/2026 (revisão das duas Bíblias e filtro Em 3D), sem mudança no Firestore

- Pedido do Roger: conferir as duas versões da Bíblia inteiras e corrigir os erros. Os 66 livros de cada uma passaram por dicionário, comparação com outras traduções, concordância de gênero e número, crase, contrações, maiúsculas, pontuação, espaços e pares de palavras que não aparecem em nenhum outro lugar.
- Bíblia Livre: 834 versículos corrigidos. A maioria dos erros já vem da edição original (a de 2018 foi baixada e comparada). Exemplos: "estátua de sai" → sal (Gn 19:26), "asas de águas" → águias (Êx 19:4), "um só oração" → coração (At 4:32), "velo de lã na era" → eira (Jz 6:37), "sonho" → sono (Gn 2:21, Mt 1:24), "de onde quer que tu fores" → aonde (Rt 1:16). Também saíram restos de tradução automática ("por encima", "de onde" no lugar de "onde", "da uma parte", "o um ao outro") e os espaços em "disse -lhes".
- King James Atualizada: 176 versículos, só defeitos evidentes de digitação ou da extração do PDF (nota "1" no fim do versículo, palavra partida, acento, crase, nome próprio que a própria KJA escreve certo em outro lugar). Vocabulário e estilo não foram tocados, por causa do acordo com a Abba Press. Os casos de dúvida ficaram numa lista para o Roger (documento `kja-correcoes` do projeto).
- `BOOK_CACHE` passou para `cig-livros-v8`. Citações das ilustrações (263), dos níveis (12), do versículo do dia, das páginas em 3D e dos personagens conferidas com `books/` depois das correções.
- Bíblia ilustrada: filtro "Em 3D" logo depois de "Todas", com a contagem, em grade de duas colunas por seção (`.ils-g`). Nesse filtro, tocar abre a ilustração e já o 3D por cima (`data-il3a`); ao fechar, fica o desenho. Selo 3D nos cards, no destaque e no botão da leitura (`il3sel`, `il3tem`, `IC3D`). Celular sem WebGL não vê o filtro nem o selo.
- Novidades `n20261223rb` e `n20261223f3`.

## Atualização de 23/12/2026 (personagens favoritos em 3D), sem mudança no Firestore

- Pedido do Roger: os 39 personagens esculpidos entraram no app. O desenho antigo (`persSVG`, `PERS_IT`) saiu.
- Perfil: imagem do personagem ao lado da foto e em Sobre mim. Tocar abre o 3D, com o movimento de cada um, os versículos que serviram de base e o aviso do que é imaginação.
- Escolha por galeria, com filtros de homens e mulheres, no lugar da lista de nomes. Escolher já salva. A opção de sugerir outro personagem fica no fim. A escolha de cada pessoa foi mantida.
- Quatro novos: Lázaro, Estêvão, Joquebede e Noemi. O último grupo (Lázaro, Estêvão e Joquebede) foi feito no mesmo dia.
- Quem lê na KJA vê os versículos na KJA, com o crédito. Celular sem 3D ou sem internet fica com a imagem e os textos.
- `personagens/` (33 MB no total; cada modelo tem uns 0,8 MB e só é baixado ao tocar), gerada por `tools/personagens/leva.py`; `PERS_V` carimbado por `tools/publicar.sh`. A biblioteca `3d/three-0.188.0.js` ganhou `MeshDepthMaterial`, `Vector4` e `NormalBlending`.
- Citações: 177 trechos conferidos com `books/`. Testado no navegador simulado em 320, 390 e 1280 px, claro e escuro, com KJA, sem internet e sem WebGL; falta conferir em aparelho de verdade.
- Novidade `n20261223pe`.

## Atualização de 22/12/2026 (sons e sugestão de personagem), sem mudança no Firestore

- Defeito relatado pelo Roger: nenhum som saía (nível, conquista, leitura, grifo). Causa mais provável: no iPhone, o `AudioContext` fica mudo depois que o app vai para segundo plano, da voz do Ouvir, de vídeo ou de ligação, às vezes dizendo que está `running` (WebKit 291892, 263627, 283419). O app criava um só e o usava até ser fechado. O teste que imita esse comportamento deixou a versão anterior muda em tudo e a nova com som.
- `SOM` refeito: fecha o `AudioContext` ao sair do app, cria outro no próximo toque, confere meio segundo depois do toque se ele acordou (`vigia`) e recria se estiver suspeito (`velho`) ou parado há 15 s. `SOM.renova()` é chamado pelo Ouvir, pelo instrumental, pelos vídeos e pelo 3D. Som pedido com o áudio acordando espera até 1,5 s, em vez de se acumular.
- Concluir a leitura com o Ouvir ligado para a voz antes de tocar o som.
- Configurações › Sons do app: botão "Testar os sons" (`#som-tt`, `SOM_N`), um som por toque, com o nome.
- Ideia do Roger: no fim da lista de personagens do Perfil, "Sugerir outro personagem" abre um campo (`#ps-sg`) e manda o nome como `feedback` tipo `sugestao`, com o começo `PS_TX`. O painel reconhece (`psDe`), mostra o filtro Personagens e o quadro "Personagens mais pedidos", que conta pessoas diferentes em todas as abas.
- O campo avisa se o personagem já está na lista, se a pessoa já o sugeriu e que Deus, Jesus e o Espírito Santo não entram.
- `sgEnvia(tipo, texto)` passou a ser o envio comum do suporte e da sugestão.
- Novidade `n20261222so`. Testado no navegador simulado; falta o Roger confirmar no iPhone.

## Atualização de 22/12/2026 (Minha estante), sem mudança no Firestore

- Ideia e pedido do Roger: em Meus livros, o botão Minha estante abre um escritório com a estante da pessoa. Ela começa vazia e recebe os livros marcados como Lido, com o nome na lombada, na ordem de leitura.
- Escolhas da pessoa: 6 modelos de estante, 14 cores de parede, 4 acabamentos e 19 decorações, sendo 6 liberadas pelas medalhas de 1, 5, 10, 15, 20 e 25 livros. A janela e o relógio seguem a hora do celular; o quadro mostra a referência do versículo de vida e o porta-retrato, a foto do perfil.
- Ao marcar um livro como Lido, abre a escolha da cor do livro, da cor do nome, do estilo da lombada, do nome curto e da data em que terminou. A espessura segue o número de páginas. O app avisa quando o nome não aparece na cor escolhida.
- A estante ganha prateleiras conforme enche. Tocar em um livro mostra o nome inteiro e permite mudar as cores. O botão Compartilhar cria a imagem da estante.
- `S.books` passou a guardar a data de conclusão (`fim`). Livros marcados antes ficam no começo da estante, sem data, e a pessoa pode informar.
- Mudaram também o aviso das medalhas de livros (diz qual decoração foi liberada), a confirmação de excluir livro lido, a descrição de Meus livros no menu e o passo a passo.
- Novidade `n20261222et`. Testado no navegador simulado em 320, 390 e 820 px, nos temas claro e escuro, com 0, 1, 5, 12 e 27 livros; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (mais seis versículos), sem mudança no Firestore

- Pedido do Roger: erros de digitação corrigidos na Bíblia Livre em Marcos 11:8 (ponto final repetido), Marcos 11:11 ("depois que ter visto" virou "depois de ter visto"), João 2:20 ("e tu o levantarás tu" virou "e tu o levantarás"), João 18:1 ("em que ele entrou ele" virou "em que ele entrou") e Apocalipse 2:24 ("quantos não tem" virou "quantos não têm"), e na KJA em João 8:59 ("apedre-já-lo" virou "apedrejá-lo").
- `BOOK_CACHE` subiu para `cig-livros-v7`. João 2:20 também foi acertado em `3d/jerusalem.html`. Conferidas com `books/` todas as citações do app: 295 nas 22 páginas em 3D, 263 nas ilustrações, 12 nos níveis e os 365 versículos do dia. Só uma estava diferente, o versículo do dia de 1 Coríntios 2:9 ("nem subiram" virou "e que não subiram", como no livro).
- Novidade `n20261222dg`, que junta os três lotes de correções do dia: 14 versículos da Bíblia Livre e 1 da KJA.

## Atualização de 22/12/2026 (Jerusalém no tempo de Jesus em 3D), sem mudança no Firestore

- Pedido do Roger: 22ª ilustração em 3D e a última das oito com ressalvas, página `3d/jerusalem.html` (ilustração `jerusalem-jesus`).
- "A cidade": Jerusalém inteira em tamanho real, com o relevo real, medido do espaço (SRTM, NASA e USGS), e os vales antigos refeitos, 2.495 casas, os muros com as 60 e as 14 torres da conta de Josefo e 22 lugares com versículo e explicação. A barra muda a hora do dia, do amanhecer à noite de lua cheia. O botão Muro de hoje mostra o muro de 1541 por cima.
- "A última semana": onze passos, da chegada (Lucas 19:41) ao monte das Oliveiras (Atos 1:9), com o caminho aparecendo no chão, a luz de cada momento e o botão Percorrer. Pilatos e Gólgota mostram as duas hipóteses ao mesmo tempo: linha cheia (a mais aceita) e tracejada.
- "No chão": seis lugares da altura dos olhos (monte das Oliveiras, pátio do Templo, rua ao pé do muro, Siloé, Getsêmani à noite e jardim do túmulo).
- Sem cena de violência: um ponto de luz marca o caminho e as cruzes aparecem vazias, de longe.
- Marcado como incerto ou desenho: segundo muro, Pretório, Gólgota, casa de Caifás, cenáculo, Herodes Antipas, forma dos prédios, casas, ruas menores e trajetos. Também corrige duas ideias comuns: o Vale de Hinom como lixão em chamas (é explicação da Idade Média) e o piso da Antônia como o do julgamento (é uns cem anos depois).
- Cenário gerado por `tools/jerusalem` (ver o LEIA.md de lá). `3d/base.js` ganhou a opção `texto(vista)`; as outras 21 páginas foram abertas e seguem sem erro.
- Novidade `n20261222je`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (mais sete versículos da Bíblia Livre), sem mudança no Firestore

- Pedido do Roger: erros de digitação corrigidos em Levítico 25:29 ("cidade cercado" virou "cidade cercada"), Números 8:7 ("face passar" virou "faze passar"), 1 Samuel 24:11 ("tua manto" virou "teu manto"), Oseias 1:2 ("munto" virou "muito"), Zacarias 1:6 ("nossos antos" virou "nossos atos"), Efésios 6:13 ("dia mal" virou "dia mau") e Apocalipse 2:24 ("dourina" virou "doutrina"). `BOOK_CACHE` subiu para `cig-livros-v6`.

## Atualização de 22/12/2026 (armadura de Deus em 3D), sem mudança no Firestore

- Pedido do Roger: 21ª ilustração em 3D e a sétima das oito com ressalvas, página `3d/armadura.html` (ilustração `armadura`).
- "A armadura" e "Vestir tudo": as peças saem do suporte e vestem o soldado na ordem de Efésios 6:14-18 (cinturão, couraça, calçados, escudo, capacete, espada e, por fim, a oração, de joelhos).
- "As flechas" ("As setas" na KJA): as flechas inflamadas cravam no escudo e se apagam (6:16). O texto lembra que a luta não é contra pessoas (6:12).
- "Paulo em Roma": a casa alugada, a corrente até o soldado e a carta (Atos 28:16; Efésios 6:20-21).
- Marcado como desenho ou incerto: cores, penacho, desenho do escudo, tipo de couraça (muitos usavam cota de malha), rosto de Paulo, a casa, a forma da corrente, o lugar e a data da carta. A origem da imagem em Isaías 59:17 também aparece.
- Pessoas novas em `tools/figuras`: `legionario.cpp` e `paulo.cpp`. A couraça, o talabarte, o escudo e a espada são feitos na própria página.
- Novidade `n20261222ar`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (moedas da Bíblia em 3D), sem mudança no Firestore

- Pedido do Roger: 20ª ilustração em 3D e a sexta das oito com ressalvas, página `3d/moedas.html` (ilustração `moedas`).
- "A mesa": tudo na mesma escala, com oito histórias na barra (a oferta da viúva, a César, um dia de trabalho, a moeda perdida, a moeda do peixe, as trinta moedas, os cambistas e o perfume).
- "De perto": lepto, denário e siclo de Tiro de pé, com os dois lados em relevo. A barra ou o botão Virar vira as moedas; o botão Com 1 real compara os tamanhos.
- "Quanto valia": de 128 leptos até 300 denários, em pilhas de dez, contados em dias de trabalho.
- Relevo das moedas desenhado em código (`tools/moedas`), sem foto de terceiros. Mão, peixe e bolsa em `tools/figuras/coisas.cpp`.
- Marcado como desenho ou incerto: qual era a moeda da viúva, qual denário Jesus viu, quem é a mulher no verso do denário, o tipo das trinta moedas, a espécie do peixe, a caixa de ofertas e os valores, que são aproximados. A morte de Judas não é citada, porque o app tem menores.
- Novidade `n20261222mo`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (três versículos da Bíblia Livre), sem mudança no Firestore

- Pedido do Roger: erros de digitação corrigidos em Gênesis 26:29 ("y como" virou "e como"), 1 Samuel 17:47 ("é la guerra" virou "é a guerra") e Hebreus 11:34 ("tonaram-se" virou "tornaram-se"). `BOOK_CACHE` subiu para `cig-livros-v5`, para quem já tinha lido esses livros receber o texto certo.

## Atualização de 22/12/2026 (estátua de Nabucodonosor em 3D), sem mudança no Firestore

- Pedido do Roger: 19ª ilustração em 3D e a quinta das oito com ressalvas, página `3d/estatua.html` (ilustração `estatua`).
- "A estátua": três formas possíveis com as mesmas medidas do texto, 26,7 x 2,7 m (pedestal alto, coluna com a figura no alto e figura alta e fina). O botão Comparar põe ao lado um prédio de 9 andares e uma pessoa.
- "A história" e "Ver a história": a consagração, a música e a multidão que se prostra, os três em pé, a resposta ao rei, a fornalha, os quatro no fogo e a saída, sem queimadura nem cheiro de fogo.
- "A fornalha": a barra aumenta o calor até "sete vezes mais" (Daniel 3:19).
- Marcado como desenho ou incerto: toda a forma da estátua e quem ela representava, o lugar do campo de Dura, os instrumentos, as roupas e a forma da fornalha. O quarto homem aparece só como luz, com as duas leituras (anjo ou o próprio Cristo). A morte dos soldados (3:22) não é mostrada nem citada.
- `figura.js`: mangas compridas agora acompanham o antebraço (partes de nome `tunica` abaixo da cintura, perto do braço).
- Novidade `n20261222es`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (Golias em 3D), sem mudança no Firestore

- Pedido do Roger: 18ª ilustração em 3D e a quarta das oito com ressalvas, página `3d/golias.html` (ilustração `golias`).
- "A altura": Golias ao lado de uma pessoa de 1,70 m, de uma porta de 2,10 m, de uma cesta de basquete (3,05 m) e de uma régua em côvados. A barra troca entre as duas medidas dos manuscritos, 2,9 m e 2,0 m.
- "As armas": ele se arma na ordem de 1 Samuel 17:5-7 (capacete, couraça, caneleiras, bronze às costas, lança, escudeiro) e, por fim, a espada (17:45, 17:51).
- "O desafio" e "Ver a história": o vale de Elá com os dois exércitos, os quarenta dias, as cinco pedras, Davi diante de Golias, a funda e a queda. O desenho para em 17:49-51a, sem sangue e sem a morte pela espada, porque o app tem menores.
- Marcado como desenho ou incerto: forma do capacete e do escudo, rosto e roupa, altura de Davi (1,60 m no modelo), sentido da palavra kidon (17:6), haste "como peça de tear" e tamanho do vale, encurtado. Em 17:6, a Bíblia Livre diz caneleiras de ferro; o hebraico diz bronze, e a página avisa.
- Pessoas novas em `tools/figuras`: Golias, Davi moço e uma pessoa de hoje.
- Novidade `n20261222go`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (portas de Gaza em 3D), sem mudança no Firestore

- Pedido do Roger: 17ª ilustração em 3D e a terceira das oito com ressalvas, página `3d/portas-gaza.html` (ilustração `sansao-gaza`).
- A barra segue Juízes 16:2-3 em seis momentos: a cidade fechada, meia-noite, a porta arrancada, nos ombros, monte acima e no alto do monte. "Ver a história" passa tudo em sequência, da noite ao nascer do sol, com a câmera acompanhando; se a pessoa mexer na cena, a câmera para de acompanhar.
- Sansão (com as sete tranças) e os guardas filisteus foram esculpidos em `tools/figuras`. A porta tem duas folhas, dois pilares em encaixes de pedra e o ferrolho, e sai inteira do lugar.
- "O caminho": mapa em relevo com as duas leituras do texto, um morro perto de Gaza (Muntar, a uns 2 km) ou um monte perto de Hebrom (60 km e quase 900 m de subida).
- Marcado como desenho ou incerto: medidas e forma da porta (a de Gaza daquele tempo não é conhecida), roupas e rostos, como ele passou pelos espias, hora da chegada, o que fez com as portas no fim e o caminho, encurtado na cena. Juízes 16:1 não é citado; a página só diz que Sansão estava em Gaza.
- Fontes das medidas: Jack M. Sasson, estudo sobre a porta de Gaza (Vanderbilt), para a construção e a largura das portas.
- Na cama de Ogue, os olhos das pessoas ficaram mais nítidos (`figura.js`). Novidade `n20261222pg`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (cama de Ogue em 3D), sem mudança no Firestore

- Pedido do Roger: 16ª ilustração em 3D e a segunda das oito com ressalvas, página `3d/cama-ogue.html`.
- A cama tem 9 x 4 côvados (4,0 x 1,8 m) num salão em Rabá. A barra troca entre as leituras dos estudiosos: toda de ferro, madeira com ferro, sarcófago de pedra (leitura da KJA) e dólmen.
- "Medir": um homem conta os côvados com o antebraço, 9 de comprimento e 4 de largura. "Comparar": pessoa de 1,70 m deitada, cama king size, boneco de barro com a altura de Golias (2,9 m) e carro compacto sem marca. "Ao lado dela": a vista de uma pessoa em pé.
- "O reino de Basã": mapa em relevo com a campanha de Deuteronômio 3 em cinco momentos (reino, caminho de Israel, batalha em Edrei, sessenta cidades, terra repartida).
- Ogue não é desenhado, porque o texto não diz a altura dele. Marcado como desenho ou incerto: forma e altura da cama, salão, posição da maioria das cidades, traçado do caminho e limites das tribos. A cama do templo de Marduque, com as mesmas medidas, vem da tabuinha de Esagila (oracc.museum.upenn.edu/btto/Q007970).
- Novas peças comuns: `3d/figura.js` (pessoas esculpidas que dobram braços, pernas e tronco) e `3d/relevo.js` (mapa em relevo). Fontes das esculturas em `tools/figuras`.
- A biblioteca `3d/three-0.188.0.js` ganhou mais seis partes; as outras 15 páginas foram abertas com ela, sem erro. Novidade `n20261222co`. Testado no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (vestes do sumo sacerdote em 3D), sem mudança no Firestore

- Pedido do Roger: 15ª ilustração em 3D e a primeira das oito com ressalvas, página `3d/vestes.html` (ilustração `sumo-sacerdote`).
- Arão e as roupas foram esculpidos com a mesma técnica dos personagens favoritos (`tools/vestes`), e cada peça é uma malha própria. Os desenhos dos tecidos, as pedras, as correntes, os 36 sinos e as 36 romãs são feitos na página.
- A barra veste Arão na ordem de Levítico 8:7-9; "Ver vestir" passa tudo em sequência. No peitoral, a barra percorre as doze pedras, com o nome da tribo gravado; os dois ônix dos ombros trazem seis nomes cada um. "Ouvir os sinos" balança a barra do manto e toca o som (gerado no aparelho, só ao tocar no botão). "Só de linho" mostra a roupa do Dia da Expiação (Levítico 16:4). "As oito peças" põe cada peça num suporte, incluindo os calções.
- Marcado como desenho ou incerto: corte das roupas, forma do éfode e da mitra, desenhos do tecido, quantidade de sinos, identificação e cor das pedras (os nomes seguem a tradução escolhida), ordem das tribos no peitoral, pés descalços. O Urim e o Tumim não são desenhados: o modelo só abre o bolso do peitoral. A história da corda no pé aparece como tradição tardia, fora da Bíblia.
- Na KJA mudam os nomes das peças (colete sacerdotal, cinturão, turbante, flor de ouro) e das pedras.
- A biblioteca `3d/three-0.188.0.js` ganhou uma parte (`MeshPhysicalMaterial`, para as pedras); as outras 14 páginas foram abertas com ela, sem erro.
- Novidade `n20261222vs`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (Nova Jerusalém em 3D), sem mudança no Firestore

- Pedido do Roger: 14ª ilustração em 3D, página `3d/nova-jerusalem.html`. Com ela terminam as ilustrações em 3D sem ressalva.
- A barra segue Apocalipse 21 e 22 em seis momentos (descendo do céu, o muro e as portas, a medida, ouro e pedras, sem sol nem lua, o rio e a árvore). "Ver a visão" passa tudo em sequência, com a câmera acompanhando; se a pessoa mexer na cena, a câmera para de acompanhar.
- A cidade tem 12 x 12 x 12 blocos, cada um valendo 1.000 estádios. O botão troca entre cubo e pirâmide, porque o texto só diz que comprimento, largura e altura são iguais.
- Em "As doze portas", a barra passa pelos nomes das tribos; em "Os doze fundamentos", pelas doze pedras; em "A árvore da vida", pelos doze meses.
- "Tamanho real": a cidade de 2.220 km sobre o mapa de hoje, com a órbita da Estação Espacial, e o muro de 64 m ao lado de um prédio de 21 andares e de uma pessoa. "Por dentro": diante da porta, na praça de ouro (com reflexo), à beira do rio e diante do trono.
- Deus e o Cordeiro não são desenhados: no trono há só luz. Marcado como desenho ou incerto: prédios, tamanho das portas, forma dos anjos, frutos, tanque no fim do rio, ordem dos nomes das tribos (segue Ezequiel 48) e dos apóstolos (segue Mateus 10, com Matias, de Atos 1:26), fundamentos empilhados, identificação de algumas pedras, leitura simbólica ou literal dos números, muro em altura ou espessura (a KJA traduz como altura, e o jaspe como diamante).
- Mapa do globo: Natural Earth (domínio público), simplificado. Novidade `n20261222nj`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (casa do século I em 3D), sem mudança no Firestore

- Pedido do Roger (terceira da mesma leva): 13ª ilustração em 3D, página `3d/casa-sec1.html`. Casa de Cafarnaum com paredes de basalto, pátio com forno, moinho e potes, escada de pedra por fora, teto de vigas, galhos e barro, parapeito e casas vizinhas, com a cena de Marcos 2:1-12.
- A barra tem cinco momentos (a casa cheia, pela escada, abrindo o teto, descendo a maca, ele se levanta) e a câmera vai para o lugar certo de cada um. "Ver a história" passa tudo em sequência, com a câmera acompanhando; se a pessoa mexer na cena, a câmera para de acompanhar.
- "Fechar a casa" põe de volta a parede da frente e a mureta; "Medidas"; "Por dentro" tem quatro lugares (no meio do povo, no terraço, de cima do buraco e no pátio).
- Explicado na página: Marcos diz que cavaram o teto e Lucas fala em telhas (na KJA, "abertura no teto"); muitos pensam que era a casa de Pedro, mas o texto não diz; o parapeito da lei (Dt 22:8) e o terraço em Atos 10:9 (em Jope, outra casa). Marcado como desenho: as medidas aproximadas, o tamanho do buraco, a forma da maca, as cordas, o lugar de cada pessoa e a altura do parapeito.
- Novidade `n20261222cs`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (barco da Galileia em 3D), sem mudança no Firestore

- Pedido do Roger (mesma leva dos objetos): 12ª ilustração em 3D, página `3d/barco-galileia.html`. Barco de 8,3 x 2,3 x 1,3 m, no tamanho do achado de 1986, com Jesus e os doze a bordo, remos, vela, redes e a popa coberta.
- A barra muda o mar (calmo, vento, tempestade, grande calmaria) e "Ver a travessia" conta Mateus 8 em sequência: Jesus dorme na popa, as ondas entram no barco, ele se levanta e o mar se aquieta. Na praia, a barra vira a hora do dia.
- Três vistas: no mar, na praia (casco, redes, o achado de 1986 no lodo) e por dentro (três lugares, inclusive no meio da tempestade). "Medidas" e a comparação com dois carros populares.
- Marcado como desenho: o lugar de cada pessoa, a cor das roupas, a vela e a altura das ondas. O texto diz que as ondas cobriam o barco, sem dar medida. Nada liga o barco achado a Jesus ou aos discípulos: ele só é da mesma época.
- Novidade `n20261222bg`. Testado como as anteriores, no navegador simulado; no mar o desenho não para (as ondas se mexem), na praia e no achado para quando nada muda. Falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (objetos citados por Jesus em 3D), sem mudança no Firestore

- Pedido do Roger (tirou o agendamento das 7h30 e mandou fazer na hora): 11ª ilustração em 3D, página `3d/objetos-jesus.html`. Um pátio da Galileia com nove objetos dos ensinos de Jesus, todos na mesma escala (no desenho em 2D cada um tem a sua): lâmpada, cesto e luminária; moeda perdida; fermento na massa; odre velho e novo; remendo; moinho de jumento; moinho de mão; jugo; trave e cisco.
- A barra muda conforme o objeto: a lâmpada sai de debaixo do cesto e vai para a luminária (a casa escura clareia de verdade), a mulher acende, varre e acha a moeda, a massa cresce e vira 60 pães, o odre velho rasga, o remendo encolhe e repuxa a roupa, o moinho gira. Tocar no objeto já mostra a sequência; "Ver acontecer" repete. Sem objeto escolhido, a barra é a hora do dia.
- Marcado como desenho: a casa, o pátio, as pessoas, a altura da luminária, a forma do jugo, o tamanho da viga e o canto da moeda. Contas aproximadas: pedra de cima do moinho com uns 400 kg (volume do modelo, basalto) e 18 kg de pão com 22 litros de farinha.
- Pessoas novas em `3d/gente.js` (rosto, mãos, pregas na roupa, posições em pé, sentada, ajoelhada e no chão), para usar nas próximas páginas.
- Novidade `n20261222oj`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (templo de Ezequiel em 3D), sem mudança no Firestore

- Pedido do Roger: décima ilustração em 3D, feita sozinha, com página própria (`3d/templo-ezequiel.html`). O conjunto inteiro em escala, com o côvado longo de 52 cm: muro de 500 x 500 côvados, seis portas com três salas de cada lado, trinta câmaras, quatro cozinhas, pátio interno com altar, casa com câmaras laterais em três andares, câmaras dos sacerdotes e edifício do oeste, no alto de um monte.
- A barra "Siga a medição" ergue as partes na ordem do texto e termina com a glória do Senhor entrando pela porta do oriente (só como luz; a câmera acompanha e a porta se fecha) e com o rio e as árvores de Ezequiel 47. "Abrir" corta as paredes e mostra as salas; "Medidas" mostra 500, 100 e 50 côvados; "Comparar" põe um campo de futebol ao lado; "Por dentro" tem sete paradas.
- Ezequiel e o homem com aparência de bronze, com a cana de 3,1 m e o cordel de linho, vão para perto da parte escolhida e servem de escala. Não há mais ninguém: na visão o templo aparece vazio.
- Diferenças explicadas: 500 canas (hebraico) e 500 côvados (Septuaginta); pórtico de 11 e de 12 côvados; pilares de 60 côvados (40:14); oito ou doze mesas; número de colunas na KJA. Marcado como reconstrução: alturas, telhados, lugar das trinta câmaras, enfeites de fora, muro do pátio interno, fogões e o tamanho do rio (cresce mais depressa que no texto).
- Novidade `n20261222te`. Testado como as anteriores, no navegador simulado (versículos iguais aos livros nas duas traduções, botões, barra, 320 a 1280 px, claro e escuro, as outras nove abrindo); falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (cartas de teste), sem mudança no Firestore

- Pedido do Roger: as cartas escritas em dezembro de 2026 continuam sendo apagadas em 1º/1/2027 (são só para teste). O card da Hoje e a aba Minhas cartas trocaram a data de abertura em janeiro por "Carta de teste: some em 1º de janeiro" (`ctTeste`, `CT_TS`), sem contagem de dias, e o card não sobe mais para o topo no fim de dezembro. Quem vai escrever em dezembro vê o mesmo aviso antes de começar.
- Aviso no sininho: `n20261222cz`.

## Atualização de 22/12/2026 (Minhas cartas e aviso "Não tem Gmail?"), sem mudança no Firestore

- Minhas cartas (pedido do Roger, a partir de uma prévia; ele pediu um visual mais moderno): cada carta aberta virou um envelope na cor do mês em que foi escrita (`CORES`), com a carta aparecendo; mês sem carta, entre a primeira e a última, fica em tracejado. No alto, um envelope de papel com o lacre mostra quantos dias faltam, e a faixa de correio aéreo se pinta conforme o dia chega; sem carta selada, convida a escrever; carta pronta leva para abrir na Hoje, onde o lacre se rompe.
- A lista não mostra trechos do texto (antes aparecia tudo aberto). A carta abre numa folha, com as datas e os meses anterior e seguinte. Ordem de janeiro a dezembro (antes, da mais nova para a mais antiga).
- Tela de entrada: "Não tem Gmail?" abaixo do botão do Google explica como criar conta Google com o e-mail que a pessoa já tem, com link para a página do Google.
- Novidade `n20261222ct`. Testado no navegador simulado, em seis situações (sem carta, selada, pronta, meio do ano com meses vazios, ano cheio e 31/12), claro e escuro, de 320 a 844 px.

## Atualização de 22/12/2026 (mar de fundição em 3D), sem mudança no Firestore

- Pedido do Roger: nona ilustração em 3D, com página própria. Tanque de 10 x 5 côvados com borda de lírio, duas fileiras de 300 enfeites, parede de um palmo em corte, doze bois de bronze e o pátio do templo em esquema ao fundo.
- A barra enche e esvazia; "Tamanho" mostra diâmetro, altura e o fio de 30 côvados; "Comparar" põe 44 caixas-d'água de mil litros; "De perto" tem quatro lugares, inclusive dentro do tanque vazio. Três peças contam a história: o bronze tomado por Davi (1 Crônicas 18:8), Acaz tira o mar de cima dos bois (2 Reis 16:17) e os caldeus o quebram (2 Reis 25:13).
- Conta conferida: com o côvado de 44,5 cm e parede de 8 cm, um tanque de paredes retas leva cerca de 31 mil litros, menos que os 44 mil de 2.000 batos de 22 litros. O 3D explica e a nota do desenho em 2D também passou a dizer isso.
- Diferença explicada: frutos em 1 Reis 7:24 e figuras de bois em 2 Crônicas 4:3. Marcado como desenho: altura e forma dos bois, pétalas, palmetas, escada, bacias, jarros, forma de barro e lingotes.
- Novidade `n20261222mf`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (túnel de Ezequias em 3D), sem mudança no Firestore

- Pedido do Roger: oitava ilustração em 3D, com página própria. Maquete do monte da Cidade de Davi, transparente e com curvas de nível, com o túnel de 533 m em forma de S (317 m em linha reta no modelo; cerca de 320 m na realidade), a fonte de Giom, o tanque de Siloé, a cidade e o acampamento assírio.
- A barra mostra a obra: duas equipes cavam de cada ponta, se encontram e a água corre. "Cobrir o monte" mostra a cidade por cima. "Por dentro" é uma caminhada com sete paradas (fonte, teto baixo, debaixo do monte, desvios do encontro, teto alto, inscrição e saída), com lamparinas e água.
- Dados fora da Bíblia conferidos na web em 22/12/2026: 533 m, 30 cm de queda, 60 cm de largura, teto de 1,1 a 5 m, até cerca de 50 m de rocha e de 8 a 24 m no encontro (Frumkin e Shimron; Ministério das Relações Exteriores de Israel; BAS). As peças sem versículo dizem que a informação vem da inscrição ou dos estudiosos.
- Marcado como desenho ou aproximação: ponto de encontro, casas, muros, torres, tanque, acampamento, lamparinas e as letras da inscrição (só imitam a escrita antiga).
- Novidade `n20261222tz`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (templo de Salomão em 3D), sem mudança no Firestore

- Pedido do Roger: sétima ilustração em 3D, com página própria. A casa nas medidas de 1 Reis 6 (60 x 20 x 30 côvados por dentro, pórtico de 20 x 10, Santo dos Santos de 20 x 20 x 20), câmaras em três andares apoiadas nos ressaltos da parede (5, 6 e 7 côvados), Jaquim e Boaz com capitéis de lírios, redes e 200 romãs cada, paredes esculpidas com querubins, palmeiras e flores, dez candelabros, mesas, altar do incenso, querubins de 10 côvados e a arca. No pátio: altar de bronze, mar de fundição sobre doze bois, dez fontes com rodas e o muro de três fileiras de pedra e uma de cedro.
- A barra abre a casa em cinco etapas (fechada, sem o telhado, câmaras, interior, só a planta); "Por dentro" tem cinco lugares, do átrio ao Santo dos Santos, com portas que dobram e véu; "Tamanho" mostra as medidas; "Comparar" põe a tenda do tabernáculo ao lado; "A nuvem" mostra 1 Reis 8:10.
- Diferenças do texto explicadas: altura do pórtico em 2 Crônicas 3:4 (120 côvados no hebraico, 20 em outros manuscritos, 9 m na KJA), uma mesa ou dez, altura menor do Santo dos Santos. Marcado como reconstrução: fachada, plataforma, telhado plano, número de salas, lugar exato das colunas, forma dos querubins, rampa do altar e tamanho do pátio.
- `3d/base.js` ganhou `entalhes` (palmeta, roseta, palmeira), `loft` e `une`, que vieram do trono; a página do trono passou a usar a base e foi conferida.
- Novidade `n20261222tp`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (trono de Salomão em 3D), sem mudança no Firestore

- Pedido do Roger: sexta ilustração em 3D, com página própria. Seis degraus, 12 leões nos degraus e 2 junto aos braços, encosto redondo no alto, estrado de ouro (2 Crônicas 9:18) e a sala revestida de cedro (1 Reis 7:7).
- A barra mostra o trono só de marfim e o ouro subindo dos degraus ao encosto; "Com o rei" põe Salomão sentado e gente na sala; "Por dentro" tem três lugares: ao pé dos degraus, no meio da escada e no lugar do rei.
- O texto não dá nenhuma medida: tamanho, enfeites, forma e posição dos leões, colunas, piso, almofada e roupas estão marcados como desenho. A leitura da Septuaginta (cabeças de bezerro atrás do trono) está citada no encosto.
- Novidade `n20261222ts`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (acampamento das tribos em 3D), sem mudança no Firestore

- Pedido do Roger: quinta ilustração em 3D, com página própria. O tabernáculo no tamanho real, no centro; Moisés e Arão a leste, coatitas ao sul, gersonitas a oeste e meraritas ao norte (Números 3); as 12 tribos de Números 2, com uma tenda para cada 500 homens contados (1.207 tendas) e a bandeira de cada grupo.
- A barra muda a hora do dia (manhã, fim da tarde, anoitecer e noite), e a nuvem vira fogo (Números 9:15-16). "Marchar" desmonta o acampamento e põe os grupos na ordem de Números 10:14-28; "Por dentro" tem quatro lugares para olhar.
- Marcado como reconstrução: forma, tamanho e distâncias do acampamento, lugar de cada tribo dentro do lado, cores, bandeiras e forma da nuvem.
- `3d/base.js`: `perto` (alcance da câmera) e `pr` (nome com prioridade). Corrigido antes de publicar: erro ao voltar a barra para a manhã.
- Novidade `n20261222ac`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (candelabro em 3D), sem mudança no Firestore

- Pedido do Roger: quarta ilustração em 3D, com página própria. Pé, haste, seis braços, 22 copos em forma de amêndoa, botões, flores e sete lâmpadas que acendem pela barra e iluminam a sala.
- "Braços retos" troca a forma dos braços, que o texto não define; "Comparar" põe uma silhueta de 1,70 m; copos, botões e flores ficam em laranja quando escolhidos. Também: azeite, tenazes e apagadores, um cubo com o ouro de um talento e o lugar na tenda, em frente da mesa.
- Marcado como reconstrução: altura (1,45 m), forma do pé e dos braços, formato das lâmpadas e dos utensílios. As duas leituras do versículo 33 (enfeite por braço ou por copo) estão explicadas.
- Novidade `n20261222cd`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (arca da aliança em 3D), sem mudança no Firestore

- Pedido do Roger: terceira ilustração em 3D, com página própria. Arca nas medidas de Êxodo 25:10, borda, anéis, varas, tampa com os dois querubins, parede em corte (ouro, acácia, ouro), tábuas, vaso de maná e vara de Arão.
- "Carregar" mostra a arca coberta com o pano azul e levada nos ombros (Números 4:5-6 e 7:9); "Comparar" põe uma silhueta de 1,70 m; "No santuário" mostra a sala de 10 x 10 x 10 côvados.
- Marcado como reconstrução: forma dos querubins, espessuras, comprimento e lado das varas, enfeite da borda, tamanho das tábuas, número de carregadores. A diferença entre Hebreus 9:4 e 1 Reis 8:9 está explicada.
- As páginas em 3D agora podem citar versículos de mais de um livro, também na KJA.
- Novidade `n20261222aa`. Testado como as anteriores, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (arca de Noé em 3D), sem mudança no Firestore

- Pedido do Roger: segunda ilustração em 3D. A arca nas medidas de Gênesis 6:15 (133,5 x 22,3 x 13,4 m), com porta que vira rampa, abertura de um côvado debaixo do teto, três andares com divisões, 24 tipos de animais, mantimentos e a família de Noé.
- A barra "Abrir a arca" tira a lateral, o teto e os andares; "Por dentro" deixa andar pelos corredores e mudar de andar; "Subir as águas" fecha a porta e faz a arca flutuar; "Comparar" mostra um campo de futebol e um ônibus em tamanho real; "Tamanho" mostra as três medidas.
- Bíblia Livre e KJA: na KJA, "janela" vira teto e "aposentos" vira caniços, e a explicação avisa. O que o texto não diz (forma do casco, porta, divisão dos andares, distribuição dos animais, nível da água) está marcado como reconstrução.
- Base comum para as próximas ilustrações em 3D: `3d/base.css`, `3d/base.js` e `3d/bichos.js`; `tools/publicar.sh` carimba a versão delas.
- Novidade `n20261222an`; o passo a passo cita as duas ilustrações em 3D. Testado em 390, 320, celular deitado e computador, claro e escuro, nas duas traduções, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 22/12/2026 (tabernáculo em 3D), sem mudança no Firestore

- Pedido do Roger, depois de aprovar um teste fora do app: a ilustração "O tabernáculo e o átrio" ganhou o botão "Ver em 3D". A pessoa gira com o dedo, aproxima, tira as quatro coberturas, entra na tenda, abre as cortinas até a arca e toca em 10 peças para ver medida, versículo e o que é reconstrução.
- Funciona na Bíblia Livre e na KJA (medidas e crédito dela), nos temas claro e escuro. O 3D só é baixado quando a pessoa toca no botão (cerca de 170 KB).
- Celular sem suporte a 3D continua com o desenho; sem internet aparece "Tentar de novo"; celular lento baixa a qualidade sozinho.
- Arquivos novos em `3d/` e `tools/3d/`. Novidade `n20261222td`; o passo a passo cita o 3D. Testado em 390, 320, celular deitado e computador, no navegador simulado; falta conferir em aparelho de verdade.

## Atualização de 21/12/2026 (Bíblia ilustrada revisada), sem mudança no Firestore

- Pedido do Roger: verificar cada ilustração, corrigir erros e melhorar as que pudessem melhorar. As 77 foram conferidas (versículos, citações, números, nomes nas duas traduções, temas claro e escuro); 75 ganharam desenho novo.
- Mapas (13) com litoral real do Natural Earth, em domínio público, no lugar dos contornos feitos à mão. Texto com contorno, para não ser cortado por linhas.
- Botão Ampliar: abre o desenho em tela cheia, deitado quando o celular está em pé.
- Erros corrigidos nos desenhos: a fuga para o Egito passava por cima do mar; "Sinai" escrito do lado do Egito; túmulo com cruz no voto de nazireu (Números 6); peitoral do sumo sacerdote desenhado como retângulo (o texto diz quadrado); amigos do paralítico flutuando acima do teto; faltavam os pais de Moisés em Hebreus 11; nomes riscados por linhas em reino dividido, províncias, exílio e cartas de Paulo.
- Erros corrigidos nos textos: Judá "com a maior área"; Benjamim nascido "na volta para Canaã"; Ogue "um dos últimos gigantes"; queda da idade "a cada geração"; Siquém a Hebrom 80 km (são 75); 3.800 km de Jonas ditos "por mar" (são em linha reta); três citações entre aspas que não estavam iguais ao texto; soma dos juízes sem dizer que incluía Abimeleque.
- Tabela "Em medidas de hoje" muda de título conforme o tipo; o rodapé não diz mais que todo desenho está em escala.
- Novidade `n20261221il`. Testado com as 77 abertas em 390 claro e escuro, 320 e celular deitado, na Bíblia Livre e na KJA.

## Correção de 21/12/2026 (1 Timóteo 3:15), sem mudança no Firestore

- Pedido do Roger: na Bíblia Livre, "seu eu demorar" virou "se eu demorar". Total de versículos corrigidos: 574 (a novidade `n20261221dg` foi atualizada). `BOOK_CACHE` virou `cig-livros-v4`.

## Atualização de 21/12/2026 (níveis), sem mudança no Firestore

- Pedido do Roger, aprovado por prévia: bordas de metal nos ícones dos níveis, bronze (1 a 4), prata (5 a 8) e ouro (9 a 12, como já era). Vale em todo lugar que usa `lvIcon`. A chama do Luz do mundo foi afastada da borda.
- Escala de XP mais regular: Luz do mundo 2.000 para 1.950, Atalaia 3.000 para 2.750, Mensageiro 4.200 para 3.600, Embaixador 5.000 para 4.550, Bom soldado 5.800 para 5.600 e Coluna da fé 6.700 para 6.750. Os outros não mudaram. Só o plano completo (cerca de 6.900 XP) continua chegando ao nível 11.
- Lista de níveis: abre no nível da pessoa, título e botão Fechar sempre à vista, e tocar num nível mostra o versículo e de onde vem o nome (`LVV`, `lvVer`), na tradução escolhida.
- Novidade `n20261221nv`. Testado em 390 e 320 px, claro e escuro, Bíblia Livre e KJA.

## Correção de 21/12/2026 (erros de digitação da Bíblia Livre), sem mudança no Firestore

- Pedido do Roger: corrigir os erros de digitação que vêm do próprio arquivo da Bíblia Livre. 573 versículos corrigidos, achados com dicionário, comparação de contexto e concordância: letras trocadas, palavras repetidas, coladas ou cortadas, gênero e número ("das mão", "todas os"), "a o SENHOR" em 1 Crônicas e colchetes separados da palavra. Regências antigas e escolhas de tradução ficaram como estavam.
- Trechos que faltavam no arquivo, completados pelo sentido: Dt 5:14, Js 6:13, 2Sm 16:2, 1Rs 12:32 e 2Cr 28:9 (final cortado) e 1Jo 5:14 ("temos"). Gn 49:11 "veio" virou "vinho" e Jz 21:14 "escravo vivas" virou "guardado vivas".
- `BOOK_CACHE` virou `cig-livros-v3`; citações de `ILUS` e `VERSES` acertadas; crédito da tradução avisa das correções (a licença CC BY pede). Novidade `n20261221dg`.

## Revisão geral de 21/12/2026 (teste do app inteiro), sem mudança no Firestore

Pedido do Roger: testar tudo, corrigir e contar o que estava defeituoso. Novidade `n20261221rv`.

- Backup (grave): se a nuvem não respondesse na hora de entrar com o Google, o app tratava como "sem backup" e gravava um vazio por cima do bom. Agora `clRestore` devolve `'erro'`, a marca `cig-cl-pend` bloqueia `clPush` e `clConfere` tenta de novo sozinho. Backup que não abre só é trocado se a pessoa escolher.
- @ que sumiu do servidor: `uhGarante` não recriava `usuarios/{@}`; a pessoa não conseguia comentar e outra podia pegar o nome. Sem internet, o @ não é mais apagado do perfil.
- Plano ajustado: trocar a tradução durante a leitura perdia os capítulos do dia; a retrospectiva e o relatório do painel mostravam 0 dias (contavam pelo calendário do plano). Novos `S.aj.log` e `S.aj.nt`.
- Desmarcar a leitura de hoje não tirava o dia da sequência, como o aviso promete (`diaDesfaz`).
- Quem reinstalava em 2027 e restaurava o backup do plano normal recebia "Seu plano foi ajustado".
- Atualização automática recarregava o app no meio da leitura, do sermão ou do modo pregação.
- Textos da Bíblia: 1.180 versículos da Bíblia Livre e 75 da KJA com palavras coladas, espaços sobrando ou hífen perdido (só espaços e hifens mudaram). `BOOK_CACHE` virou `cig-livros-v2` e o cache antigo é apagado.
- Bíblia ilustrada: citações da Bíblia Livre mostravam colchetes crus. Card do Jejum citava Mt 6:18 fora do texto da Bíblia Livre.
- Grifo em versículo que só existe na outra tradução (ex.: Jz 5:32) abria "undefined". Versículo de vida escolhido na KJA era guardado como Bíblia Livre.
- Versículo do dia ficava parado em dezembro. Sininho listava todas as novidades antigas (não seguia os 10 dias nem o corte de 30/12).
- Comentários do vídeo anterior podiam aparecer ao abrir outro vídeo depressa. Busca em Minhas anotações quebrava textos com "&".
- Topo de Minha retrospectiva contava dias que ainda não chegaram. Depois do fim do plano (2028) a saudação ainda cobrava leitura.
- Visual: barra vazia no cartão do nível e rolagem lateral de 4 px em Minhas anotações.
- Textos do pedido de nova avaliação citavam o Roger; agora citam o Suporte. Privacidade e dados reescrita (e-mail, foto, gênero e @ no painel, pedidos de oração, notificações de curtida e resposta, moderação).
- Testes no navegador com Firebase simulado e relógio simulado: 24 telas e 14 folhas (390 claro/escuro e 320), cadastro, leitura, vidas, virada do ano, três anos completos (leitor perfeito, quem entra em junho, quem falta), três contas ao mesmo tempo (comentários, oração, suporte, moderação, painel), 77 ilustrações nas duas traduções, uso sem internet e 3.600 toques ao acaso. As regras do Firestore foram conferidas num interpretador próprio, não no emulador oficial.

## Atualização de 21/12/2026 (caixa de mensagens e pesquisa), sem mudança no Firestore

- Pedido do Roger, aprovado por prévia. Caixa de mensagens do painel: cartões compactos que abrem ao tocar, com foto ou inicial, tipo e horário; filtro por tipo e "Sem resposta" (em Lidas); etiqueta Respondida; Responder, Lida e Arquivar juntos; Atualizar virou ícone no título e "Voltar ao painel" saiu (a seta já faz isso). O aviso da resposta cita "Fale com o suporte" (antes, "Enviar sugestão").
- Pesquisar na Bíblia continua neutra, sem cores ou ícones nos temas: botão Buscar dentro do campo, "Palavra inteira" na mesma linha da tradução; mudar o testamento ou "Palavra inteira" refaz a pesquisa; apagar o texto volta aos temas. Novidade `n20261221bu`.
- Meus livros: prévia de visual novo mostrada no mesmo dia; o Roger decidiu não publicar. A tela continua como estava.
- Testado no navegador em 390 e 320 px, temas claro e escuro, com Firebase simulado.

## Atualização de 21/12/2026 (mensagem vista), sem mudança no Firestore

- Pedido do Roger: quem conta como está o pedido de oração vê "Mensagem vista" em Meus pedidos e recebe um aviso no sininho depois que o admin marca a situação como vista ou faz outra ação no pedido. Uma atualização da situação zera a marca. Novidade `n20261221vi`.

## Atualização de 21/12/2026 (situação do pedido de oração), COM mudança no Firestore

- Pedido do Roger: quem enviou um pedido de oração pode contar como ele está, em Meus pedidos: Recebi a bênção, O problema cessou, Está melhorando ou Continuem orando, com mensagem opcional de até 500 caracteres. Pode atualizar quando quiser; a nova substitui a anterior. O anônimo continua anônimo.
- No painel: situação dentro do pedido, aba Situação, contagem no sininho e botão Marcar situação como vista.
- Regras: quem enviou pode mudar só `sit`, `sitTx` e `sitAt`; o admin ganhou `sitVi`. As regras não foram testadas em emulador (bloqueado no ambiente). Testado no navegador como usuário e admin, nos temas claro e escuro. Novidade `n20261221st`.

## Correção e atualização de 21/12/2026 (virada para 2027 e XP), sem mudança no Firestore

- Falha corrigida: com o app aberto na memória, o dia não mudava e a leitura ficava com a data de ontem (em 1º/1 seria apagada na abertura seguinte). Agora `viraDia` recarrega o app no dia novo.
- Falha corrigida: backup de dezembro restaurado em janeiro trazia de volta as leituras de teste e, na abertura seguinte, apagava também as de janeiro. Agora `viraAno` aplica a virada na restauração.
- Pedido do Roger: o XP também zera em 1º/1 para todos (`S.xp0`). Os dados de dezembro continuam guardados. Textos do aviso de teste, da mensagem de 1º/1 e do sininho atualizados. Novidade `n20261221xp`.
- Testado com relógio simulado: 47 verificações da virada e 51 de vidas e pedidos de oração.

## Atualização de 21/12/2026 (recuperação dividida das vidas), sem mudança no Firestore

- Ideia do Roger: quem usa 2 ou 3 vidas não precisa mais ler tudo no mesmo dia. Com 2 leituras no dia da volta a sequência está salva e as vidas são descontadas; o resto do atraso é lido no mesmo dia ou dividido, 2 leituras por dia, até ficar em dia. Card "Recuperação: dia X de Y" na Hoje, com botão para adiantar.
- Regras aprovadas pelo Roger: um dia com só 1 leitura é tolerado uma vez, na segunda a sequência recomeça do dia da volta; dia sem ler no meio usa outra vida, se houver; a virada do mês não interrompe. O que foi lido sempre conta no plano e no XP.
- Testado no navegador com troca de dias simulada (plano normal e ajustado). Novidade `n20261221rc`.

## Correção de 21/12/2026 (exclusão do pedido de oração por quem enviou), COM mudança no Firestore

- Pedido do Roger: quando quem enviou exclui o pedido, ele sai só da conta da pessoa e continua no painel. A primeira versão apagava também no servidor. O app avisa isso na confirmação. As regras voltaram a permitir exclusão em `oracoes` só para o admin; continuam o status `lido` e a leitura de pedido já apagado.

## Atualização de 21/12/2026 (vidas por mês e pedidos de oração), COM mudança no Firestore

- Vidas, pedido do Roger: 3 por mês, renovadas na virada do mês, sem acumular. Dá para usar 1, 2 ou 3 de uma vez, conforme os dias seguidos sem ler. Continua valendo ler no mesmo dia as leituras perdidas e a de hoje, e o desconto só acontece ao concluir. Saiu a recuperação de 1 vida a cada 30 dias seguidos. Na atualização, todos ficam com 3 em dezembro. Passo a passo (`TOUR`) atualizado.
- Pedidos de oração, pedido do Roger: aba Oração no sininho do admin, com contador; botão Excluir no painel e no sininho; botão Marcar como lido e aba Lidos; quem enviou é avisado quando o pedido é lido e, depois de lido ou orado, pode excluir em Meus pedidos (sai do perfil e do servidor). Meus pedidos passou a listar todos (antes, 20).
- Regras: `oracoes` aceita `status: 'lido'`, exclusão por quem enviou depois de lido e leitura de pedido já apagado. Sem as regras novas, Marcar como lido falha com aviso e a exclusão por quem enviou oferece tirar só do perfil.
- Testes: 40 verificações no navegador, com Firebase simulado. As regras não foram executadas em emulador. Novidades `n20261221vd` e `n20261221po`.

## Correção de 21/12/2026 (gênero e @ cobrados ao abrir o app), sem mudança no Firestore

- Relato do Roger: uma usuária sem gênero e sem @ usava o app normalmente; a janela só apareceu depois de fechar e abrir o app de novo. Causas: `uhGarante` rodava uma única vez, 2,5 s depois do login, e desistia sem tentar de novo se outra janela estivesse aberta (saudação do dia, backup, anúncio, passo a passo); `genGarante` esperava o @ existir e desistia depois de 20 tentativas (cerca de 2 min); e nada era conferido quando o app voltava do segundo plano (no iPhone o app costuma continuar aberto na memória, por isso só "fechar de verdade" resolvia).
- Correção: uma rotina só, `perfilGarante` (`pgBloq`, `pgDepois`, `pgModo`, `pgPede`). `greet()` pede o que falta antes da saudação do dia (`greet2` só vem depois de salvar). Se outra janela ou folha estiver aberta, tenta de novo a cada 2,5 s, sem limite; roda também ao voltar para o app (`visibilitychange`) e a cada 45 s. Faltando os dois, pede gênero e @ numa janela só (modo `perfil` de `askName`, título "Complete seu perfil"). O anúncio espera o perfil estar completo. `uhGarante` agora só confere se o @ salvo pertence à conta (devolve 'ok', 'sem' ou 'off'). Sem internet, o @ não pode ser registrado: a janela volta quando a conexão voltar. Novidade `n20261221pg`.

## Ajuste de 21/12/2026 (Minhas anotações por livro), sem mudança no Firestore

- Pedido do Roger: as anotações passaram a ser divididas por livro da Bíblia, e não por mês, na ordem da Bíblia (Gênesis primeiro). O dia do plano que pega dois livros (ex.: "Gênesis 49–50 · Êxodo 1–2") fica no livro em que a leitura começa (`PLAN[i][0][0]`), sem repetir. Cada divisão mostra o nome do livro e a contagem (`.ax-m`, `id="ax-b<livro>"`, `scroll-margin-top` para não ficar sob a barra fixa). Com 4 livros ou mais, uma fileira rolável de atalhos (`.ax-ch`, `data-axb`) leva direto a cada livro. A busca filtra e os atalhos seguem o resultado. Novidade `n20261221an` atualizada.

## Atualização de 21/12/2026 (Minhas anotações), sem mudança no Firestore

- Pedido do Roger: a tela Minhas anotações (`#v-notas`, `rNotas`) deixou de mostrar as anotações dos sermões, que já ficam no Púlpito. Saíram os filtros Todas, Leituras e Sermões (`#nt-f`, `ntF`). O texto do atalho no menu passou a dizer "nas leituras do plano".
- Visual novo: frase curta abaixo do título (`.ax-in`), busca com ícone de lupa e borda laranja ao digitar (`.ax-sb`), contador, divisões por mês ("Fevereiro de 2027", `.ax-m`), mais recentes primeiro, e card `.ax-it` com a data em destaque (dia e mês abreviado, `.ax-dt`), "Dia N de 365", o trecho do plano, até 3 linhas da anotação em Literata e seta. Tela vazia com ícone, explicação e botão "Ir para a leitura de hoje" (`.ax-vz`, `#ax-go`); a busca some quando não há anotação.
- Correção junto: no iPhone o card antigo, um `<button>` com parágrafo `-webkit-box`, punha rótulo, título e texto lado a lado. O card novo é um `div` com `role="button"` (abre com toque, Enter ou espaço).
- As regras `.nt-it` continuam no CSS porque as notificações do sininho (`ntHtml`) usam a mesma classe. Novidade `n20261221an`.

## Correção de 20/12/2026 (janela de gênero sem as opções), sem mudança no Firestore

- Um usuário ficou preso na janela "Complete seu perfil": ela pedia o gênero, mas as opções não apareciam, e Salvar só reabria a janela. Causa: `modal()` esconde `#m-names` quando o título não está na lista de títulos de cadastro, e "Complete seu perfil" (usado por `genGarante`) não estava. Correção: título incluído na expressão de `modal()`; no modo `genero`, `askName` põe a classe `.so-g` em `#m-names`, que mostra só o gênero (os outros campos já vêm preenchidos e ficam ocultos, com `!important` porque os rótulos têm `display:block` no próprio HTML). Novidade `n20261220gn`.

## Atualização de 20/12/2026 (botão da ilustração dentro da leitura), sem mudança no Firestore

- Pedido do Roger, para deixar claro que é para tocar: o `il-link` virou o card `.il2` (`ilLink`), com miniatura do desenho, borda, brilho e etiqueta na cor do tipo (`ilTp`: "Bíblia ilustrada · <tipo>"), título, texto "Toque para ver. Conta nas suas ilustrações vistas." na leitura do plano (na leitura livre, "Toque para ver a ilustração"), seta num círculo que pulsa e um reflexo que passa a cada poucos segundos (sem animação com "reduzir movimento"). Depois de vista no plano, a seta vira um ✓ verde e o texto "Você já viu esta ilustração" (`ilVista` atualiza o botão na hora). Novidade `n20261220ib`.

## Atualização de 20/12/2026 (ilustrações vistas no plano de leitura), sem mudança no Firestore

- Pedido do Roger: o contador da Bíblia ilustrada, a marquinha de vista nos cards e o filtro "Não vistas" passaram a contar só as ilustrações abertas pelo botão `il-link` da leitura do plano (`ilLink(b,c,vis)` grava `data-ilp`; `openIl(id,pl)` só chama `ilVista` com `pl`). A leitura livre e a lista não contam. Texto "N de 77 ilustrações vistas no plano de leitura", com explicação curta (`.ilp-s`). As vistas antigas, contadas pela lista, foram zeradas uma vez (`S.ilv2`), e o `reset27` zera `S.ilv` e `S.ilDest` em 1º/1/2027. Novidade `n20261220iv`.

## Ajuste de 20/12/2026 (card do pedido de oração), sem mudança no Firestore

- Pedido do Roger, para não somar três cores cheias seguidas na Hoje (verde das Recomendações, amarelo do versículo e roxo da oração): o card `#h-po` passou a ter fundo de card comum (`var(--card)`) com brilho roxo no canto, borda levemente roxa, rótulo roxo, ícone das mãos em quadro roxo com dourado e botão "Fazer pedido" roxo. Também saiu de baixo do versículo do dia e foi para depois do "Meu 2027", antes da Carta para mim. A folha `#po-sh` continua toda roxa.

## Ajuste de 20/12/2026 (cores dos temas de oração), sem mudança no Firestore

- Pedido do Roger: Saúde passou a ser vermelho (`#ef4444`) e Salvação de alguém passou a ser verde (`#22c55e`), em `PO_T`.

## Ajuste de 20/12/2026 (tema Saúde no pedido de oração), sem mudança no Firestore

- Pedido do Roger: o tema "Cura" passou a se chamar "Saúde". Só o nome mudou; a chave continua `cura` em `PO_T` e nas regras de `oracoes`, então pedidos antigos aparecem como Saúde.

## Correção de 20/12/2026 (destaque da Bíblia ilustrada), sem mudança no Firestore

- Relato do Roger: o "Em destaque hoje" trocava a cada ilustração aberta, porque era sorteado entre as não vistas a cada vez que a tela era desenhada. Agora a escolha do dia fica guardada em `S.ilDest` `{d, id}` (aparelho e backup) e só muda no dia seguinte. Nos dias com ilustração na leitura, continua aparecendo a da leitura de hoje.

## Atualização de 20/12/2026 (gênero no perfil e pedido de oração), COM mudança no Firestore

- Pedido do Roger. Gênero obrigatório (`GN_N`, `gnSet`, `gnGet`, botões `.gn` com `data-gn` M/F): no cadastro (`#m-gn` em `askName`, que agora exige o gênero em qualquer modo), no Perfil (`#pf-gn`, seção renomeada "Nome, gênero e usuário") e para quem já tem conta (`genGarante`: abre `askName(…,'genero')` "Complete seu perfil" depois do login ou 9 s após abrir; não roda para o admin). Fica em `S.prof.genero`, em `DOCS.perfil` e vai para `members.genero` (`pushMem`, nível `memV5`, que volta para `memV4` se as regras ainda não aceitarem). Painel: quadro "Homens e mulheres" (`#ad-gn`, `GN_IC`) com contagem, porcentagem, barra e "ainda não informaram"; linha Gênero na folha da pessoa.
- Pedido de oração: card roxo na Hoje (`#h-po`, `rPoH`, abaixo do versículo do dia) abre a folha `#po-sh` (`poAbre`): 8 temas com cor e ícone (`PO_T`, `PO_IC`: Cura, Libertação, Família, Área financeira, Vida espiritual, Trabalho e estudos, Salvação de alguém, Outros com campo de até 40 caracteres), texto de 5 a 1.000, chave "Enviar de forma anônima" (`PO.anon`), consentimento na primeira vez (`S.poCons`), limite de 3 por dia no aparelho (`PO_LIM`). Grava em `oracoes/{id}` `{temas, outro, texto, anon, at, status:'novo'}` e, só com nome, `{uid, nome, apelido, user}`. O anônimo não guarda nada de quem enviou. Tela de enviado com Fp 4:6 (Bíblia Livre). Histórico "Meus pedidos" em `S.po` (aparelho e backup); `poSync` lê cada pedido pelo id e mostra Enviado, Em oração, Recebido ou "Alguém orou por você", com aviso no sininho (`avAdd('po-<id>')`). A pedido do Roger, sem frase de orientação para situações de risco no formulário.
- Painel: botão "Pedidos de oração" com contador de novos (`#ad-po`, `poBadgeLoad`) e tela `#v-adpo` (`loadPo`, `rApo`): quadros Novos, Orados, Anônimos, contagem por tema, abas Novos, Orando, Quarta e Arquivados; botões "Orei por este pedido" (`orei`, `oreiAt`), "Quarta" (`quarta`) e Arquivar/Desarquivar (`arqAt`); "Copiar lista para a oração de quarta (sem nomes)". Arquivados há mais de 90 dias são apagados ao abrir a caixa (`poLimpa`).
- Regras novas em `tools/firestore.rules`: `members` aceita `genero` ('M'|'F'); coleção `oracoes` (get para o admin, para o dono ou para pedido anônimo pelo id; list, update e delete só o admin; create validado, bloqueado não envia). Novidades `n20261220gn` e `n20261220po`.

## Atualização de 20/12/2026 (Objetivos e Bíblia ilustrada com visual novo), sem mudança no Firestore

- Pedido do Roger, a partir das sugestões (sem prévia, a pedido dele). Objetivos (`#v-obj`, `rObj`): topo `#og-hd` com anel de progresso (`ogRing`), frase por andamento (`ogMsg`) e contagem; botão `#og-new` abre o editor `#og` (`ogAbre`, `ogDrawEd`) com sugestões (`OG_SUG`, só ao criar e sem repetir as que já existem), área (`OG_CAT`, `OG_IC`: Espiritual, Família, Ministério, Estudos, Trabalho, Finanças, Saúde, Outro), prazo por mês (`pz`, 0 = sem prazo; em 2027 mostra "Prazo passou") e versículo de apoio pelo mesmo seletor do versículo de vida (`lpOpen` com `LP.goal`; `v:{b,c,n,t,tr}`). Card `.og-c` (`ogCard`) com faixa e etiqueta na cor da área, círculo para marcar alcançado (`ogSet`, grava `at` com a data e anima `.pop`), menu dos três pontinhos `#ogm` (`ogMenu`: Editar, Marcar como alcançado, Não alcançado, Voltar para em andamento, Excluir). Lista em grupos Em andamento, Alcançados e Não alcançados; alcançado fica dourado com "Alcançado em dd/mm". Campos novos só dentro de `S.goals` (aparelho e backup); objetivos antigos sem `cat` aparecem como Espiritual. XP e contagens iguais (`st==='y'`). Formulário antigo `#f-o` removido.
- Bíblia ilustrada (`#v-ilus`, `rIlus`): tipo por ilustração (`IL_T`, `IL_TP`: Medidas laranja, Mapa azul, Linha do tempo verde, Pessoas e números roxo, Culto e símbolos dourado), card `.ilc` maior com fundo em degradê da cor, etiqueta do tipo e marca de vista; destaque `.ilh` no topo (`ilHoje`: ilustração dos capítulos de hoje, inclusive no plano ajustado; senão "Em destaque hoje", em rodízio diário entre as não vistas); progresso "N de 77 ilustrações vistas" (`S.ilv`, gravado em `openIl` por `ilVista`, vai no backup); filtros `#il-fl` (`ilF`: Todas, os 5 tipos e Não vistas); seções da Bíblia (`IL_SEC`) em fileiras que deslizam (`.ils-r`). A folha `#il-sh` usa a cor do tipo no cabeçalho, na referência e no fundo do desenho, e mostra o tipo ao lado de "Bíblia ilustrada". `rIlus` roda ao abrir a tela. Ilustração nova precisa ganhar o seu tipo em `IL_T` (sem ele, cai em Medidas). Novidades `n20261220ob` e `n20261220il`.

## Atualização de 20/12/2026 (painel de usuários renovado), sem mudança no Firestore

- Pedido do Roger, a partir das sugestões: quadros de resumo (`#ad-k`: pessoas, ativas hoje, 7 dias, média do mês), barras de conta Google e versão (`#ad-bars`), relatório do mês em 3 quadros (`#ad-g`), bloco "Precisam de atenção" (3 dias ou mais sem abrir, `#ad-att`), busca por nome, apelido ou @ (`#ad-q`), ordenação (`#ad-o`: último acesso, XP, sequência, nome), filtros com contagem (`#ad-f`, `ADM_F`: todos, ativos hoje, afastados 7+ dias, sem conta Google, desatualizado, com moderação), lista `.au` com foto (`avatares`, cache `PVS.av`), medalha do nível, sequência e bolinha de atividade (verde hoje, amarela 1 a 6 dias, cinza 7+), e detalhes na folha `#adp-sh` (`rAdp`) com abas Resumo, Mês, Conta (UID, remover registro) e Moderação. Estado em `ADM`, `admQ`, `admF`, `admO`, `admP`, `admTab`; `loadAdm` busca e `rAdm` desenha. Só leitura de dados que o painel já recebia. Sem novidade no sininho (só o admin vê).

## Atualização de 20/12/2026 (preferências na conta), sem mudança no Firestore

- Pedido do Roger: velocidade da voz (`ouR`), "Não mostrar de novo" do aviso do silencioso (`ouSil`) e letra do modo pregação (`prgFs`) passam a ficar em `S.prefs` (vai no backup Google), além do aparelho. Funções `prefGet` (lê `S.prefs`, senão o aparelho, e migra), `prefSet` e `prefSync` (chamada em `render`, também depois de restaurar). Tema e tamanho da letra da leitura já estavam na conta (`S.prof.tema`, `S.prof.fs`). A voz do narrador continua só no aparelho. A música instrumental não guarda escolha (a pessoa escolhe a cada vez). Novidade `n20261220pf`.

## Atualização de 20/12/2026 (assistido e lembrete no backup), sem mudança no Firestore

- Relato do Roger: depois de remover o app da tela inicial e instalar de novo, o vídeo da Palavra da semana voltou aberto e o cartão do lembrete voltou na Hoje. Causa: essas marcas ficavam só no aparelho (`cig-pv-`, `cig-rc-`, `cig-cal`), e no iPhone remover o app apaga o armazenamento dele. Agora `pvVisto` também olha `S.pv`; recomendações assistidas vão para `S.rcVis` (`rcVisto`); lembrete criado ou dispensado vai para `S.cal` (`calVisto`, `calFeito`, `calCard`, chamado em `render`), com migração de quem já tinha `cig-cal`. Tudo dentro de `S`, que vai inteiro no backup Google (`backups/{uid}`), sem campos novos nas regras. Novidade `n20261220bk`.

## Atualização de 20/12/2026 (cartão Seu nível), sem mudança no Firestore

- Pedido do Roger, a partir de prévia aprovada: cartão `#c-lvl` (`rLvl`) com brilho na cor do nível (`--lc`; nos níveis 9 a 12 a barra puxa para o dourado, `--lc2`), medalha de 84 px com brilho, etiqueta "Nível N de 12", barra com o XP atual, o XP do próximo nível e a medalha dele, vidas numa faixa compacta (`.cq-hero .cq-vd`, mesmo `#c-vd`) e dois botões lado a lado: "Meu XP" (`#c-xpb`, abre a lista "Como ganhei meu XP", `.cq-xp` com o resumo escondido) e "Todos os níveis" (`data-lvls`). Classes `.lv2-*`. Novidade `n20261220sn`.

## Atualização de 20/12/2026 (níveis com visual novo), sem mudança no Firestore

- Pedido do Roger, a partir de uma prévia aprovada: medalhas dos 12 níveis redesenhadas (`LVG`, `LVS` agora `[cor, função do símbolo]`, `lvIcon` com ids próprios por desenho, `lvMix`). Formato por etapa: redonda (1 a 4), escudo (5 a 8), borda dourada (9 a 12); degradê da cor e brilho no topo. Símbolos novos: pegadas com cinco dedos, pé esquerdo e direito (Discípulo), jarro e bacia (Servo fiel), lamparina maior (Luz do mundo), coroa de louros com estrela (Coroa da vida); os demais redesenhados no mesmo padrão. Lista "Ver todos os níveis" com cards neutros (`.lvr`), ✓ nos alcançados, etiqueta "Seu nível" e "faltam N XP" nos próximos. Nomes, cores e XP iguais. Novidade `n20261220nv`.

## Atualização de 20/12/2026 (ícone novo), sem mudança no Firestore

- Pedido do Roger: logo no Modelo 2 ("Com brilho"), escolhido entre três propostas. Mantém os círculos amarelo e claro; sem o texto "Connect in God" dentro do ícone; "CG" centralizado, com um recorte no C onde o G passa; degradê laranja no fundo e no amarelo; círculo amarelo menor, sem tocar no G. `icon.png` (512) e `icon-192.png` agora são quadrados cheios, sem cantos transparentes (o iPhone pintava os cantos de preto); `thumb.png` refeito. Trocado também nas quatro cópias em SVG: abertura (`#in-lg`), tela de entrada (`.gt-brand`), cabeçalho (`.logo`) e `MARK_SVG` (rodapé das imagens para compartilhar). Links do ícone com `?v=2` para furar o cache. Gerador em `tools/logo/gen.py`. Novidade `n20261220lg`.

## Atualização de 20/12/2026 (cor do mês só nas imagens e na retrospectiva), sem mudança no Firestore

- Pedido do Roger: a interface não muda mais de cor a cada mês; fica no laranja da marca. A cor do mês fica nas imagens para compartilhar (versículos na cor do mês atual; retrospectiva na cor do mês retratado) e na tela Minha retrospectiva (borda, anel, etiqueta, folha e botão de cada mês na sua cor). Maio passou de verde-azulado para vinho (`#9c3d62`).

## Atualização de 20/12/2026 (Minha retrospectiva 2027 no Perfil), sem mudança no Firestore

- Pedido do Roger: botão "Minha retrospectiva 2027" no Perfil, com tela dos 12 meses (resumo do ano com anel, mês atual "Em andamento", meses passados "Salva", futuros bloqueados) e folha de cada mês com os números e o botão de criar a imagem. Ao terminar o mês, uma cópia fica em `S.retro` (aparelho e backup) e não muda mais. O aviso da tela Hoje no começo do mês abre essa tela.

## Atualização de 20/12/2026 (imagem da retrospectiva), sem mudança no Firestore

- Pedido do Roger: imagem da retrospectiva no visual novo (degradê, foto e apelido, círculo menor), anel com a porcentagem de dias lidos, quadros arredondados de vidro com ícones, números zerados escondidos, "3 · 36 h" nos jejuns e dois números novos: XP no mês e livros da Bíblia concluídos. Os quadros se ajustam a 2 ou 3 colunas e ficam centralizados.

## Atualização de 20/12/2026 (cards de versículo com foto e nome), sem mudança no Firestore

- Pedido do Roger: cards do versículo do dia, do versículo de vida e dos versículos da leitura com a foto de perfil (ou a inicial) e o apelido no topo, de forma automática, mais uma linha com o tipo ("Versículo do dia · 20 de dezembro", "Meu versículo de vida", "Um versículo da minha leitura"). Fundo em degradê a partir da cor do mês, círculo amarelo menor (o texto não passa mais sobre ele), texto distribuído entre o topo e o logo, letra maior em versículos curtos e crédito da KJA em 26 px, quebrado em linhas e mais claro. O card da retrospectiva ficou como estava.

## Atualização de 20/12/2026 (visual das Recomendações e Vídeos salvos em dois botões), sem mudança no Firestore

- Pedido do Roger: card da Hoje das Recomendações com fundo próprio (degradê verde-escuro, rótulo dourado "Livros do mês", miniatura maior com borda, seta em círculo e livros desenhados ao fundo), para não parecer a Palavra da semana. Tema verde (`--bk`) também na tela Recomendações (faixa `.rc-ban`, etiqueta "Este mês", play, marcador), no player e nos comentários das recomendações.
- Player: marcador de salvar na mesma linha de curtir, comentar e visualizações.
- Perfil › Vídeos salvos: dois botões grandes (Palavra da semana e Recomendações de livros) com a contagem de salvos; cada um mostra só a sua lista.
- Respostas e respostas de respostas nos comentários das recomendações conferidas em teste (já vinham do sistema da Palavra da semana).

## Atualização de 20/12/2026 (curtidas nas recomendações e Vídeos salvos), sem mudança no Firestore

- Pedido do Roger: vídeos de Recomendações de livros com curtir, comentar (com respostas, @, foto, denúncia e avisos no sininho), visualizações e salvar. Usa a coleção `palavras/{id}` com o id `rec-AAAA-MM`; as regras já aceitavam qualquer id. A barra da Palavra virou `pvBarH`, desenhada também no player das recomendações (`#rcso`). Salvos em `S.rcSalvos` (documento `progress` e backup).
- Pedido do Roger: Perfil › Vídeos salvos abre a nova tela `#v-vsal`, com só os vídeos salvos, em duas partes (Palavra da semana e Recomendações de livros). Antes abria a lista completa da Palavra com o filtro Salvos.

## Atualização de 20/12/2026 (Recomendações de livros), sem mudança no Firestore

- Pedido do Roger: vídeo mensal de até 1 minuto com recomendações de leitura. Lista `RECS` (vazia até janeiro). Card compacto na Hoje (`#h-rc`, cerca de 90 px de altura, miniatura, "Recomendações de livros para leitura", mês e "Assistido") abaixo da Palavra da semana, visível o mês inteiro. Botão "Recomendações" em Meus livros (`#l-rc`) abre a tela `#v-rec` com o vídeo do mês em destaque e os meses anteriores em lista, um vídeo por mês; sem vídeos, mostra "A primeira recomendação chega em 1º de janeiro". Player em folha (`#rcp-sh`) com "Todas as recomendações" quando aberto pela Hoje. Assistido só no aparelho (`cig-rc-<id>`).

## Atualização de 20/12/2026 (Suporte do Connect in God), sem mudança no Firestore

- Pedido do Roger: mensagens e respostas aparecem como do "Suporte do Connect in God", não do Roger. Menu e tela viraram "Fale com o suporte"; no topo do formulário, cartão "Para · Suporte do Connect in God" com o ícone do app (`.sup-to`); botão "Enviar ao suporte"; animação e aviso de envio citam o suporte. Respostas: "Suporte do Connect in God" com o ícone (`.sup-id`) na tela e "O Suporte do Connect in God respondeu sua mensagem" no sininho (`.sup-hd`). Também trocados os textos de "lido pelo Roger", da nova avaliação, do bloqueio, da denúncia, da privacidade e do passo a passo.

## Atualização de 20/12/2026 (selo de verificado), sem mudança no Firestore

- Pedido do Roger: selo azul de verificado ao lado do @ dele, no cabeçalho do Perfil, nos comentários, nas respostas e em "Respondendo a". Lista `UH_VERIF` (hoje só `rogeroliveira`), desenho `VERIF_SVG`, função `uhTag`. O @ fica também em `UH_RES`, para ninguém mais registrá-lo se o Roger trocar o dele. Ajuste no mesmo dia (pedido do Roger): o desenho foi refeito com 8 ondas simétricas calculadas (antes era um polígono irregular), marca de verificação centralizada e alinhamento vertical corrigido.

## Atualização de 20/12/2026 (@ nos comentários antigos), sem mudança no Firestore

- Pedido do Roger: comentários feitos antes do campo `user` mostram o @ do autor. `uhLoad` procura em `usuarios` pelo uid (consulta `where uid ==`, permitida pelas regras atuais) e guarda em `PVS.uh`; `pvU(c)` usa `c.user` ou o encontrado. Vale também para o @ automático ao responder. Quem ainda não escolheu o @ continua só com o nome.

## Atualização de 20/12/2026 (tela de vídeos da Palavra da semana), sem mudança no Firestore

- Pedido do Roger: tela `#v-pvl` (menu › Palavra da semana e Perfil › Vídeos salvos) com todos os vídeos oficiais, do mais novo para o mais antigo, inclusive o da semana (etiqueta "Esta semana"). Só entram itens de `PALAVRAS` com `oficial:true` e `de` já passado (`pvlTodos`); até 1º/1/2027 a tela mostra "O primeiro vídeo chega em 1º de janeiro". O vídeo de teste não tem `oficial` e não aparece.
- Salvar (marcador) no card da Hoje, na lista e no player: `S.pvSalvos` (aparelho, backup e documento `progress`), filtro Todos/Salvos (`pvlF`), selo "Salvo" na miniatura, atalho `#pf-vs` no Perfil que abre a lista já filtrada. Vídeo retirado de `PALAVRAS` some dos salvos.
- Player em folha (`#pvp-sh`, `pvPlay`) com Salvar e Comentários. O XP de 5 por vídeo passou para `pvTrack`, usado na Hoje e na lista (uma vez por vídeo, 90% assistido de verdade).
- O card da Hoje ganhou "Todos os vídeos da Palavra da semana" (só vídeos oficiais).
- Visual mais compacto (pedido do Roger, mesmo dia): o vídeo da semana vira um destaque (`.pvl-hero`) com título sobre a imagem, botão de play laranja e marcador no canto; os demais ficam em linhas com miniatura de 100 px (`.pvl-row`, `.pvl-mini`), agrupados por mês (`.pvl-mes`, `.pvl-box`). Seis vídeos ocupam cerca de 30% menos altura que quatro no layout anterior.

## Limpeza de 20/12/2026, sem mudança no app

- Pedido do Roger: anúncio ou vídeo que sai do app tem o arquivo apagado do repositório. Apagado `anuncios/gvv-2026-12-18.jpg` (anúncio que já não estava em `ANUNCIOS`). Regra registrada no CLAUDE.md.

## Atualizações de 14/12/2026 (já publicadas)

- Pesquisa: cache dos livros no aparelho, falha parcial tratada, destaque corrigido, 33 temas prontos em ordem alfabética (9 versículos cada desde 18/12/2026), busca por referência (ex.: "João 3:16", "Sl 23"), opção "Só a palavra inteira" e botão "Mostrar mais".
- Conquistas: 12 conquistas de sequência (3 a 365 dias, "Ano inteiro" no fim), ícones animados só quando ganhos, medalhas de livros redesenhadas (máximo 25), selos organizados em 10 divisões da Bíblia, atalhos fixos no topo (Nível, Sequência, Livros, Selos).
- Níveis: cada um com cor e símbolo; barra de XP em degradê; emblema do nível na foto de perfil.
- Perfil: personagem favorito (35 opções desde 15/12/2026, 20 homens e 15 mulheres, sem Deus, Jesus e Espírito Santo). Acrescentados em 15/12: Abigail (cesta, 1Sm 25:18), Jó (redemoinho, Jó 38), José (túnica colorida), Samuel (lamparina, 1Sm 3:3), Timóteo (livro, 2Tm 3:15), Rebeca (cântaro, Gn 24), Raabe (cordão escarlate, Js 2:18) e Isabel (tabuinha com "JOÃO", Lc 1:63); depois Eliseu (calvo, 2Rs 2:23, com o manto de Elias, 2Rs 2:13; campo 11 do item `PERS` = calvo); depois João Batista (roupa cor de pelo de camelo com cinto de couro, Mt 3:4, e as águas do Jordão, Mt 3:6) e Mateus (bolsa e moedas, a coletoria de Mt 9:9); o motivo fica só no aparelho. Seção "Ajustes" no fim, com sons do app e tamanho da letra.
- Sons gerados no app: leitura, conquista, subir de nível e Carta para mim, com opção de desligar.
- Carta para mim (tela Hoje): selada por um mês com contagem; sobe ao topo quando faltam 3 dias; cartas lidas em Mais › Minhas cartas; cartas de 2026 zeram em 1º/1.
- Tela Hoje reorganizada: leitura, sequência e nível, avisos, Palavra da semana, versículo do dia, card "Meu 2027", carta selada. A pergunta do dia saiu da Hoje e continua dentro da leitura.
- Retrospectiva do mês foi para a tela Plano; aviso na Hoje nos dias 1 a 3 de cada mês.
- Aba Mais em seções: Meu perfil; Minha vida com Deus; Bíblia; Configurações. Passo a passo "Como usar o app" com 7 telas (atualizado em 15/12/2026: leitura; versículos e 7 cores; Bíblia ilustrada; conquistas e retrospectiva; carta com lacre; Jejum, Púlpito e mais; lembrete e backup).
- Versículo do dia revisado: trechos que dependiam do contexto viraram faixas.
- Palavra da semana: vídeo de 14/12 no ar até 31/12/2026 às 22h.

## Atualização de 20/12/2026 (nome de usuário @ e menções), com regras novas no Firestore

- Pedido do Roger: @ único e obrigatório (letras minúsculas, números, ponto e _; 3 a 20; sem ponto no início, no fim ou repetido; `UH_RE`, `uhErro`; nomes reservados em `UH_RES`, exceto para o admin). Posse em `usuarios/{handle}` `{uid, at}`; sem update, então ninguém toma o nome de outro. Trocar o @ cria o novo e apaga o antigo (`uhClaim`).
- Cadastro (`askName`) com três campos obrigatórios marcados com asterisco e verificação ao vivo (`uhCampo`: disponível, já existe, formato errado). Quem já tinha cadastro sem @ recebe a tela "Escolha seu nome de usuário" ao abrir o app com internet (`greet`, `uhGarante`); `uhGarante` também confere se o @ salvo é desta conta.
- Perfil: seção "Nome, apelido e usuário" com asteriscos, @ no cabeçalho (`.pfh-u`) e no resumo. `S.prof.user` vai no backup e no documento `perfil`. `members.user` aparece no painel (camada `memV4`; sem as regras, grava como antes).
- Comentários: apelido em destaque e @ discreto ao lado (`.pvc-who`, `.pvc-u`); comentar exige @ (`d.user`, conferido nas regras). Responder já escreve "@usuario " no campo; menções no texto ficam destacadas (`pvMen`).
- Enquanto as regras novas não estiverem no console, o cadastro não trava: o @ escolhido fica guardado (`cig-uh-pend`) e é registrado sozinho por `uhGarante` quando as regras chegarem; quem já tinha cadastro só recebe a tela do @ depois disso.
- Correção (20/12/2026, print do Roger): no iPhone, o campo do @ mostrava o contorno de foco deslocado e o campo interno passava da borda. O contorno agora fica no campo inteiro (`.uh-w:focus-within`) e o campo interno não tem contorno próprio nem largura fixa.
- A caixa "Mostrar minha foto de perfil nos comentários" saiu: a foto aparece sempre (`avPref` fixo em '1').

## Atualização de 20/12/2026 (respostas em vários níveis, foto automática e notificações), com regras novas no Firestore

- Pedidos do Roger: foto sem pedir permissão, responder também às respostas e aviso para quem recebe curtida ou resposta.
- Foto: aparece por padrão (`avPref` só é '0' se a pessoa desligar a caixa; `avPerg` saiu). `avSync` roda ao entrar com Google, ao comentar e ao trocar ou remover a foto.
- Respostas: `pai` = comentário respondido (qualquer nível) e `raiz` = comentário principal (`cRaiz`, que aceita as respostas antigas só com `pai`). A conversa aparece num só recuo abaixo do principal, com "@Nome" quando a resposta é a outra resposta. O admin, ao apagar o principal, apaga a conversa toda.
- Notificações: `notificacoes/{uid}/itens/{id}` `{tipo:'curtida'|'resposta', de, nome, pid, cid, rid, trecho, at}`, criadas por quem curte (`c_<cid>_<uid>`, apagada ao descurtir) ou responde (`r_<rid>`). As regras conferem que a curtida ou a resposta existe e que o comentário é do destinatário. O app busca ao entrar, ao voltar para o app e a cada 2 min (`ntFetch`); curtidas do mesmo comentário se agrupam ("Lucas e mais 1 pessoa curtiram"), aparecem no topo da aba Avisos do sininho, contam no número vermelho e abrem o comentário ao tocar (`PVS.alvo`). Avisos com mais de 30 dias são apagados pelo próprio dono. Não há notificação fora do app (exigiria o plano pago Blaze do Firebase).

## Atualização de 20/12/2026 (curtidas, respostas e foto nos comentários), com regras novas no Firestore

- Pedido do Roger: nos comentários da Palavra da semana, curtir comentários, responder (um nível só) e foto de perfil ao lado do apelido.
- Respostas ficam em `palavras/{pid}/comentarios` com o campo `pai` (id do comentário). As regras exigem que o pai exista e não seja resposta. Respostas de comentário apagado deixam de aparecer (`pvVis`); quando o admin apaga, as respostas são apagadas junto.
- Curtidas de comentários em `palavras/{pid}/ccurtidas/{cid}_{uid}` `{cid, at}` (uma leitura traz todas). Ninguém vê a lista de quem curtiu, só o número.
- Foto: `avatares/{uid}` `{foto (JPEG 96 px em base64, até 30 mil caracteres), at}`, só com permissão (`avPerg` pergunta no primeiro envio; caixa "Mostrar minha foto de perfil nos comentários", `cig-pvc-foto`). `avSync` atualiza ao trocar a foto e apaga ao remover a foto ou desligar a opção (`cig-av-last`). Sem foto, aparece a inicial do apelido num círculo colorido.
- Sem as regras novas coladas no console, os botões de curtir e Responder ficam escondidos (`PVS.cok`) e o resto funciona como antes.

## Atualização de 20/12/2026 (ícones das confirmações), sem mudança no Firestore

- As confirmações de excluir, remover, desmarcar, sair e restaurar deixaram de usar o coração (`ICON.falta`) e ganharam ícones de contexto, a pedido do Roger: `CFI(cor, traço, selo)` monta um círculo suave na cor do assunto, um ícone de traço e um selo no canto (`CFB`: menos, desfazer, x, ok) que entra com animação (`.cfi .bdg`, respeita reduzir movimento). Chaves `cf_*` no `ICON`: leitura (livro + desfazer), jejum e cronômetro, livro, sermão, pregação (microfone), objetivo (alvo), foto, foto de perfil, comentário, denúncia (bandeira), mensagem, pessoa (painel), desbloquear, retirar silêncio, sair, restaurar e desativar backup (nuvem), salvo no aparelho.
- O coração ficou só nas vidas da sequência e em "Sentimos sua falta". Ao criar confirmação nova, usar um `cf_*` (ou criar um com `CFI`), não `falta`.

## Atualização de 20/12/2026 (UID no painel), sem mudança no Firestore

- Pedido do Roger: em Ver detalhes de cada pessoa, linha "UID" (`.adm-uid`) com botão Copiar (`data-aduid`, `navigator.clipboard` com alternativa por `execCommand`), para achar a conta em Authentication › Users no console do Firebase. Só no painel, sem novidade para os usuários.

## Atualização de 20/12/2026 (moderação, sininho em abas e e-mail no painel), com regras novas do Firestore

- Pedido do Roger. Coleção nova `moderacao/{uid}` `{tipo:'bloqueio'|'silencio', alcance:'comentarios'|'tudo', motivo (5 a 300), at, ate (ms; 0 no bloqueio), nome}`; só o admin grava e apaga; a pessoa lê o seu. As regras (`bloqueado()`, `semComentar()`, `semSuporte()`) impedem: bloqueado não grava `members`, `backups`, curtidas, vistas nem comentários; silenciado não comenta; silenciado em "tudo" não envia mensagens. Pedido de nova avaliação (`feedback` tipo `revisao`) sempre é aceito.
- App: `MOD` (cache `cig-mod`, com o uid), `modFetch`, `modSet`, `modFim`, `modUi`. Bloqueio: tela cheia `#blq` com motivo, pedido de nova avaliação (`rvHTML`, um pedido pendente por vez) e histórico com as respostas, e "Sair da conta". Silêncio: aviso único ao abrir (`modAvisoSil`, `cig-mod-vis`, espera o anúncio e outras janelas), nota no lugar do campo de comentário (`rPvc`) e de Enviar sugestão (`#sg-mod`), folha `#rv-sh` para pedir nova avaliação. Avisos no sininho ao ser silenciado, bloqueado, desbloqueado, ter o silêncio retirado e quando o prazo termina (`avAdd`, `cig-avisos`, 30 dias).
- Painel: marcas "Bloqueado"/"Silenciado" na lista; em Ver detalhes, seção Moderação (`admModHTML`) com Silenciar (só comentários ou comentários e suporte; 1, 3, 7, 15, 30 dias ou outro de 1 a 365; motivo que a pessoa vê; prévia), Bloquear acesso, Desbloquear e Retirar silenciamento (`#md-sh`, `mdAbrir`, `rMd`, `modLoad`, `modRows`).
- Denúncia de comentário agora é `feedback` tipo `denuncia` com `ref {pid, cid, autor, nome}` (sem as regras, cai no formato antigo). Na caixa de mensagens e na aba Suporte, denúncia mostra "Apagar comentário" e a moderação do autor; pedido de revisão mostra a moderação de quem pediu (`mgExtra`). Rótulos novos em `SG_T`.
- Sininho em abas para todos: Novidades (`tipo:'att'`) e Avisos (avisos, respostas do suporte e avisos da conta); o admin tem também Suporte (`nvCont`, `rNov`, `rNovL`).
- `members` ganhou `email` (conta Google); o painel mostra "Conta Google: conectada (e-mail)". `pushMem` tenta com e-mail, depois sem ele (`memV3`, `memV2`). Novidade `n20261220md`.

## Atualização de 20/12/2026 (confirmação ao remover a foto de perfil), sem mudança no Firestore

- Pedido do Roger: `#pf-rm` agora pergunta "Remover sua foto de perfil?" (Remover ou Cancelar). Na conferência, as outras exclusões do app já pediam confirmação; ficaram sem pergunta, por decisão do Roger, o X de tópico do sermão e o "Remover grifo". Novidade `n20261220pf`.

## Atualização de 20/12/2026 (leitura protegida contra desmarcar sem querer), sem mudança no Firestore

- Pedido do Roger: na Hoje, `#h-done` virou `<span class="h-lido">` com a mesma aparência ("Lido ✓"), sem ação (`pointer-events:none`); o `onclick` dele saiu.
- Na leitura, `#sh-done` em "Lido ✓ · Desmarcar" abre a confirmação "Desmarcar esta leitura?" (Desmarcar ou Cancelar) antes de `setReadL(...,false)`/`ajMark(false)`.
- No Plano, `chkDia` em dia já lido pergunta "Desmarcar esta leitura?" (com o dia e os capítulos) antes de desmarcar (ajuste do Roger no mesmo dia; na primeira versão abria a leitura). Desmarcar: só no ✓ do Plano e dentro da leitura, sempre com confirmação. Novidade `n20261220ld`.

## Atualização de 20/12/2026 (fundo instrumental e sons novos), sem mudança no Firestore

- Fundo instrumental (pedido do Roger): botão "Instrumental" (`#mf-go`) ao lado de "Ouvir a leitura" em `#ou-w`, na folha de leitura (`#sheet`), que serve à leitura do dia e à leitura livre. Abre o painel `#mf-p` com três músicas originais (`MF_T`): Amanhecer (piano e cordas, Ré maior), Quietude (pads e sinos, Fá maior) e Águas tranquilas (violão dedilhado, Sol maior), em `musica/*.m4a` (AAC 96 kbps, -23 LUFS, loop sem emenda, cerca de 1,5 MB cada). Compostas por código em `tools/musica/compor.py` e convertidas por `tools/musica/encode.sh`; não usam gravações nem amostras de terceiros.
- Toca por um elemento `<audio loop>` (`MF`, `mfEl`, `mfPlay`, `mfToca`, `mfPara`, `mfOff`, `mfUi`); nunca começa sozinho. Última escolha em `cig-mf`, só no aparelho. Pausa com o Ouvir (`mfOu`, chamado em `ouToca`, `ouPausa` e `ouFim`) e volta quando a voz para; pausa com o app em segundo plano e volta ao reabrir.
- Ao fechar a leitura com a música tocando, `closeDay` chama `mfSaiu`, que pergunta "Desligar o fundo instrumental?" (Desligar ou Continuar tocando). Se continuar, aparece acima das abas o controle `#mf-mini` com o nome da música e "Desligar" (o toast sobe com `body.mfon`).
- No iPhone o volume da música não pode ser mudado pelo app (só pelos botões do celular) e tocar a música pode parar outra música que estiver tocando. O painel avisa isso.
- Sons novos em `SOM`: `jejum` (encerrar jejum, `j-stop`), `objetivo` (objetivo alcançado), `envio` (enviar sugestão) e `xp` (+5 XP da Palavra da semana). Descrição de "Sons do app" nas Configurações atualizada. `ou-w` agora fica sempre visível; só `#ou-go` some sem voz no aparelho. Novidade `n20261220mf`.

## Atualização de 19/12/2026 (noite, voz do narrador recolhida), sem mudança no Firestore

- Configurações: o cabeçalho do card `#vz-card` virou botão (`#vz-hd`, `aria-expanded`) com a voz atual em `#vz-cur` ("Automática · Luciana" ou "Nome · País") e seta (`.vz-ch`). A explicação (`.vz-ex`), a lista `#vz-l` e a ajuda `#vz-hp` ficam em `#vz-bx`, fechado por padrão e aberto pela seta (estado só na tela, não fica salvo). Pedido do Roger.
- `vzLista` junta vozes com mesmo nome, país e qualidade (o iPhone mostrava "Luciana · Brasil" duas vezes, com voiceURI diferentes); se uma delas for a escolhida, é ela que fica. Novidade `n20261219vzc`.

## Atualização de 19/12/2026 (noite, ícone do batismo), sem mudança no Firestore

- Perfil: o ícone da data do batismo trocou a gota por três ondas, tanto em "Sobre mim" (`rPfAb`) quanto na seção "Data do batismo" de Editar perfil. Em "Sobre mim" o ícone ficou azul (classe `.pfab-ag`, #5096ff no escuro e #2f6fd6 no claro), pedido do Roger. Novidade `n20261219bat`.

## Atualização de 19/12/2026 (noite, Púlpito), sem mudança no Firestore

- Saíram os quadros do topo do Púlpito (`#pu-kpi`); `rPuKpi` agora escreve as contagens nos botões ("Sermões · N", "Pregações · N").
- Sermões: sermão sem título ganha a etiqueta "Rascunho" (`.srm .rasc`) e, sem tópicos, "Toque para continuar"; "1 tópico" / "N tópicos" no lugar de "tópico(s)"; a busca `#s-q` só aparece com 5 ou mais sermões. O card laranja "Iniciar sermão" continua (decisão do Roger).
- Pregações: quadros no mesmo estilo de Conquistas (`.cq-kpi`, número em cima); formulário `#f-pr` fechado por padrão, aberto pelo botão "+ Registrar pregação" (`#pr-open`, `prForm`) e fechado pelo × (`#pr-cl`) ou ao salvar; data já vem com hoje (`prHoje`); exemplos com "Ex.:" em cinza claro; ao escolher um sermão em Mensagem, o Texto bíblico é preenchido com o texto base do sermão, se estiver vazio.

## Atualização de 19/12/2026 (noite, 9 números nas Conquistas), sem mudança no Firestore

- Conquistas: `#c-kpi` passou a 9 quadros (3 fileiras de 3), acrescentando Sermões (só os com título, igual ao XP), Livros da Bíblia (`doneBooks`) e Meus livros (`S.books` com status Lido). Pregações continua só no topo do Púlpito.

## Atualização de 19/12/2026 (noite, números das Conquistas), sem mudança no Firestore

- Conquistas: a grade `#c-kpi` ficou fixa em 6 quadros (2 fileiras de 3): Sequência, Maior sequência (antes "Recorde"), Dias lidos, Anotações, Jejuns e Objetivos. Sermões e Pregações saíram da grade (antes apareciam só quando maiores que zero e deixavam fileira incompleta).
- Púlpito: dois quadros no topo (`#pu-kpi`, `rPuKpi`, chamado por `rSerm` e `rPreg`) com o número de sermões e de pregações.

## Atualização de 19/12/2026 (noite, correção das vozes), sem mudança no Firestore

- Voz do narrador: no iPhone/iPad (detecção pelo userAgent, ou MacIntel com toque), a ajuda `#vz-hp` deixou de ensinar a baixar vozes, porque o WebKit só expõe ao `speechSynthesis` as vozes pré-instaladas; as baixadas em Ajustes (Aprimoradas, Premium) e as da Siri não aparecem (WebKit bug 290497). O texto agora explica a limitação e pede para escolher entre as vozes da lista. No Android, a ajuda mostra o caminho de "Saída de texto para fala" › Instalar dados de voz.
- Removida a novidade `n20261219zg` ("Como ter outras vozes no narrador") e incluída a `n20261219zj` com a correção.

## Atualização de 19/12/2026 (noite, Hoje e Conquistas), sem mudança no Firestore

- Hoje: saudação virou título da tela, por horário ("Bom dia", "Boa tarde", "Boa noite") com a data por extenso embaixo (`#hello.hi2`).
- Hoje: botão "Ouvir" no card da leitura (`#h-ouv`), ao lado de "Ler agora". Abre a mesma leitura, rola até "Ouvir a leitura" e o destaca com pulso (`.ou-go.pulse`); a pessoa toca para começar. Some junto com "Ler agora" e onde o aparelho não tem voz.
- Leitura do dia: a caixa tracejada "Pergunta do dia" saiu (`#sh-q` fica escondido). A pergunta (`PERG`, `pergunta(i)`) virou o texto de sugestão do campo de anotações ("Sugestão para hoje: ...").
- Microanimações: ao concluir a leitura, `fxDone` mostra um círculo verde com check e partículas por 1,5 s; se a leitura completou um livro, mostra também "Selo conquistado: <livro>". Respeita "reduzir movimento" do aparelho.
- Conquistas: bloqueados com ícone e nome mais escuros; a próxima conquista de sequência e a próxima medalha de livros ganham borda laranja e "faltam N dias" / "faltam N livros". Conquista, medalha ou selo ganho aparece com efeito de surgir e brilho na primeira vez que a aba é aberta depois (`cqNew`, `cqSave`, `cig-cq-seen` no aparelho; na primeira execução tudo o que já foi ganho é marcado como visto, sem efeito).

## Atualização de 19/12/2026 (noite, Configurações), sem mudança no Firestore

- Configurações em blocos com ícones (`cfg-g`, `cfg-r`, `cfg-h`, `ci`): Conta (conta Google e backup no mesmo cartão), Leitura (tradução, voz do narrador, tamanho da letra), App (aparência, sons) e Privacidade.
- Backup: linha de estado com ponto verde ("Backup ativo · último ...") ou amarelo ("Backup pendente · conecte-se à internet") quando o último envio falhou (`clFail`) ou tem mais de 1 dia; tenta de novo ao voltar a internet (evento `online`). "Fazer backup agora" sempre escondido (`cl-now`), a pedido do Roger, porque o backup é automático. "Ativar backup" só aparece para quem desativou.
- "Desativar backup" e "Sair da conta" foram para o fim da tela, como texto discreto. A opção de desativar fica por causa do consentimento da tela de entrada e da LGPD.
- Sons com interruptor; tamanho da letra com controle A− | A+ e frase de exemplo em uma linha; crédito da KJA recolhido em "Direitos de uso da KJA"; texto da tradução corrigido (o versículo do dia e as ilustrações também seguem a tradução escolhida).
- Ajuste depois: seletores de tradução e aparência sem recuo e com largura pelo texto ("Automático" e "King James (KJA)" ficavam apertados em telas de 360 a 393 px); ícone "Aa" no tamanho da letra; Privacidade e Painel de usuários como linhas com ícone colorido (`cfg-ln`), no mesmo padrão.

## Atualização de 19/12/2026 (noite, ajuda das vozes), sem mudança no Firestore

- Voz do narrador: o parágrafo de ajuda virou um item recolhível (`#vz-hp`, título em `#vz-hs`) com 4 passos para baixar vozes no iPhone (Ajustes › Vozes › Português (Brasil) › Aprimorada) (com o motivo de indicar a Aprimorada: mais natural que a compacta; baixar no Wi-Fi) e o aviso de que as vozes da Siri não aparecem para o app. O título muda conforme o número de vozes encontradas.
- Bíblia ilustrada: cartões sem o dia do plano (a aba é para consulta).

## Atualização de 19/12/2026 (noite, a pedido do Roger), sem mudança no Firestore

- Jejum: painel `.live` em creme com textura de papel (mesmo ruído do Versículo do dia) e brilhos coral e amarelo; formulário dentro de `<details id="j-reg">`, recolhido, preenchido com a data e a hora atuais ao abrir e fechado depois de salvar; campos de data e hora com `appearance:none` para não vazar no iPhone; "h" menor nos números.
- Meus livros: seletor de status como etiqueta (neutra, verde ou vermelha) com seta própria; lixeira com confirmação (antes apagava direto); botão "Adicionar livro" abre o formulário do mês (`lAdd`, `data-ao`); contador neutro; barra de lidos do mês (`mb-bar`); seta no lugar de +/–.
- Bíblia ilustrada: grade de 2 colunas por livro (`il-g`), ilustração grande no topo, referência em cinza (sem o dia do plano, a pedido do Roger: a aba é para consulta) e quantidade de ilustrações no título do livro.

## Atualização de 19/12/2026 (fim da tarde, a pedido do Roger), sem mudança no Firestore

- Visual mais moderno em Hoje, Plano, Notificações, Objetivos e Pesquisar.
- Hoje: aviso "Modo de teste" com fundo suave, ícone e botão de fechar (`cig-testb-x`); cartão do dia em degradê, círculo amarelo afastado do texto, setas visíveis sobre o amarelo, "Novo livro" como etiqueta (`hSubNb`); divisória no cartão de sequência e nível; cartões de jejum e de vida com borda fina e fundo levemente colorido; degradê fixo atrás da barra inferior (`body::after`).
- Barras de progresso com trilha neutra (antes tom de laranja).
- Plano: linhas mais baixas, números neutros, dias lidos em verde suave, atrasados em vermelho claro, hoje em amarelo; cabeçalho do mês com leituras feitas e barra (`pm-h`); fade na lista de meses.
- Notificações: agrupadas por data (`nvDia`: Hoje, Ontem, "19 de dezembro"); etiqueta só para aviso ou nova.
- Objetivos: texto em linha inteira, botões de status menores com ícone, lixeira no lugar do X; campo e botão "+" na mesma linha.
- Pesquisar: lupa no campo, interruptor em "Só a palavra inteira", nomes dos temas na cor do texto (antes laranja) e cartões com cantos e altura ajustados. Ícones por tema foram testados e descartados a pedido do Roger.

## Atualização de 19/12/2026 (madrugada, a pedido do Roger), sem mudança no Firestore

Revisão das ilustrações de Juízes, Rute, 1 Samuel, 1 Reis e 2 Reis (os 31 versículos citados conferem com books/*.json; distâncias recalculadas).
- Trono de Salomão: os leões do lado direito estavam sem corpo (`rx`/`ry` negativos na função `leao`); agora usam `Math.abs(s)`. Nota: "peças de marfim e imagens de tronos com leões e esfinges", em vez de "tronos encontrados".
- Túnel de Ezequias: corte do trecho baixo em escala com a pessoa (1,1 m de altura, 60 cm de largura), rótulo "1,1 m"; largura na tabela "cerca de 60 a 80 cm"; rótulo do tanque de Siloé sem encostar no rodapé.
- Templo: a casa é mais comprida e mais estreita que a quadra de tênis, com área parecida (antes dizia "um pouco maior").
- Davi: o quadrado de Jerusalém ganhou nome (antes parecia que Nobe era cidade onde ele reinou).
- Ciclo dos juízes: os 20 anos de Sansão ficam dentro dos 40 dos filisteus (Jz 15:20), em faixa fina na barra; soma "410 somando tudo; cerca de 390" e nota explicando.
- De Rute a Davi: Raabe ao lado da linha, como mulher de Salmom (não mais como uma geração); nota cita Tamar e a mulher de Urias.

## Atualização de 19/12/2026 (noite)

- Selo "Salvo neste aparelho" (`#mode`) retirado da tela Hoje; `setMode` virou função vazia. A variável `cloud` era do armazenamento antigo do Claude e no GitHub Pages era sempre falsa.
- Backup automático junto com a conta: o texto do consentimento da tela de entrada inclui o backup. `gLogin` chama `clRestore(u,'auto')` (sem dados no celular restaura sem perguntar; com dados pergunta "Restaurar" ou "Manter os dados deste celular", que passam a ser o backup), depois `clSet(true)` e `clPush()`. Quem já tinha entrado com o Google sem backup recebe uma vez o pedido de consentimento (`clAutoAsk`, `cig-cloud-ask`). Quem desativa em Configurações fica marcado com `cig-cloud-no` e não é perguntado de novo. Tela de entrada para quem já usava: "Para continuar usando o app, conecte sua conta Google...".
- Tradução: o versículo do dia (`vvShow`, `vrText`, `vrParse`, cache `VV_TR`, `vvCur`) e o versículo de vida (`lifeTr`) seguem `S.prof.tr`. Com KJA aparece "· KJA" e o crédito `#vv-cr` no cartão; o card para os stories em KJA leva o crédito da Abba Press. Nos capítulos com numeração diferente (Jz 5, 1Sm 20, 3Jo 1, Ap 12) o versículo de vida fica na tradução em que foi escolhido. A abertura (`#intro`) e as ilustrações continuam na Bíblia Livre.
- Cronômetro no modo pregação (`#ptm` dentro da `.prg-bar`, `PT`, `ptmDraw`, `ptmTick`, opções `PTM_OP` de 10 a 60 min, última escolha em `cig-ptm`): contagem regressiva por `Date.now()` (continua certa com a tela bloqueada), amarelo com 10 min ou menos, vermelho com 5 ou menos, e ao zerar mostra "Tempo esgotado" e conta o tempo passado (+MM:SS piscando). Pausar, Continuar e Parar (com confirmação).
- Conquistas de sequência em nova ordem (`MARCOS`): 3 Semente (Mc 4:20), 5 Raízes (Cl 2:7), 7 Primeira semana/árvore com frutos desde 19/12/2026 (Mc 4:27), 15 Lâmpada (Sl 119:105), 21 Chama acesa (Lv 6:13), 30 Pomba (Mt 3:16), 40 Deserto vencido (Mt 4:2), 50 Pentecostes, antes "Fogo dobrado" (At 2:1-3), 100 Âncora firme (Hb 6:19), 150 Estrela (Dn 12:3), 200 Prêmio da corrida, troféu (1Co 9:24), 365 Ano inteiro, coroa (2Tm 4:7-8). Nada é guardado por id, então ninguém perde conquista.
- Página Privacidade: painel vê versão e conta; backup ligado com a conta; cartão "Palavra da semana" (visualizações, curtidas, comentários públicos com apelido, denúncia e moderação).


- 16/12/2026: Mais › Bíblia começa por "Ler a Bíblia" (`v-ler`, `rLer`, `lrBook`): livros do AT e NT em grade, depois capítulos, e abre em `openChap`; "Continuar" usa `cig-ler-ult` no localStorage, gravado por qualquer leitura livre. Ordem da seção: Ler a Bíblia, Bíblia ilustrada, Pesquisar, Meus grifos. Cartão Hoje diz "Novo livro: X" (antes "Começa hoje"). Nos selos e na grade de livros, "Tessalonicenses" quebra com hífen suave (nome completo, a pedido do Roger, sem abreviar).
- 18/12/2026: cada cartão da aba Mais tem um ícone de linha à esquerda e uma seta à direita, no mesmo traço da barra de abas. Os desenhos ficam no objeto `MAIS_IC` (chave = `data-go`; "Como usar o app" usa `tour`), aplicados por JS com a classe `srm wi`. Cartão novo em Mais: acrescentar o ícone em `MAIS_IC`; sem ícone, o cartão fica no formato antigo.
- 18/12/2026 (navegação nova, a pedido do Roger): a aba Mais saiu da barra de baixo. No cabeçalho, no lugar da foto, fica o botão de menu de três barrinhas (`#mn`, sem texto, `aria-label="Menu"`), que abre a antiga tela Mais (`v-mais`) sem o título, com X à esquerda (`#mn-x`, volta para `menuFrom`) e engrenagem à direita. Na barra de baixo, a última aba é "Perfil" (`data-v="perfil"`), com a foto em `#tav` e o anel na cor do nível (`--lvc`). Meu perfil ganhou cabeçalho (`.pfhd`: foto, nome completo, nível e XP, e três números: dias seguidos, maior sequência, leituras de 365, em `rPfHd`), a engrenagem no canto e o cartão "Editar perfil". Configurações (`v-cfg`, voltar em `#cfg-x` para `cfgFrom`): backup com Google (e a cópia manual oculta), Ajustes (sons e tamanho da letra), Privacidade e dados e Painel de usuários (admin). No menu ficaram Minha vida com Deus, Bíblia e "Lembrete e ajuda" (Lembrete diário, Como usar o app, Enviar sugestão); os 5 toques em "Criado por Roger Oliveira" continuam no fim do menu. `bkGo` abre Configurações. Textos do tour atualizados (menu das três barrinhas, aba Perfil, engrenagem). Os slides "guia das funções" e o PDF "Como acessar" ainda mostram a aba Mais e precisam ser refeitos.
- 18/12/2026 (noite), cinco mudanças a pedido do Roger, sem mudança no Firestore:
  - Meus livros: o seletor de status fica verde em "Lido" (classe `st-lido`) e vermelho em "Não lido" (`st-nao`); "A ler" continua neutro.
  - Fotos no Púlpito: até 10 fotos por sermão (`x.fo`, lista de ids; `drawFo`, `#se-fo`, `#se-ff`) e uma foto do culto por pregação (`p.fo`, id; no formulário `#pr-ff`/`prFoto`/`prFw`, e "Anexar foto do culto" em pregações já salvas com `input[data-prf]`). As fotos aparecem também no modo pregação. As imagens ficam no IndexedDB `cig-fotos` (store `f`, chave = id), reduzidas a no máximo 1600 px em JPEG 0,8 (`fotoNova`); `S` guarda só os ids. Não entram no backup Google (o limite do documento é 1 MB) e a página Privacidade diz isso. Visualizador `#fv` (`data-fv`, `data-fk` ser|preg|prg|nova). Excluir sermão ou pregação apaga as fotos (`fotoDel`). Em outro aparelho, ids sem imagem ficam escondidos (`fotoHyd`).
  - Perfil: cabeçalho com capa colorida (`.pfcv`, `rCapa`, `capaSVG`) e escolha em Editar perfil › "Fundo do perfil" (`CAPAS`: cor do nível, pôr do sol, rosa, oceano, aurora, floresta, noite estrelada, vinho), em `S.prof.capa`.
  - Sininho de novidades (`#nv`, contador `#nv-b`) ao lado das três barrinhas, abre `v-nov` (`rNov`). Os itens ficam na lista `NOVIDADES` no index.html: `{id, d:'AAAA-MM-DD', tipo:'att'|'aviso', t, p (texto) ou l (lista)}`, o mais novo no topo. O contador mostra itens não vistos dos últimos 60 dias (`cig-nov` no localStorage). **A cada publicação com mudança visível, acrescente um item em `NOVIDADES`.** Para o Roger postar avisos sozinho pelo painel seria preciso uma coleção nova no Firestore (ainda não feito).
  - Minhas anotações (menu › Minha vida com Deus, `v-notas`, `rNotas`): anotações das leituras (`S.notes`) e dos sermões (`x.n`), com filtro Todas/Leituras/Sermões e busca; tocar abre a leitura do dia ou o sermão.
- 18/12/2026 (noite, a pedido do Roger), sem mudança no Firestore:
  - Fundo do perfil: as 8 cores ficam escondidas atrás de um botão (`#pf-capa-bt`, com bolinha da cor atual em `#pf-capa-sw` e o nome em `#pf-capa-n`). "Trocar" abre `#pf-capas` (`capaAbre`), "Fechar" recolhe, e escolher uma cor fecha a lista.
  - Golias: a altura no côvado longo foi corrigida de 3,3 m para 3,4 m (6,5 x 52 cm; o palmo é meio côvado). A nota explica o palmo. O desenho foi conferido: escala de 60 px por metro, linha da porta em 2,10 m, sem textos sobrepostos.
  - Temas da Pesquisa: cada um dos 33 temas tem 9 versículos (Medo tem 10), sem repetir dentro do tema e evitando versículos que dependem do anterior. Nenhum cai nos capítulos com versículo a mais na KJA. O texto vem do arquivo da tradução escolhida.
  - Temas com trechos (a pedido do Roger, mesma noite): cada item de `TEMAS` pode ser `[livro, capítulo, versículo]` ou `[livro, capítulo, primeiro, último]` (tudo a partir de 0). Trechos mostram o número de cada versículo em `<sup>` e a referência como "Fp 4:6-7". Roger aceita versículos que dependem do anterior, desde que venham junto com ele (ex.: Fp 4:6-7, Gl 5:22-23, Hb 12:1-2, Ec 4:9-12, Lm 3:22-23, Mt 28:19-20). Ao acrescentar, preferir o trecho completo a um versículo solto que começa no meio da frase.
  - Pesquisar: seletor de tradução (`#trsel-bu`) dentro do formulário, ligado a `trSel`/`trSet`. Ao trocar, `buTr` refaz a pesquisa ou reabre o tema aberto (`BUTM`). Com KJA, o crédito (`trFoot`) aparece no fim dos resultados e dos temas.
- 19/12/2026 (a pedido do Roger), sem mudança no Firestore:
  - Abertura (`#intro`, logo no início do `<body>`, com CSS e um script próprios que rodam antes do script principal): fundo escuro, logo do app na cor do mês, depois um versículo curto aparecendo linha a linha e a referência. Lista própria de 32 versículos curtos (tirados de `VERSES`, Bíblia Livre), um por dia do ano. Dura de 4 a 6 s, toda vez que o app abre; toque na tela pula. Na recarga automática de versão (`?v=` com `sessionStorage cig-intro`) ela não repete. `window.__intro` tem `done`, `wait(fn)`, `hide()` e `t0`; se o script principal falhar, a abertura some sozinha em 15 s (`window.__gateHold`).
  - Conta Google obrigatória (`#gate`, telas `gt-a` marca, `gt-b` login com chave de consentimento, `gt-c` cópia da página Privacidade). Depois da abertura, `gateEval` decide: usuário Google entra direto; usuário anônimo vê a tela; sem servidor por 9 s entra se `cig-acc` existir no aparelho, senão vê a tela. O login usa `clLogin` (vincula a conta anônima ao Google, mantendo o mesmo uid e o registro do painel). Depois do login: `clRestore` oferece o backup se existir, e o fluxo normal (`gateNext`, que é o fim do `boot`) pede nome completo e apelido (`askName`, já preenchido com o nome da conta Google em `gName`). Conta nova recebe, depois do tour, a tela do lembrete como passo de boas-vindas (`window.__onbLemb`, `lembOnb`, botão Pular `#cal-skip`). Consentimento guardado só no aparelho (`cig-cons`). Configurações tem o cartão "Sua conta" (`rConta`, `#ac-out` Sair da conta, que volta para a tela de entrada). Atualização automática e anúncio esperam a entrada terminar. A página Privacidade ganhou o cartão "Sua conta" e a nota sobre Family Link no cartão de menores.
  - Lembrete diário redesenhado (`.lb`): sol com nuvens em SVG animado, "Defina sua rotina diária", escolha de dias (`#cal-d`: todos os dias, segunda a sexta, sábado e domingo) e horário, "Criar lembrete", Google Agenda e o passo a passo do app Lembretes recolhido. Arquivos novos `lembretes/s/HHMM.ics` (BYDAY=MO..FR) e `lembretes/f/HHMM.ics` (BYDAY=SA,SU, começa em 02/01/2027). `calDia`, `CAL_BY`.
  - Barra de abas flutuante e translúcida (pílula com `backdrop-filter`, aba ativa com fundo suave e ponto na cor do mês). Toast subiu para 104 px.
  - Som de marca-texto (`SOM.play('grifo')`, ruído filtrado gerado no app) ao grifar um versículo e ao destacar frase no modo pregação. Segue o ajuste de sons.
  - Sininho do admin vira "Notificações" com abas Novidades e Suporte (`nv-tb`, `rSup`, `supN`): mensagens novas do Enviar sugestão, com "Marcar como lida" e atalho para a Caixa de mensagens. O contador do sininho soma as mensagens novas. Busca ao abrir o app, ao voltar para ele e a cada 3 minutos (não é notificação push).
- Página "Privacidade e dados" (LGPD) publicada em 16/12/2026: Mais › Configurações (`v-priv`), oito cartões (responsável, o que fica no celular, o que o painel vê, backup, sugestões, onde ficam os dados, menores, direitos com botão para Enviar sugestão). Se mudar o que vai ao painel ou ao Firestore, atualizar esse texto. Texto não revisado por advogado.
- Sugestão ainda não feita: aviso no link antigo do Claude (já recebeu aviso em 14/12).
- Versículo do dia (lista `VERSES`, 365 itens): cada item tem de fazer sentido sozinho. Se a frase depende do versículo anterior ou seguinte (começa com "E", "Elas", "Mesmo assim", "Assim também", particípio como "Lançando", "Ensinando-lhes"), use o trecho completo (ex.: "Lamentações 3:22-23") com o texto da Bíblia Livre do app. Não repetir versículos. Revisão completa feita em 14/12/2026.
- Traduções (desde 18/12/2026): Bíblia Livre (padrão) e **King James Atualizada (KJA)**, autorizada pela Abba Press / Sociedade Bíblica Ibero-Americana em 16/12/2026 (e-mail de Oswaldo Paião, oswaldo@abbapress.com.br), gratuita enquanto o app não tiver receita. Condições do acordo: não alterar o texto; não ceder a terceiros; crédito legível nas páginas principais e nas divulgações, com os sites simplificados (`KJA_CR`: "Uso do texto da Bíblia King James Atualizada (c) Copyright desde 1999, sob permissão contratual da Sociedade Bíblica Ibero-Americana & Abba Press - www.bibliakingjames.com.br e www.abbapress.com.br"); validade de 1 ano, pedir renovação 30 dias antes do fim; mandar o layout para aprovação. Roger decidiu publicar já em 18/12 e mandar o layout depois; se não responderem até 31/12/2026, a KJA continua. Se o app passar a ter receita, são 10% com relatório trimestral. Arquivos: `books-kja/1.json` a `66.json`, no formato `{"v":[capítulos],"t":{"c:v":"título da seção"}}`, gerados do CSV da Abba sem mudar palavras: `<i>` virou `[ ]` (itálico), `<small>` virou `{ }` (versalete, ex.: S{ENHOR}) e `<br>` virou `|` (quebra de linha da poesia); `fmtV` desenha e `clean` tira as marcas. Escolha em `S.prof.tr` ('blivre'|'kja'), no seletor `#trsel` no alto da leitura e em Configurações › Tradução da Bíblia (`#trsel-cfg`, `trSet`). `book(b,tr)` carrega a tradução escolhida (leitura do plano, leitura livre, pesquisa, temas, versículo de vida, card). Títulos de seção da KJA em `KT` e `chapHTML`. Crédito no fim de cada leitura em KJA (`trFoot`), no fim do menu, em Configurações e em Conquistas. O versículo do dia e as ilustrações continuam na Bíblia Livre. Quatro capítulos têm um versículo a mais na KJA (Jz 5, 1Sm 20, 3Jo 1, Ap 12). O repositório é público, então o texto da KJA fica acessível no GitHub (risco conhecido e aceito pelo Roger).
- Plano ajustado (desde 18/12/2026): `S.aj={on, por:'inicio'|'atraso', de, hj:{d, ids}}`, também no documento `progress` e no backup. Quem abre o app pela primeira vez em 2027 depois de 1º/1 sem leituras (`ajInit`, guarda `S.ini27`) entra automaticamente, com aviso (`ajAviso`). Quem tem mais de 5 atrasadas vê só "Distribuir até 31 de dezembro" (`data-aj`), que substituiu "Recomeçar a partir de hoje"; desde 18/12/2026 (noite) o modo "Colocar em dia" (botões "Aos poucos" e "Mais rápido", `S.catchN`) também saiu, a pedido do Roger: o campo `catchN` continua no documento `progress`, mas é zerado ao abrir; com 5 ou menos atrasadas aparece a lista "Leituras pendentes"; esse pode "Voltar ao plano normal" (`data-ajoff`). Funcionamento: as leituras do plano ainda não lidas são divididas pelos dias que faltam (`ceil(pendentes/dias)`), e o grupo do dia fica fixo na data (`ajHoje`). A tela Hoje mostra o grupo (`rHojeAj`, `labelL`), a leitura abre os vários dias juntos (`openDay(i, ids)`, `shIds`) e "Concluí" marca todos (`setReadL`). `S.read` continua guardando dias do plano original, então XP (10 por dia do plano), selos, painel e "leituras de 365" não mudaram e o total possível é o mesmo de quem começou em 1º/1. A anotação de um grupo fica no primeiro dia dele. Roger quer, a partir de meados de 2027, oferecer planos de 6 e de 3 meses para escolha.

## Atualização de 19/12/2026 (a pedido do Roger), sem mudança no Firestore

- Aparência: Configurações › Ajustes › "Aparência" (`#tema-sel`, botões `data-tema` auto|light|dark). Fica em `S.prof.tema` (vai no backup) e em `cig-tema` no localStorage, lido por um script curto no `<head>` antes de pintar a tela para não piscar. `temaAp` (chamada em `rProf`) põe `data-theme` no `<html>`; no automático o atributo sai e vale `prefers-color-scheme`. As cores já usam `light-dark()` em `:root`, então cores novas devem usar as variáveis (`--bg`, `--card`, `--ink`, `--mute`, `--line`, `--soft`) ou `light-dark()`. A abertura (`#intro`) continua escura nos dois modos.
- Conquista "Primeira semana" (`ICON.broto`, 7 dias): desenho novo de árvore pequena com galhos, copa balançando e quatro frutos vermelhos (antes era um broto com duas folhas). A ordem visual agora é semente, raízes, árvore com frutos.
- Revisão das 13 ilustrações de Gênesis e Êxodo (versículos conferidos com books/*.json, contas e escalas dos desenhos conferidas, layout medido com a fonte Outfit real): dez pragas, a frase dos magos agora cita a Bíblia Livre ("Dedo de Deus é este") e as bolinhas de "Israel poupado" ficam só nas pragas 4, 5, 7, 9 e 10, onde o texto diz isso (antes marcava da 4ª à 10ª); maná, os dois gômeres do 6º dia têm o mesmo tamanho dos outros e o jarro de comparação ficou na escala da garrafa de 2 L; arca da aliança, comparação da altura trocada para mesa de jantar (75 cm); tabernáculo, o átrio é "um pouco maior" que a quadra de futsal e a nota explica de onde vem a largura da tenda (Êx 26:22-23); sumo sacerdote, comparação do peitoral corrigida (quadrado de cerca de 21 a 22 cm); viagem de Abraão, rótulo "Egito" saiu de cima do Nilo.

## Atualização de 19/12/2026 (madrugada, a pedido do Roger)

- Abertura: o versículo fica cerca de 1,2 s a mais na tela (`out=tr+2.5` no script do `#intro`).
- Som do grifo mais sutil (`SOM.P.grifo`: 0,3 s, ganho 0,3, sem o clique agudo).
- Botão voltar: as telas de `SUBV` (notas, livros, pulpito, obj, busca, grifos, ilus, lembrete, cartas, sug, admsg, adm, ler, priv) recebem por JS um botão `.vbk` antes do título (no lembrete, `.vbk-in` dentro do cartão). `show` guarda em `backFrom[k]` de onde a pessoa veio; `voltar()` volta para lá com `navBk=true` (para não mexer em `menuFrom` e `cfgFrom`). Em Ler a Bíblia, com os capítulos abertos, o voltar mostra de novo a lista de livros. Tela nova dentro do menu: acrescentar o id em `SUBV`.
- Meu perfil reorganizado: cabeçalho; "Sobre mim" (`.pfab`: versículo de vida em `#pf-life` e `#pf-ab` com personagem e motivo, e data do batismo; o que falta vira botão que abre a seção certa, `data-pfx`); "Editar perfil" em quatro seções `details.pfx` que abrem uma de cada vez (Foto e fundo, Nome e apelido, Personagem favorito, Data do batismo), com resumo do valor atual (`pfx-s1` a `pfx-s4`, em `rPfAb`). Cada seção tem seu "Salvar" (`.pf-sv`, mesmo handler do antigo `#pf-save`, que deixou de existir).
- Modo pregação reorganizado: barra fixa de uma linha com o cronômetro (`#ptm`, compacto; pausar e encerrar como ícones), o botão do marca-texto (`.prg-cb`, mostra a cor atual e abre a paleta `.prg-pal` por cima do texto) e A-/A+. Fotos em faixa horizontal de 150 px. Abaixo do título, "Pregada N vezes · última em ...".
- Vezes que preguei: `x.reg=[{d:'AAAA-MM-DD', s:segundos, at}]` dentro do sermão (só no aparelho e no backup, sem Firestore). "Encerrar" no cronômetro, com pelo menos 1 minuto, pergunta "Encerrar e registrar" ou "Continuar pregando"; o tempo é `PT.min*60 - ptmLeft()` (pausas não contam). No editor do sermão, cartão "Vezes que preguei" (`#se-reg`, `drawReg`) com remover e registro manual (data e minutos, `#se-rd`, `#se-rm`, `#se-radd`). A lista de sermões mostra "pregado N vezes". `durTxt` formata o tempo.
- Lembrete à noite: horário das 18h às 4h59 põe a classe `noite` no `.lb` (`lbNoite`): fundo azul-noite, lua crescente, estrelas piscando, nuvens apagadas e subtítulo "Termine o dia na presença de Deus".
- Respostas às mensagens (MUDA O FIRESTORE): o admin responde na Caixa de mensagens e na aba Suporte das Notificações (`mgRespHTML`, botões `data-mgr`/`data-mgs`/`data-mgc`); grava `resp` (até 1.500) e `respAt` no próprio documento de `feedback` e marca como lida. O usuário busca as próprias mensagens com `query(where('uid','==',uid))` (`sgFetch`, `sgRows`; `query` e `where` foram acrescentados ao `window.FBX`) ao entrar, ao voltar para o app, a cada 3 min e ao abrir Enviar sugestão. Resposta nova soma no sininho (`respNovas`, vistas em `cig-resp` no localStorage) e aparece no topo das Novidades com "Ver resposta". Sem as regras novas, a lista do usuário continua vindo do histórico local (`cig-sug`) e o admin recebe aviso ao tentar responder. Regras novas em `tools/firestore.rules` (leitura do próprio feedback; update do admin com `status`, `resp`, `respAt`). Página Privacidade atualizada.

## Atualização de 19/12/2026 (madrugada, versão 20261219050032, a pedido do Roger), sem mudança no Firestore

- Versículo do dia (`.verse`): fundo continua `var(--sun)`, agora com textura sutil em camadas de `background-image` (grão por SVG `feTurbulence` em data URI, brilho no canto superior direito, faixas de luz em diagonal a 118° e sombra quente no canto inferior esquerdo). O card para os stories (canvas) não mudou.
- Botão Responder (Caixa de mensagens e aba Suporte, `mgRespHTML`): botão cheio na cor clara do tipo da mensagem (`.btn.mgr-o.t-elogio|t-sugestao|t-problema`: verde, azul e vermelho claros, texto escuro da mesma cor). O seletor precisa de `.btn.mgr-o` para vencer a regra geral `.btn`.
- Revisão das 10 ilustrações de Levítico, Números, Deuteronômio e Josué (censo, cama de Ogue, terra das tribos, festas, ofertas, Dia da Expiação, jubileu, acampamento, nazireu, cidades de refúgio). Os 37 versículos de `txt` conferem com books/*.json; contas do censo e do acampamento conferidas; layout medido com Outfit real, sem textos fora ou sobrepostos. Correções: festas (ressurreição no dia das Primícias passou a ser "para muitos intérpretes", e a nota explica o debate sobre "o dia seguinte do sábado", Lv 23:11); ofertas (a pele do holocausto ficava com o sacerdote, Lv 7:8; no pacífico, peito e coxa direita dos sacerdotes e carne comida no mesmo dia ou no seguinte, Lv 7:15-16, 31-34); cidades de refúgio (Quedes a Siquém passou de 105 para cerca de 100 km, a conta dá 103 km); Dia da Expiação (rótulo "Santo dos Santos" não encosta mais na borda).

## Novidades do sininho com prazo (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Atualizações do app (tipo `att`) ficam 20 dias no sininho; avisos continuam 60 dias.
- Corte em 30/12/2026 (`NV_CORTE`): a partir desse dia some tudo o que foi enviado antes, e 2027 começa sem novidades antigas.
- Quem abre o app pela primeira vez num aparelho (sem dados, sem novidades vistas e sem conta registrada, `NV_NOVO`) não vê as novidades que já existiam; a lista delas fica em `cig-nv-base`. Só aparecem as publicadas depois. Se a pessoa restaurar um backup da conta, ela é tratada como usuária antiga e passa a ver as novidades (`nvVelho`).

## Revisão das ilustrações de 2 Crônicas a Isaías (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas 11 ilustrações: mar de fundição, do exílio à volta, muro em 52 dias, 127 províncias, autores dos Salmos, salmo 119, vara e cajado, montes da Bíblia, autores de Provérbios, profetas na linha do tempo e Isaías 53. Versículos conferidos com a Bíblia Livre, medidas, contagens e layout com a fonte Outfit.
- Muro: Elul corrigido para "por volta de agosto e setembro" (estava setembro e outubro); portas com os nomes da Bíblia Livre (porta do Esterco e porta da Inspeção, no lugar de Monturo e Mifcade).
- Salmo 119: o salmo 117 é "dois antes", não "logo antes".
- Profetas: linhas um pouco mais espaçadas.

## Revisão das ilustrações de Jeremias, Ezequiel, Daniel, Jonas e Mateus (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas 12 ilustrações: caminho do exílio, rio de Ezequiel, templo de Ezequiel, estátua de Nabucodonosor, impérios, Jonas, genealogia 3 x 14, última semana, talento, Nazaré a Belém e Egito, objetos citados por Jesus e barco da Galileia. Os 40 versículos citados conferem com books/*.json; distâncias recalculadas; layout conferido com a fonte Outfit.
- Templo de Ezequiel: planta refeita em escala. O pátio interno estava desenhado com 200 côvados (o texto diz 100 x 100) e o templo com cerca de 150 côvados, parte fora do pátio. Agora: portões externos e internos de 50 côvados, pátio externo de 100, pátio interno de 100 com o altar no centro, templo de 100 a oeste e o edifício de Ez 41:12 no fundo.
- Jonas: Jope a Nínive passa a dizer "cerca de 900 km em linha reta" (antes dizia "por terra", o que contradizia a nota).
- Objetos citados por Jesus: três medidas de farinha "cerca de 22 a 40 litros, conforme a estimativa" (antes só 40 litros); nota explica que somam uma efa.
- Estátua: rodapé subiu 2 px para não sair do desenho.

## Revisão das ilustrações de Marcos, Lucas e João (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas 8 ilustrações: caminho de Emaús, mar da Galileia, casa do século I, multiplicação dos pães, moedas, Jerusalém no tempo de Jesus, sete sinais e Pedro. Os 27 versículos de `txt` e as frases entre aspas conferem com books/*.json.
- Jerusalém: o muro desenhado era o traçado posterior e deixava o Gólgota dentro da cidade, contra a tabela ("fora dos muros", Hb 13:12). Agora segue o segundo muro, que passa a leste do Santo Sepulcro; nota explica. Mapa estava esticado 1,28 vez na horizontal: escala leste-oeste corrigida. Comparação do Getsêmani cita João 18:1, Marcos 14:32 e Lucas 22:39 (João não diz "Getsêmani" nem "monte das Oliveiras").
- Mar da Galileia: mapa estava esticado 1,41 vez na horizontal (o lago parecia quase redondo); escala corrigida para 21 x 13 km. Nota usa "mar de Tibérias", como na Bíblia Livre (João 6:1).
- Pães: "12 cestos, um para cada discípulo" passou a "o mesmo número dos discípulos (o texto não diz quem ficou com cada cesto)"; o cálculo de "um pouco a cada um" agora cita João 6:7; "único milagre nos quatro Evangelhos" ganhou "além da ressurreição".
- Pedro: "Cornélio, o primeiro gentio" virou "gentios recebem o Espírito" (há quem conte o eunuco etíope de At 8); "primeiro sermão" virou "sermão no Pentecostes"; rótulo "Tu me amas?" saía pela borda direita.

## Perfil mais leve (19/12/2026, a pedido do Roger), sem mudança no Firestore

- "Sobre mim": só o versículo de vida mantém fundo colorido (laranja bem suave, com borda); personagem favorito e batismo passaram a fundo neutro (`--card` com borda `--line`). O bloco de fora perdeu a moldura (`.card.pfab` sem fundo, borda e padding).
- Caixas de números do topo (dias seguidos, maior sequência, leituras) em cinza neutro (`#f7f2ef` / `#2c2431`), sem o tom avermelhado do modo escuro.
- Corrigido o espaçamento: os cartões de personagem e batismo ficavam colados (`#pf-ab` agora é grid com gap de 10px).
- Regras escopadas em `#v-perfil`; a variável global `--soft` não mudou, então as outras telas ficam iguais.

## Perfil mais elegante (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Números do topo (dias seguidos, maior sequência, leituras) num bloco só, com divisórias finas; números em 24px; em tela estreita o rótulo quebra em duas linhas (`text-wrap:balance`), sem cortar.
- Cartões do perfil sem borda; no modo claro, sombra leve (`--pfsh`, `--pfsh2`). Cabeçalho também sem borda.
- Rótulos de "Sobre mim" em maiúsculas pequenas com espaçamento; só o do versículo de vida fica laranja, personagem e batismo em `--mute`.
- Versículo de vida: "Criar card" virou botão cheio arredondado (`.pfb`) e "Trocar versículo" botão só de texto (`.pfl`); mesmos `id` e `data-lp`.
- Tudo escopado em `#v-perfil`.

## Revisão das ilustrações de Atos, Romanos, Gálatas, Efésios, Hebreus e Apocalipse (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas 12 ilustrações: viagens de Paulo, Atos 1:8, povos do Pentecostes, crescimento da igreja, família dos Herodes, naufrágio até Malta, cartas de Paulo, fruto do Espírito, armadura de Deus, galeria da fé, sete igrejas e Nova Jerusalém. Os 35 versículos de `txt` conferem com books/*.json; distâncias recalculadas; layout conferido com a fonte Outfit.
- Naufrágio e viagens de Paulo: a rota passava por cima de Chipre e de Creta. Agora segue o texto: ao norte de Chipre (At 27:4), Cnido, Salmone e o sul de Creta até Bons Portos (At 27:7-8). Cesareia a Bons Portos passa a cerca de 1.400 km; total do naufrágio cerca de 3.100 km; viagem a Roma "pelo menos 3.100 km" e total das viagens "pelo menos 12.500 km". Rótulo "Mirra" virou "Mira", como na Bíblia Livre; rótulo de Sidom saiu de cima da rota.
- Herodes: a linha não chegava a Aristóbulo nem a Agripa II, e o quadro de Agripa I saía pela borda. "Pelo menos quatro pessoas chamadas Herodes" virou três (Herodes, o Grande, Antipas e Agripa I); o parentesco de Herodias vem de Josefo, não de Marcos 6:17.
- Cartas de Paulo: a ordem na Bíblia é cartas às igrejas e depois a pessoas, cada grupo mais ou menos por tamanho (Gálatas é menor que Efésios); 2 Timóteo também foi escrita na prisão (2Tm 1:8). Rótulos ganharam contorno para a linha não passar por cima do texto.
- Crescimento da igreja: "+3.000" virou "quase 3.000" (At 2:41); "mais de 25 vezes" virou "cerca de 25 vezes"; depois de At 6 Lucas não dá mais "números exatos".
- Armadura: a nota dizia "Paulo usa em Isaías 59:17"; agora diz que a imagem lembra Isaías 59:17, onde é Deus quem veste a armadura.
- Pentecostes: a Judeia, um dos 15 povos, faltava nos grupos da tabela. Sete igrejas: rótulo de Sardes encostava no círculo 6; Éfeso passou a "a cidade mais importante da província". Nova Jerusalém: altura "passaria de cinco vezes" a órbita da Estação Espacial (2.220 / 400 = 5,5).
- Hebreus 11 e fruto do Espírito conferidos, sem erros.

## Bíblia ilustrada na KJA: Gênesis a Números (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Nova estrutura `ILKJA`: para quem lê na KJA, a ilustração mostra os versículos da KJA (books-kja), com "· KJA" e o crédito da Abba Press no fim, e os ajustes de texto onde a ilustração dependia das palavras da Bíblia Livre. Fora da lista, tudo continua na Bíblia Livre. Se a KJA não carregar, a ilustração abre inteira na Bíblia Livre.
- Revisadas para a KJA as 20 ilustrações de Gênesis (arca de Noé, patriarcas, Abraão, filhos de Jacó, de 70 a 600 mil, José), Êxodo (dez pragas, Moisés 3 x 40, maná, arca da aliança, candelabro, tabernáculo, vestes do sumo sacerdote), Levítico (ofertas, Dia da Expiação, festas, jubileu) e Números (censo, acampamento, nazireu). Todos os números do censo e do acampamento conferem na KJA.
- Ajustes: citações de Gn 6:16, 5:24, 29:35, 50:20, Êx 8:19, Lv 16:29, 25:23, Lc 4:19 e 2Cr 36:21 na forma da KJA; "Maalaleel" no desenho dos patriarcas; "Feridas" na sexta praga; "ômer" e "efá" no maná; arca da aliança e tabernáculo com as medidas em metros que a KJA dá (com os côvados entre parênteses); candelabro com os 35 kg da KJA; pedras do peitoral na ordem da KJA (rubi, topázio e berilo...); "Turbante e flor" e "Colete" nas vestes; "Pentecoste" e "Abibe" nas festas, com nota de que a KJA não traz "o dia seguinte ao sábado" em Lv 23:11; "Estevão" em Moisés 3 x 40; cabelo e barba de Samuel (1Sm 1:11) no nazireu.
- Festas (nas duas traduções): os rótulos passaram para cima das linhas; a linha das Primícias cortava "Pães ázimos".

## Bíblia ilustrada na KJA: Deuteronômio a Rute (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas para a KJA 7 ilustrações: cama de Ogue (Dt 3), terra das tribos e cidades de refúgio (Js), ciclo dos juízes, os 300 de Gideão e Sansão em Gaza (Jz) e de Rute a Davi (Rt). Todos os números dos juízes e de Gideão conferem na KJA.
- Ajustes: cama de Ogue com as medidas em metros da KJA e nota sobre "sarcófago" e "cama mortuária"; "Otoniel" no gráfico dos juízes; citações de Dt 19:3, Jz 7:12, 15:20 e 21:25 na forma da KJA; Sansão leva "a porta da cidade, os dois batentes e as trancas" (rótulo "Porta e batentes"); nota de Rute sobre "Arão" em Mateus 1:3-4.

## Bíblia ilustrada na KJA: 1 Samuel a Ester (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas para a KJA 11 ilustrações: Golias e Davi (1Sm), templo de Salomão, reino dividido, trono de Salomão e Elias (1Rs), túnel de Ezequias (2Rs), mar de fundição (2Cr), do exílio à volta (Ed), muro em 52 dias (Ne) e 127 províncias (Et). Nomes de reis, lugares e datas conferem na KJA.
- Ajustes: Golias com os 2,90 m, 60 kg e 7,2 kg da KJA; templo e mar de fundição com as medidas em metros e litros da KJA, côvados e batos entre parênteses; "touros" no lugar de "bois" (2Cr 4:4); Elias "debaixo da giesta" e o "sussurro de brisa suave e tranquilo" (1Rs 19:12); citação de 1Rs 10:21 no trono; portas de Neemias 3 com os nomes da KJA (do Lixo e das revistas e inspeções); Ester 8:9 na forma da KJA e nota sobre "Etiópia" por Cuxe.

## Bíblia ilustrada na KJA: Jó a Daniel (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas para a KJA 12 ilustrações: quem escreveu os Salmos, salmo 119, vara e cajado e montes (Sl), quem escreveu Provérbios (Pv), profetas na linha do tempo e Isaías 53 (Is), caminho do exílio (Jr), rio e templo de Ezequiel (Ez), estátua de Nabucodonosor e impérios (Dn). A numeração de versículos é a mesma nas duas traduções nesses livros.
- O texto da KJA usado no app não traz os títulos dos Salmos nem os nomes das letras do salmo 119: as notas explicam isso e, em "Quem escreveu os Salmos", o versículo citado ficou só Sl 72:20.
- Ajustes: rio de Ezequiel com os 500 m por medição da KJA (desenho e tabela); templo de Ezequiel e estátua com os metros da KJA e "varas de medição" em Ez 42:20; Isaías 53 com "transpassado" e "criminosos" (desenho e tabela); Provérbios com "servos de Ezequias" e "rei de Massá"; vara e cajado com "atiradeira e bornal" e Lv 27:32; Gn 8:4 "montanhas de Ararate"; versículo 105 do salmo 119 na forma da KJA.

## Bíblia ilustrada na KJA: Jonas e Evangelhos (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas para a KJA 15 ilustrações: Jonas; genealogia 3 x 14, Nazaré a Belém e Egito, objetos citados por Jesus, barco da Galileia, talento e última semana (Mt); mar da Galileia, casa do século I, multiplicação dos pães e moedas (Mc); Emaús (Lc); Jerusalém no tempo de Jesus, sete sinais e Pedro (Jo). A numeração de versículos é a mesma nas duas traduções.
- Ajustes: "candeia" e "velador" (Mt 5:15) no desenho e no texto; "durante a noite" (Mt 2:14); "estáter" (Mt 17:27) e "tudo quanto possuía" (Mc 12:44); multiplicação com "5 mil homens", como a KJA traduz Mc 6:44, e o "rapaz" de Jo 6:9; Emaús e última semana com as distâncias e horas que a KJA já converte; "vale de Quidrom", "olival" e "Calvário" em Jerusalém; sete sinais com Jo 2:11 e 20:31 na forma da KJA (também no desenho); Pedro com "pescadores de homens" e "Pentecoste"; casa do século I e moedas com notas sobre o grego ("telhas", "dois leptos").

## Bíblia ilustrada na KJA: Atos a Apocalipse, conclusão (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Revisadas para a KJA as 12 últimas ilustrações: viagens de Paulo, família dos Herodes, Atos 1:8, povos do Pentecostes, crescimento da igreja e naufrágio (At); cartas de Paulo (Rm); fruto do Espírito (Gl); armadura de Deus (Ef); galeria da fé (Hb); sete igrejas e Nova Jerusalém (Ap). Com isso, as 77 ilustrações estão em `ILKJA`.
- Ajustes: "Estevão", "confins da terra" (também no desenho) e "sem o mínimo impedimento" em Atos 1:8; "Pentecoste" no título dos povos e no crescimento da igreja, com "cerca de 3.000" (At 2:41) e as frases de At 5:14 e 6:7 na forma da KJA; "Mirra" e "Potéoli" no mapa do naufrágio; fruto do Espírito com as 15 obras da carne da KJA (que segue os manuscritos sem "adultério" e "homicídios") e Gl 5:23 no desenho; armadura com "em volta da cintura a verdade", "proteção do Evangelho da paz" (desenho e tabela) e "em todas as circunstâncias"; Hb 12:1 na forma da KJA; Nova Jerusalém com os 2.200 km e 65 m da KJA e nota de que a KJA traduz o muro como altura.
- Teste final: as 77 ilustrações abertas no navegador nas duas traduções, sem erros; na KJA todos os versículos vêm da KJA e na Bíblia Livre todos da Bíblia Livre.

## Lembrete de dia (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Tela do lembrete (`#v-lembrete`): de dia o fundo virou céu azul (classe `dia` em `.lb`); amanhecer das 5h às 7h59 (`aurora`) e fim de tarde das 16h às 17h59 (`poente`) com degradês quentes; das 18h às 4h59 continua a noite (`noite`). Feito em `lbNoite`.
- De dia: o círculo laranja de destaque (`lb-o`) some, o halo do sol (`lb-halo`) fica claro, os campos de dia e hora viram vidro azul-escuro e os textos ganham sombra leve para leitura sobre o céu.

## Trava da leitura, plano ajustado por capítulos e ajustes de layout (19/12/2026, a pedido do Roger)

- Trava de leitura: "Concluí esta leitura" só funciona depois de rolar até o fim do texto (`gtFim`) e de um tempo mínimo com a leitura aberta e a tela visível (30 s por capítulo, até 4 min; `GT`, `gtMin`, `gtBtn`, `gtWhy`). O botão mostra "Leia até o fim para concluir" e "Concluir em m:ss". O tempo fica guardado por leitura durante a sessão (`GTM`).
- Dias futuros: a partir de 1º/1/2027 não dá para concluir dia do plano depois de hoje (`podeDia`); pode ler, mas conclui só no dia. No período de teste (dezembro de 2026) não há esse bloqueio.
- O "Marcar como lido" da tela Hoje saiu: o botão só aparece como "Lido ✓" (para desmarcar). O quadradinho do Plano e das pendentes abre a leitura (`chkDia`). Desmarcar continua livre. Texto do tour ajustado.
- Plano ajustado (entrada depois de 1º/1 ou "Distribuir até 31 de dezembro"): agora divide os capítulos que faltam por igual entre os dias até 31/12 (peso de cada capítulo = 1/capítulos do seu dia no plano), em vez de juntar dias inteiros do plano no começo. Ex.: entrada em 1º/2 dá 3 ou 4 capítulos por dia (uns 16 min) até dezembro. `S.aj.hj.cs` guarda os capítulos do dia; `S.aj.rc` os capítulos lidos de dias do plano ainda incompletos; um dia do plano entra em `S.read` (10 XP) quando todos os seus capítulos foram lidos (`ajMark`, `ajPendC`, `ajInfo`, `labelC`, `openDay(i,null,cs)`). `setReadL` ganhou o terceiro parâmetro `f` para registrar o dia da sequência sem dia do plano completo. Simulado para entradas nos dias 15, 32, 152 e 301: todos terminam em 31/12 sem sobras.
- Firestore: nova condição em `members` limitando `leituras` aos dias passados desde 1º/1/2027 + 2 (antes disso, sem limite). O progresso de cada pessoa fica no aparelho e no backup compactado, então a regra protege o número do painel. Regras completas em `tools/firestore.rules` (precisam ser coladas no console).
- Layout: campos do lembrete à noite em vidro azulado; selos e sequências bloqueados com mais contraste; temas da Pesquisa em duas colunas com seta (`.tm-g`); Ler a Bíblia com Antigo e Novo Testamento divididos pelas 10 divisões de `GRUPOS`, com a cor de cada uma (`.lr-tt`, `--gc`).

## Perfil: cartão "Complete seu perfil" (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Em "Sobre mim", os avisos tracejados "Escolha seu personagem favorito" e "Informe a data do seu batismo" saíram. No lugar, quando falta algo, aparece um cartão só (`.pfab-c`, em `rPfAb`) com anel de progresso (ex.: 2/4), a lista do que falta (foto, nome e apelido, personagem favorito, data do batismo) e toque que abre o primeiro item que falta. Preenchidos, personagem e batismo continuam aparecendo como cartões.

## Atualização de 19/12/2026 (manhã, a pedido do Roger), sem mudança no Firestore

- Vidas da sequência (`S.vd`, funções `vd*` logo depois de `streak`): até 3 vidas por pessoa. Se ficou só ontem sem ler e tinha 2 dias seguidos ou mais até anteontem, `greet2` mostra "Sua sequência está em risco" (`vdAsk`) com "Usar uma vida" e "Agora não". O card `#h-vd` na Hoje continua oferecendo a vida durante o dia e, em uso, mostra o progresso ("1 de 2 leituras", ou capítulos no plano ajustado) com "Ler agora" (`vdAbrir`).
- Regra: duas leituras do plano concluídas no mesmo dia (`S.vd.hj` registra os dias do plano concluídos hoje). No plano ajustado, a leitura de hoje fica dobrada (`vdAjExt` acrescenta capítulos com o mesmo peso). Ao concluir, `vdFim` coloca ontem em `S.days`, desconta a vida e mostra "Sequência mantida!" e a conquista de sequência que tiver passado. Só cobre 1 dia, só no dia seguinte; se passar da meia-noite, nada é descontado.
- Recupera 1 vida a cada 30 dias seguidos (`vdRec`), até 3. `reset27` volta para 3 em 1º/1/2027.
- Corações no card da sequência (`#s-vd`); com a vida oferecida ou em uso, o card mostra a sequência que está em risco. Conquistas ganhou o indicador "Vidas".
- Fica no aparelho e no backup Google; nada no Firestore.

## Ouvir a leitura (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Botão "Ouvir a leitura" (`#ou-go`) abaixo da escolha da tradução, na leitura do dia e na leitura livre. Usa a voz do próprio aparelho (`speechSynthesis`), sem arquivos de áudio e sem servidor; prefere voz pt-BR (Luciana no iPhone, Google no Android).
- Lê versículo por versículo (`ouFila`, `ouFala`), anuncia o capítulo ("Primeiro Samuel, capítulo 3", "Salmo 23"), troca palavras em maiúsculas como SENHOR por "Senhor" (`ouLimpa`), destaca o versículo lido (`.ou-cur`) e rola junto. Começa do primeiro versículo visível na tela.
- Barra fixa embaixo (`#ou-bar`): velocidade 0,8x, 1x, 1,2x e 1,5x (`cig-ou-r` no localStorage), versículo anterior, play/pausa, próximo e fechar. Tela acesa com Wake Lock enquanto toca.
- Só na Bíblia Livre: na KJA o botão fica apagado e avisa para trocar a tradução (a KJA aguarda aprovação da Abba Press).
- Pausa quando a tela apaga ou o app sai da frente (no iPhone a voz para de qualquer jeito); ao voltar, avisa para tocar no play. Trocar de tradução, de capítulo ou fechar a leitura encerra o áudio (`MutationObserver` em `#sh-text`, `ouStop` em `closeDay`).
- A trava de leitura não mudou: ao fim do áudio a tela rola até "Concluí esta leitura" e valem as mesmas regras (fim do texto e tempo mínimo).

## Correção nos grifos (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Ao trocar a cor de um versículo já grifado, a tela removia só as classes `hl-y`, `hl-g` e `hl-b`; com roxo, rosa, vermelho ou laranja a cor antiga ficava até reabrir a leitura. Agora remove as 7 (`Object.keys(HLC)`, no clique de `#vsm .sw`). Os dados salvos já estavam certos.

## Voz do narrador (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Configurações (engrenagem), card "Voz do narrador" (`#vz-card`) logo depois da tradução: lista as vozes em português do aparelho (Brasil primeiro, depois Portugal), com a qualidade (Aprimorada ou Premium) quando o nome ou o voiceURI indica, e um botão Testar que lê Gn 1:1 na velocidade escolhida.
- Opção "Automática" (padrão): prefere a voz de melhor qualidade e, entre as iguais, Luciana ou Google. A escolha fica em `cig-ou-vz` (voiceURI), só no aparelho. Mudar a voz durante o áudio troca na hora.
- O navegador não informa o gênero da voz, então não há "Feminina/Masculina": aparecem os nomes. Texto de ajuda para baixar vozes no iPhone (Ajustes, buscar "Vozes", Português (Brasil), voz Aprimorada).
- `ouFala` usa o idioma da voz escolhida (pt-BR ou pt-PT). Novidade no sininho.

## Ouvir a leitura também na KJA (19/12/2026, a pedido do Roger), sem mudança no Firestore

- A narração passou a funcionar na KJA (`OU_KJA=true`). Lê o texto da KJA versículo por versículo, sem os títulos de seção (`h5.kt`). Com `OU_KJA=false`, volta o aviso para trocar para a Bíblia Livre.
- O item de Novidades "Ouça a leitura do dia" foi ajustado para dizer Bíblia Livre e KJA.
- 19/12/2026: as vidas saíram da grade de números da aba Conquistas e foram para uma faixa no topo (`#c-vd`, antes dos atalhos Nível, Sequência, Livros, Selos), com "Vidas", "X de 3", três corações (`vdHearts`, cheio = disponível, vazio = usada) e uma linha de apoio ("Protegem sua sequência", "+1 a cada 30 dias seguidos" ou "Vida em uso: termine hoje"). Tocar abre a explicação (`vdComo`). Rótulo para leitor de tela com o número de vidas. Sem mudança no Firestore.
- 19/12/2026: nova aba Conquistas. Cartão principal (`#c-lvl`, classe `cq-hero`, fundo na cor do nível `--lc`) com nível, barra de XP, vidas (`#c-vd`, agora dentro do cartão) e a tabela de XP recolhida em "Como ganhei meu XP" (`details.cq-xp`, estado em `cqXpOpen`). Números em 3 colunas compactas (`.cq-kpi`, zeros apagados, rótulos curtos em `CQ_KL`: Recorde, Objetivos). Sequência e Livros com cartão "Próxima meta" (`#c-snx`, `#c-mnx`, `.cq-nx`) e conquistas em 3 colunas (`.cq-bd`); tocar numa conquista de sequência abre o versículo (`data-cqm`). Selos em 5 colunas, nomes longos com hifenização (`CQ_NM`), divisões recolhíveis com toque (`data-cqg`, `cqGrpOpen`), todas abertas por padrão. Atalhos continuam logo abaixo do título. Sem mudança no Firestore.
- 19/12/2026: Conquistas: medalhas de livros abrem explicação ao tocar (`data-cql`, meta, quantos livros marcados como Lido em Meus livros, desenho da medalha no aviso). Em telas com menos de 360 px (iPhone SE de 1ª geração), selos em 4 colunas para os nomes não vazarem. Testado em 320, 375 e 390 px.

## Aviso do modo silencioso ao ouvir no iPhone (19/12/2026, a pedido do Roger), sem mudança no Firestore

- No iPhone, a voz do navegador (`speechSynthesis`) não sai com o modo silencioso ligado, e um app da web não consegue saber se ele está ligado. Ao tocar em "Ouvir a leitura" no iPhone/iPad (`ouIOS`), abre o aviso `#ou-av` ("Tire o celular do silencioso"); o X fecha o aviso e já inicia o áudio (`ouIni`, o toque no X vale como gesto para o iOS liberar a voz). Aparece a cada vez que o áudio começa do zero (não ao retomar pelo play da barra). No Android não aparece.
- 19/12/2026: o aviso do silencioso ganhou a caixa "Não mostrar de novo" (`#ou-av-n`, grava `cig-ou-sil` só no aparelho ao tocar no X).

## Explicação na aba Pregações (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Em Púlpito › Pregações, texto acima de "+ Registrar pregação" (`.pr-exp`): a aba serve para guardar o dia, o local e a mensagem pregada, formando o histórico do ministério.

## Enviar sugestão de cara nova (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Tipo escolhido por ícone e cor (lâmpada azul, alerta vermelho, coração verde, as mesmas cores das etiquetas), dica do campo por tipo, contador "N / 1.500", Enviar apagado até 3 caracteres, campo menor que cresce ao digitar, textos do topo e do nome juntados numa linha, animação "Mensagem enviada".
- Histórico compacto: etiqueta, data, status (Enviada, Lida, Respondida) e a primeira linha; toque abre o texto e a resposta. Leitura do próprio documento e resposta do Roger já existiam nas regras, então nada muda no Firestore.

## Passo a passo atualizado e vídeo de apresentação retirado (19/12/2026, a pedido do Roger), sem mudança no Firestore

- `TOUR` passou a 8 passos: leitura do dia (trava de conclusão e Ouvir), versículos (tradução, grifos, card, anotações), Bíblia ilustrada, sequência e vidas (com plano ajustado), Conquistas e retrospectiva, Carta para mim, Jejum/Púlpito/menu (com registro de pregações e Enviar sugestão), lembrete, backup e oração de quarta.
- Vídeo de apresentação retirado (mostrava telas antigas): saíram `playVid`, `vidVisto`, `cig-vid27`, a tela `#iv` e os arquivos `videos/apresentacao.mp4` e `.jpg`. "Como usar o app" abre direto o passo a passo.
- 19/12/2026: botões de tipo do Enviar sugestão com ícone e nome centralizados (altura 84 px, respiro interno). Ajuste de layout da mesma tela, sem item novo em NOVIDADES.

## Título e voltar fixos (19/12/2026, a pedido do Roger), sem mudança no Firestore

- `.vbar` ficou fixa no topo ao rolar (telas do menu, Configurações, Novidades e o próprio menu), largura total com fundo da tela e sombra leve só depois de rolar (`body.stk`). Perfil continua com a barra normal.

## Sermões coloridos e novidades por 10 dias (19/12/2026, a pedido do Roger), sem mudança no Firestore

- Cada sermão ganhou cor (`x.cor`, 7 cores dos grifos, escolha em `#se-cor`; sem escolha, automática pela ordem de criação). Card `.srm2` com faixa, fundo suave e etiqueta na cor, título maior, tópicos, "pregado N vezes", data e botão Pregar. Rascunho em cinza.
- Novidades: atualizações e avisos ficam 10 dias no sininho (antes 20 e 60).

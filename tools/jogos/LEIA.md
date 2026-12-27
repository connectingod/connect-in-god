# Imagem do Connect Play

`controle.c` desenha o controle (formas matemáticas e caminhos de luz, sem modelo de marca) e `monta.py` tira o grão e acerta os tons.

1. Passar `icon.png` para cinza, 256 x 256, um byte por ponto (letras claras, cruz e círculo em tom médio, fundo quase preto): `icone.gray`.
2. `gcc -O3 -march=native -ffast-math controle.c -o controle -lm -lpthread`
3. `./controle 1040 760 300 icone.gray f.rgba` (cerca de 3 minutos; com 24 amostras, 2 segundos, para prova). Os três números opcionais no fim são os ângulos.
4. `python3 monta.py f.rgba 1040 760 f.png`, recortar pela transparência, reduzir para 680 px de largura e salvar em `jogos/controle.webp` (qualidade 82).

Versão colorida, usada com a área aberta (`jogos/controle-cor.webp`, 27/12/2026): um canal por vez, com o ícone daquele canal em cinza (`i0.gray` vermelho, `i1.gray` verde, `i2.gray` azul): `CANAL=0 ./controle 1040 760 200 i0.gray f0.rgba`, depois 1 e 2; `python3 monta-cor.py f0.rgba f1.rgba f2.rgba 1040 760 f.png`; mesmo recorte e tamanho. As cores ficam em `COR`.

# Jogos do Connect Play

Cada jogo é uma página de `jogos/`, sozinha (HTML, CSS e JS num arquivo), baixada só no toque e aberta em `#jg-sh` por `jgAbre('<nome do arquivo sem .html>')`.

- O app passa `window.CIGJ` à página: `persV` (versão das imagens de `personagens/`), `som()` (interruptor Sons do app), `pronto()` (tira o Abrindo; sem ele, vem o aviso de falha), `fecha()`, `tres(chave)` (personagem em 3D por cima do jogo) `ler(livro 0 a 65, capítulo)`, que fecha o jogo e abre a leitura, `fim(tema, pontos)`, chamado uma vez no fim da partida e **antes** de o jogo guardar o recorde (devolve o que mudou no nível, no ranking e nos prêmios), e `abre('pre'|'rk')`, que fecha o jogo e mostra os Prêmios ou o Ranking. Fora do app, a página só mostra que o jogo não está aberto. Ela define `fim3d()`, chamada ao fechar, para soltar o som.
- O X é do app (`#jg-x`): deixar livre o canto de cima, à direita, 56 px. As margens do iPhone também são do app: dentro da página, `safe-area` vale zero.
- Progresso em `cig-jogos`, uma chave por jogo (`qse` é o Quem sou eu?) e `cp` para a área, só no aparelho. Quem grava relê antes e muda só a sua chave. Antes de abrir a todos: levar para `S` e o backup (`clCobre`), senão some ao reinstalar no iPhone.
- Pontos separados do XP. Sem relógio e sem contato entre pessoas.
- Texto da Bíblia: só Bíblia Livre, com trecho exato. A KJA depende de perguntar à Abba Press.

## Nível, prêmios e ranking (27/12/2026, na prévia)

Código no index.html, de `CP_T` até `cpRk`; estilo no último bloco (`cp-`, `ph-md`, `ph-cp`).

- Total: soma do melhor resultado de cada tema, em qualquer modo: até 300 por partida no fácil, 400 no médio e 500 no difícil. Jogo novo deve usar os mesmos tetos. Repetir só soma a diferença, se melhorar. Fora do XP.
- Nível (`cpNv`): 150 pontos para o 2, e cada um pede 50 a mais que o anterior (350, 600, 900, 1.250...). Só número, sem nome nem medalha. Os seis temas do Quem sou eu? chegam ao 9; oito jogos com seis temas, ao 29.
- Prêmios: tema completo dá o emblema (`cpEmb`, seis lados) e a moldura da foto (`cpMold`), mostrados no perfil por `cpPerfil`. Na prévia, tema completo é descobrir todos os personagens dele, em qualquer modo. Desenhos em `CP_EM` e `CP_MO`: patriarcas, tenda; Egito a Canaã, mar aberto; reis, coroa; Provas de Fé, grande peixe; Perto de Jesus, barco; Igreja Primitiva, fogo. A moldura não vai para os comentários.
- Ranking: melhor resultado de cada tema na semana, de domingo a sábado (`cpSem`, `cp.sem`). Aparece só quem participa (`cp.rk`), com @, nível e pontos; dez primeiros e a linha da pessoa. `CP_EX` são pessoas inventadas.
- Ver tudo liberado (`cp.ex`): exemplo com os dois temas completos, só na tela; não muda o progresso.
- Tema novo: entra em `CP_T` (iguais aos personagens de `T`, no jogo), `CP_EM` e `CP_MO`.

## Quem sou eu? (`jogos/quem-sou-eu.html`)

- `P`: um personagem por chave de `personagens/` (`n` nome, `s` sexo, `c` cor do fundo, `v` trecho e referência, `p` seis pistas, da mais difícil para a mais fácil, com a referência, e `o`, observação opcional que aparece em Onde a Bíblia conta isso). Desde 27/12/2026 são os 41 personagens em 3D do app, em seis temas. Personagem sem boneco não entra: precisa ser esculpido antes (`tools/personagens`). `T`: temas, com os personagens (`L`) e os outros nomes que aparecem como opção (`m`, `f`).
- Partida de cinco, primeiro quem ainda não foi descoberto. Cada pista a mais e cada erro baixam o valor. A silhueta fica mais nítida a cada pista.
- Modos (`MOD`, 27/12/2026, pedido do Roger): fácil, 3 pistas (da 4ª à 6ª), 4 nomes e 60, 40, 20; médio, 5 pistas (da 2ª à 6ª), 6 nomes e 80, 65, 50, 35, 20; difícil, 5 pistas (da 1ª à 5ª, sem a que entrega), 8 nomes, 100, 80, 60, 40, 20 e silhueta escondida nas duas primeiras. Estrelas com 20%, 50% e 80% do máximo. O modo escolhido fica em `m`, o do recorde em `bd`. Partida parada fica em `R` e volta em Continuar.
- Personagem ou pista nova: rodar `python3 tools/jogos/confere.py -v`, que confere o trecho com `books/` e mostra os versículos de cada pista para ler. Da 4ª à 6ª, a pista só pode servir para aquele personagem, entre todos os nomes do tema (o fácil começa na 4ª). O verificador também confere os temas com `CP_T` e se os nomes das opções existem na Bíblia Livre.
- Teste: `tools/testes/jogos.py`.

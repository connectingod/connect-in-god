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

- Total: soma do melhor resultado de cada tema, até 500 por partida em qualquer jogo. Repetir só soma a diferença, se melhorar. Fora do XP.
- Nível (`cpNv`): 150 pontos para o 2, e cada um pede 50 a mais que o anterior (350, 600, 900, 1.250...). Só número, sem nome nem medalha. Dois temas de um jogo chegam ao 5; oito jogos com dois temas, ao 16.
- Prêmios: tema completo dá o emblema (`cpEmb`, seis lados) e a moldura da foto (`cpMold`), mostrados no perfil por `cpPerfil`. Na prévia, tema completo é descobrir os sete personagens. A moldura não vai para os comentários.
- Ranking: melhor resultado de cada tema na semana, de domingo a sábado (`cpSem`, `cp.sem`). Aparece só quem participa (`cp.rk`), com @, nível e pontos; dez primeiros e a linha da pessoa. `CP_EX` são pessoas inventadas.
- Ver tudo liberado (`cp.ex`): exemplo com os dois temas completos, só na tela; não muda o progresso.
- Tema novo: entra em `CP_T` (iguais aos personagens de `T`, no jogo), `cpEmb` e `cpMold`.

## Quem sou eu? (`jogos/quem-sou-eu.html`)

- `P`: um personagem por chave de `personagens/` (`n` nome, `s` sexo, `c` cor do fundo, `v` trecho e referência, `p` cinco pistas, da mais difícil para a mais fácil, com a referência). `T`: temas, com os personagens (`L`) e os outros nomes que aparecem como opção (`m`, `f`).
- Partida de cinco, primeiro quem ainda não foi descoberto. Vale 100 na primeira pista; cada pista a mais e cada erro tiram 20. A silhueta fica mais nítida a cada pista (`NEV`). Partida parada fica em `R` e volta em Continuar.
- Personagem ou pista nova: rodar `python3 tools/jogos/confere.py -v`, que confere o trecho com `books/` e mostra os versículos de cada pista para ler. A pista não pode ser verdadeira para outra opção do mesmo tema a partir da terceira.
- Teste: `tools/testes/jogos.py`.

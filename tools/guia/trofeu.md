# Troféu da Bíblia completa

Ler antes de mexer no troféu, na estante dele, na janela dos 66 livros ou no que acontece quando a pessoa termina a Bíblia e começa de novo. Pedido do Roger de 1º/1/2027: a conquista mais bonita e mais importante do app.

## Como funciona

- Cartão `#c-bib` em Conquistas, logo abaixo do nível (`rBib`), e janela `#bib-sh` (`rBibSh`, `bibAbre(n)`). O código fica antes de `rConq`; o estilo, no último bloco `<style>` (classes `bb-`).
- **Antes de terminar:** o troféu aparece apagado e se enche de ouro de baixo para cima, conforme os capítulos lidos (`t.p`). A etiqueta mostra quantos dos 66 livros já foram.
- **Tamanho (2/1/2027):** enquanto não há nenhum troféu ganho, o cartão é baixo (`.bb-c`, troféu à esquerda e texto à direita). A partir do primeiro, a estante grande (`bbLinha`).
- **Na tela Hoje (2/1/2027, pedido do Roger):** o mesmo troféu aparece no Meu 2027 (`#k-bib`, desenhado em `kAnel` com `bbMini`), ao lado do anel dos dias. Mostra sempre o progresso de verdade (`bibItens(1)`), mesmo com o exemplo do administrador ligado, e o toque abre a janela dos 66 livros. A madeira estica só na largura, e o troféu aparece inteiro em qualquer tamanho de cartão: antes, o alto da taça saía cortado (corrigido no mesmo dia, a pedido dele).
- **Ao terminar:** `bibMarca`, chamada em `setReadL`, guarda o troféu, e a última janela da comemoração é a dele (com papel picado). Um troféu por leitura completa, com o número da vez na placa e a data na etiqueta. Dois por prateleira; de cinco em diante, três.
- **Tocar no troféu:** janela com a data, os dias de leitura e os 66 selos daquela leitura, cada um com o dia em que o livro foi concluído.
- Desmarcar uma leitura recolhe o troféu da leitura em andamento; marcar de novo devolve, com a data do dia.
- Dezembro de 2026 (teste) não dá troféu, e `reset27` limpa tudo.
- O administrador vê, no cartão, Meu progresso, 1 troféu e 3 troféus (`bbEx`): exemplo que não grava nada.

## O que fica guardado (em `S`, no backup)

- `S.bib = [{n, ini, d, dl, b}]`: número da leitura, primeiro dia, dia em que terminou, dias de leitura (sem os cobertos por vidas) e a data de cada livro. Não se apaga. Entra em `clCobre`.
- `S.bkd = {livro: data}`: livros concluídos na leitura em andamento. Começou em 1º/1/2027, antes de alguém terminar o primeiro livro.
- `S.volta`: número da leitura em andamento (vazio = 1).

## Começar a Bíblia de novo

Em 2027 ninguém termina antes de 31/12, porque o plano não deixa adiantar dias. Por isso o recomeço fica para o app de 2028 (ou para os planos de 6 e 3 meses, se vierem antes). O que já está pronto: basta somar 1 em `S.volta` e esvaziar `S.read`, `S.bkd` e `S.aj`. Os selos voltam apagados, o cartão mostra "2ª leitura" com o troféu seguinte apagado, e o primeiro continua com os 66 livros e as datas. O teste faz esse caminho. Falta decidir: o que acontece com o XP e o nível (ver `claude/niveis-2028.md`, do projeto), com os livros da Bíblia na estante de Meus livros e com quem chegar a 31/12 sem terminar.

## Imagens

`trofeu/` na raiz: `trofeu.webp`, `trofeu-apagado.webp` e `nicho.webp` (a madeira). Feitas em 3D por `tools/trofeu/trofeu.py` (Blender por código, `pip install bpy`) e convertidas por `imagens.py`. Antes: copiar `icon.png` como `/tmp/tf/logo.png` e uma letra com serifa como `/tmp/tf/serif.ttf` (usada a Cinzel 700, do pacote npm `@fontsource/cinzel`). `python3 trofeu.py trofeu 1000 220`, `python3 trofeu.py nicho 1000 140`, `python3 imagens.py`. Ao trocar uma imagem, subir `BIB_V`. Número e data são texto por cima: as posições vêm da linha `MED` que o script mostra. Se a logo do app mudar, refazer. As imagens grandes só são baixadas ao abrir Conquistas, e o `sw.js` guarda a cópia. A tela Hoje usa cópias menores, `trofeu-p.webp` e `trofeu-apagado-p.webp` (300 x 294) e `nicho-p.webp` (450 x 432): refazer junto, reduzindo as grandes.

Teste: `tools/testes/trofeu.py`. Conferido também no motor do Safari.

# Connect in God 2027 – guia técnico para continuar o trabalho

Leia este arquivo inteiro antes de mexer no app. O resto do guia foi dividido por assunto em 1º/1/2027, a pedido do Roger, para cada conversa ler só o que a tarefa pede.

## O que ler para cada tarefa

| Vai mexer em | Leia |
|---|---|
| Desenho de telas, janelas, menu, perfil, painel, cards | `tools/guia/telas.md` |
| Leitura do dia, plano, vidas, XP, níveis, virada, Ouvir, sons | `tools/guia/leitura.md` |
| Cartas, Meu secreto, Púlpito, anotações, objetivos, grifos, estante | `tools/guia/meu-espaco.md` |
| Troféu da Bíblia completa, recomeço da leitura | `tools/guia/trofeu.md` |
| Bíblia ilustrada, em 2D ou 3D | `tools/guia/ilustracoes.md` |
| Vídeos, capas, anúncios, passo a passo | `tools/guia/videos.md` |
| Login, backup, comentários, painel, avisos, oração, Firestore | `tools/guia/banco.md` |
| `sw.js`, abertura com internet fraca ou sem internet | `tools/guia/rede.md` |
| Personagens favoritos no app | `tools/guia/personagens.md` |
| Esculpir personagem novo (Quem sou eu?) | `tools/personagens/LEIA.md` e, no projeto, `claude/quem-sou-eu-personagens.md` |
| Connect Play: jogos, nível, pontos | `tools/jogos/LEIA.md` e `tools/guia/pendencias-jogos.md` |
| Connect Play: ranking, conquistas, loja, quarto | `tools/connect-shop/LEIA.md` e `tools/guia/pendencias-jogos.md` |
| Jornada e avatar | `tools/jornada/LEIA.md` e `tools/avatar/LEIA.md` |
| Testes | `tools/testes/LEIA.md` |

Antes de sugerir ideia nova, cobrar conferência do Roger ou retomar algo parado: `tools/guia/pendencias.md`. O histórico está no `CHANGELOG.md`: consultar só o trecho que a tarefa pedir.

Ao mudar uma função, atualizar o arquivo do assunto dela. Este aqui só muda quando a mudança vale para o app inteiro. Assunto novo ganha arquivo próprio em `tools/guia/` e uma linha na tabela.

## Sobre o projeto e o dono

- App web de leitura bíblica anual, o "Connect in God 2027", criado por **Roger Oliveira**, líder de jovens. Começou para o grupo de jovens da igreja dele.
- Plano de 365 dias, de 1º jan a 31 dez de 2027. Dezembro de 2026 é o **período de teste**: em 1º de janeiro as leituras marcadas e o XP zeram (função `reset27`). Os outros dados ficam guardados.
- **Responder sempre em português, sem emojis e sem frases introdutórias.** Roger usa o app no iPhone, pelo ícone da tela inicial.
- Roger alimenta o app sozinho. A planilha "Cuidando da vida espiritual em 2027" (artefato do Claude) só é atualizada quando ele pedir.
- Antes de qualquer mudança que mexa no banco (Firestore), avise que ele precisa colar regras novas e mande o texto completo pronto.

## Onde o app está

- Site: **https://connectingod.github.io/connect-in-god/**. É o link oficial para divulgar.
- Painel do dono: o mesmo link com `#painel` no fim, aberto no Safari. Também abre tocando 5 vezes em "Criado por Roger Oliveira", no fim do menu das três barrinhas. Login com o Google `rogeroliveira1243@gmail.com`.
- Repositório: `connectingod/connect-in-god` (GitHub Pages, branch `main`, raiz). O app do Claude no GitHub está instalado com acesso a todos os repositórios dessa conta.
- O link antigo, um artefato do Claude (claude.ai/artifact/VuJTTbn6Krj6kpFre5t75D, slug `ea0d50f7-60d3-4fab-a13a-d53bbe682064`), **está abandonado**. Ele não salva dados no iPhone para quem é de fora. Não use. Desde 19/12/2026 ele abre com uma tela cheia "O app mudou de endereço" e um botão para o link novo. Está privado (só o Roger abre).

## Estrutura

- `index.html`: o app inteiro, em um arquivo (HTML, CSS e JS puro). Fontes Outfit e Literata.
- `books/1.json` a `66.json`: texto da Bíblia Livre (BLIVRE, CC BY 4.0 Brasil), carregado sob demanda.
  Ao mudar qualquer arquivo de `books/` ou `books-kja/`, subir o número de `BOOK_CACHE` no index.html (hoje `cig-livros-v12`), senão quem já leu continua com o texto antigo; conferir também as citações de `ILUS` (precisam ser iguais ao livro). Em 21/12/2026 os espaços e hifens dos dois textos foram corrigidos. Em 23/12/2026 as duas Bíblias foram revisadas inteiras (834 versículos na Bíblia Livre, 176 na KJA; ver CHANGELOG), e em 26/12/2026 passaram por outra revisão (341 na Bíblia Livre; 233 versículos e 24 títulos de seção na KJA) e, com a aprovação do Roger, três versículos da Bíblia Livre tiveram a redação corrigida (Lv 8:31, Mt 22:7 e Lc 11:36; citados no crédito do app). Na KJA só se corrige defeito evidente de digitação, nunca vocabulário ou estilo (acordo com a Abba Press: não alterar o texto).
- `personagens/`: personagens favoritos em 3D (41, com Raquel e Lia desde 26/12/2026), desde 23/12/2026, e os que são só do Quem sou eu? (`PERS_J`, desde 2/1/2027). Só `ver.html` é escrito à mão; o resto é gerado por `tools/personagens/leva.py`. `PERS_V` no index.html é carimbado por `tools/publicar.sh`. Ver "Como está no app" em `tools/personagens/LEIA.md` antes de mexer.
- `3d/`: páginas das ilustrações em 3D e a biblioteca delas (ver `tools/guia/ilustracoes.md`).
- `jogos/`: Connect Play, só na prévia do administrador. `connect-play.html` é a área (jogos, ranking, conquistas, Connect Shop e perfil com o quarto; imagens em `jogos/play/`), `quem-sou-eu.html`, `linha-do-tempo.html` e `versiculo-embaralhado.html` são os jogos (`comum.css`, `comum.js` e `figuras.js`, as partes que eles dividem), e `jornada.html`, a trajetória com o avatar (imagens em `jogos/jornada/` e `jogos/avatar/`, esta gerada por `tools/avatar/leva.py`). `controle.webp` e `controle-cor.webp` são do cartão do menu.
- `trofeu/`: imagens do troféu da Bíblia completa (ver `tools/guia/trofeu.md`).
- `videos/` e `anuncios/`: ver `tools/guia/videos.md`. Mídia que sai do app é apagada do repositório.
- `tools/firestore.rules`: as regras atuais do Firestore, as mesmas do console (ver `tools/guia/banco.md`).
- Logo (desde 20/12/2026, Modelo 2 escolhido pelo Roger): `icon.png` 512 e `icon-192.png` quadrados cheios (sem transparência), `thumb.png` 1200x630, e quatro cópias em SVG no index.html (abertura, tela de entrada, cabeçalho, `MARK_SVG`), mais a sigla sozinha na parte do versículo da abertura (`.in-d svg`, mesmos traços). Para mudar o logo, editar `tools/logo/gen.py` (função `svg(prefixo)`, que gera cada cópia com ids próprios), trocar as quatro cópias no index.html e regerar os PNG; ao trocar, subir o `?v=` nos links do ícone.
- `lembretes/HHMM.ics`: 96 arquivos de agenda (de 15 em 15 min) para o botão "Adicionar à agenda do celular" no iPhone.
- `version.json` e `const APP_V` no index.html: atualização automática. O app compara as duas versões ao abrir e recarrega se houver nova (não recarrega com a tela de entrada aberta).
- `tools/publicar.sh`: **sempre publique por ele**. Ele carimba a versão, confere a sintaxe do JS, faz commit e push.

## Como publicar

1. Clone o repositório e edite `index.html` (e as pastas de mídia) no próprio clone.
2. Teste localmente com `python3 -m http.server` e Playwright. O Firebase (gstatic.com) fica bloqueado no ambiente: use stubs de `window.FBX` nos testes.
3. Rode `tools/publicar.sh "mensagem"`. A atualização chega aos usuários na próxima abertura do app.

## Regras de trabalho

- Responder ao Roger em português, sem emojis e sem frases introdutórias.
- Pedido explícito do Roger para fazer agora: faz agora. Ideia sugerida sem pedido dele: vai para `tools/guia/pendencias.md` e não é implementada.
- Antes de qualquer mudança no Firestore, avisar que ele precisa colar regras novas e mandar o texto completo pronto. Atualizar `tools/firestore.rules` junto.
- Mudança no app pedida pelo Roger inclui publicar: testar localmente e publicar só pelo `tools/publicar.sh`. Mudanças só em documentação (CLAUDE.md, CHANGELOG.md) podem ir por commit simples, sem carimbar versão.
- Depois de cada publicação com mudança visível: acrescentar item em `NOVIDADES` no index.html e registrar a entrada no `CHANGELOG.md`.
- Versículos sempre exatamente como na Bíblia Livre (ou KJA, quando a tradução for essa). "Como na Bíblia Livre" quer dizer como em `books/`, que tem erros de digitação corrigidos a pedido do Roger (21/12/2026; lista no CHANGELOG e no git). Não trocar esses arquivos pelo original sem reaplicar as correções; a licença CC BY pede avisar da mudança (o crédito já avisa).
- Ideias que envolvam dados ou contato entre usuários: apontar riscos de LGPD e ECA Digital (há menores no grupo).
- Mídia que sai do app é apagada do repositório (pedido do Roger, 20/12/2026): ao tirar um anúncio de `ANUNCIOS` ou um vídeo de `PALAVRAS`, apagar no mesmo commit o arquivo dele (`anuncios/*.jpg`, `videos/*.mp4` e o pôster `.jpg`). Antes de cada publicação, conferir se há arquivo em `anuncios/` ou `videos/` que o index.html não usa mais e apagá-lo. Exceção: vídeos oficiais (`oficial:true`) ficam na tela de vídeos e continuam no repositório; só sai o vídeo que o Roger mandar tirar. O histórico do git não é reescrito para apagar as cópias antigas (decisão do Roger, 20/12/2026).

## Celulares antigos (23/12/2026)

O iPhone 8 e o X param no iOS 16; o 7 e os anteriores, no 15.
- Nunca usar `(?<=` nem `(?<!` em expressões: antes do iOS 16.4 o código inteiro não roda. `tools/publicar.sh` barra.
- `light-dark()` e `color-mix()` só dentro dos blocos `<style>` do index.html: um script no alto do `<head>` troca pela cor do tema em uso (`light-dark`, antes do iOS 17.5) ou pela que mais pesa (`color-mix`, antes do 16.2). Em cor montada no JavaScript, usar `mist(cor1, %, cor2)`. Nas páginas de `3d/` e `personagens/`, escrever as cores do claro e do escuro uma a uma (`3d/base.css`).

## Leitor de tela e letras (26/12/2026)

- Um bloco depois do botão voltar do Android cuida do foco em toda janela filha direta do `body` com `.sheet`, `.modal` ou `role="dialog"`, inclusive as criadas depois: o foco entra na janela de cima, a tela de trás recebe `aria-hidden`, o Tab não sai e, ao fechar, volta ao botão que abriu. Com o vídeo no alto dos comentários (`html.vcm`), a tela de trás continua à mostra para o leitor. Janela nova precisa de `role="dialog"`, `aria-modal` e nome.
- `aria-label` substitui o texto de dentro: em botão com informação (contagem, sequência), ela tem de ir no rótulo (`hmLab` faz isso no cartão da sequência).
- Texto branco sobre as cores vivas: `--at` nas etiquetas da Bíblia ilustrada e os tons do botão Pregar são versões mais escuras, para ler melhor. O laranja da marca com branco (contraste 3,1) não foi mexido: é a cor do app.
- `body` tem `overflow-wrap:break-word`: nome, link ou "kkkk" sem espaço quebra a linha em vez de sair da tela.
- Testes: `leitor.py` (axe-core e foco), `letra_sis.py` (letra do sistema 1,3 vez maior) e `compridos.py`.

## Testes (23/12/2026)

`tools/testes/`: navegador simulado com relógio controlado, Firebase de mentira que segue as regras de `tools/firestore.rules`, simulador sem tela para meses de uso e o robô que toca em todos os botões. Como rodar em `tools/testes/LEIA.md`. Antes de publicar mudança em leitura, sequência, XP, backup ou conta, rodar pelo menos os testes daquela parte.

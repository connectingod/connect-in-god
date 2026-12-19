# Connect in God 2027 – guia técnico para continuar o trabalho

Leia este guia inteiro antes de mexer no app.

## Sobre o projeto e o dono

- App web de leitura bíblica anual, o "Connect in God 2027", criado por **Roger Oliveira**, líder de jovens. Começou para o grupo de jovens da igreja dele.
- Plano de 365 dias, de 1º jan a 31 dez de 2027. Dezembro de 2026 é o **período de teste**: em 1º de janeiro as leituras marcadas zeram (função `reset27`). Os outros dados ficam.
- **Responder sempre em português, sem emojis e sem frases introdutórias.** Roger usa o app no iPhone, pelo ícone da tela inicial.
- Roger alimenta o app sozinho. A planilha "Cuidando da vida espiritual em 2027" (artefato do Claude) só é atualizada quando ele pedir.
- Antes de qualquer mudança que mexa no banco (Firestore), avise que ele precisa colar regras novas e mande o texto completo pronto.

## Onde o app está

- Site: **https://connectingod.github.io/connect-in-god/**. É o link oficial para divulgar.
- Painel do dono: o mesmo link com `#painel` no fim, aberto no Safari. Também abre tocando 5 vezes em "Criado por Roger Oliveira", no fim do menu das três barrinhas. Login com o Google `rogeroliveira1243@gmail.com`.
- Repositório: `connectingod/connect-in-god` (GitHub Pages, branch `main`, raiz). O app do Claude no GitHub está instalado com acesso a todos os repositórios dessa conta.
- O link antigo, um artefato do Claude (claude.ai/artifact/VuJTTbn6Krj6kpFre5t75D, slug `ea0d50f7-60d3-4fab-a13a-d53bbe682064`), **está abandonado**. Ele não salva dados no iPhone para quem é de fora. Não use.

## Estrutura

- `index.html`: o app inteiro, em um arquivo (HTML, CSS e JS puro). Fontes Outfit e Literata.
- `books/1.json` a `66.json`: texto da Bíblia Livre (BLIVRE, CC BY 4.0 Brasil), carregado sob demanda.
- `anuncios/`: imagens de anúncio. Lista `ANUNCIOS` no index.html: `{id, img, de, ate}`. O anúncio aparece uma vez por dia por aparelho, depois das telas de boas-vindas.
- `videos/`: `apresentacao.mp4`, a versão leve (720p) do vídeo de apresentação, e `apresentacao.jpg`. Lista `PALAVRAS` para o vídeo da "Palavra da semana" na tela Hoje: `{id, src, poster, de, ate}`. A lista "Palavras anteriores" ainda não existe: criar quando chegar o primeiro vídeo oficial.
- `lembretes/HHMM.ics`: 96 arquivos de agenda (de 15 em 15 min) para o botão "Adicionar à agenda do celular" no iPhone.
- `version.json` e `const APP_V` no index.html: atualização automática. O app compara as duas versões ao abrir e recarrega se houver nova (não recarrega com a tela de entrada aberta).
- `tools/publicar.sh`: **sempre publique por ele**. Ele carimba a versão, confere a sintaxe do JS, faz commit e push.
- `tools/firestore.rules`: as regras atuais do Firestore, as mesmas publicadas no console.
- `tools/video/`: roteiro de filmagem (`film3.py`, `w3.html`, `state.py`), trilha (`music.py`) e legendas do vídeo de apresentação. Os caminhos dentro deles apontam para `/tmp/vid` e precisam de ajuste.

## Como publicar

1. Clone o repositório e edite `index.html` (e as pastas de mídia) no próprio clone.
2. Teste localmente com `python3 -m http.server` e Playwright. O Firebase (gstatic.com) fica bloqueado no ambiente: use stubs de `window.FBX` nos testes.
3. Rode `tools/publicar.sh "mensagem"`. A atualização chega aos usuários na próxima abertura do app.

## Firebase (projeto `connect-in-god`, plano Spark gratuito, conta do Roger)

- Auth: Anonymous (sem limpeza automática) e Google. Domínio autorizado: `connectingod.github.io`.
- Firestore (southamerica-east1):
  - `members/{uid}`: registro para o painel. Campos `nome, apelido, personagem, ultimo, leituras, dias, seq, xp, nivel, aparelho, inicio, meses`. O campo `personagem` (nome do personagem favorito da Bíblia) foi incluído em 14/12/2026; as regras já estão atualizadas. Só é gravado depois que a pessoa informa o **nome completo**. A conta Google do admin não é registrada.
  - `feedback/{id}` (desde 15/12/2026): mensagens de Mais › Enviar sugestão. Campos `uid, nome, apelido, tipo (sugestao|problema|elogio), texto (3 a 1.500), at, aparelho, versao, status (nova|lida|arquivada)`. Qualquer usuário logado cria (só com o próprio uid e status 'nova'); só o admin lê, apaga e muda o `status`. Só envia quem tem nome completo no perfil. Histórico do que a pessoa enviou fica só no aparelho (`cig-sug`). No painel: botão "Caixa de mensagens" com contador de novas, abas Novas, Lidas e Arquivadas (`v-admsg`, `loadMsg`, `rMsg`). Não há aviso por e-mail (plano Spark).
  - `members/{uid}` ganhou em 19/12/2026 os campos `versao` (APP_V do aparelho) e `conta` ('anonima'|'google'). O painel mostra por pessoa "Conta Google" e "Versão do app" e, no resumo, quantos estão na versão mais recente e quantos já conectaram o Google; na lista compacta aparecem as marcas "Sem conta Google" e "App desatualizado". Se as regras do console ainda não aceitarem esses campos, `pushMem` grava sem eles (`memV2`).
  - `palavras/{id}` (desde 19/12/2026, Palavra da semana): `curtidas/{uid}` `{at}` (só conta Google cria; a pessoa apaga a sua), `vistas/{uid}` `{at}` (uma por pessoa, contada no primeiro play; `cig-pvv-<id>` no aparelho), `comentarios/{cid}` `{uid, nome (apelido, até 30), texto (2 a 300), at}` (só conta Google cria; apaga o autor ou o admin). Leitura para qualquer usuário logado. Código: `PVS`, `pvSoLoad`, `pvSoDraw`, `pvLike`, `pvVista`, `rPvc`, `pvComenta`, folha `#pvc-sh`. "Denunciar" manda um `feedback` tipo problema com o texto e o uid do autor. Sem as regras, a barra fica escondida. Contagem por `getDocs` (serve para um grupo pequeno; se crescer muito, trocar por contadores).
  - `backups/{uid}`: backup automático opcional com Google, com consentimento (LGPD, dados religiosos). Campo `data` com o código `CIG2:` compactado (deflate-raw + base64), mais `at` e `v`.
- Se mudar os campos enviados, **atualize `tools/firestore.rules`** e mande ao Roger o texto completo para colar em: https://console.firebase.google.com/project/connect-in-god/firestore/databases/-default-/rules

## Funções principais já prontas

Tela Hoje (leitura do dia, versículo do dia com 365 versículos, sequência, nível com "Ver todos os níveis", lembrete de oração às quartas das 22h30 às 22h50), Plano, Conquistas (12 níveis por XP, selos dos 66 livros, medalhas), Jejum, menu das três barrinhas (Meus livros, Púlpito, Pesquisar, Grifos, Lembrete diário, Objetivos, Como usar o app), aba Perfil e Configurações pela engrenagem. Perfil: nome completo e apelido, foto com ajuste de enquadramento, versículo de vida por livro → capítulo → versículo, backup com Google, backup só com Google (a cópia manual em arquivo/código foi escondida em 14/12/2026 a pedido do Roger; o código `bk-*` continua no arquivo, oculto). Cards para compartilhar (Compartilhar ou Salvar imagem). Painel com relatório mensal por pessoa e resumo geral. Desde 16/12/2026 cada pessoa do painel aparece compacta (nome completo, apelido, nível e último acesso) com "Ver detalhes" para abrir o resto (leituras, sequência, XP, aparelho, personagem, início, mês e Remover registro); quem está aberto fica em `admOpen` e continua aberto ao atualizar a lista.

Carta para mim (tela Hoje): a pessoa escreve uma carta com data (padrão hoje), ela fica selada no card com contagem de dias e abre um mês depois (`abreEm`); cartas de dezembro de 2027 abrem em 31/12. Lidas ficam em Mais › Minhas cartas (`S.cartas`). Só no aparelho e no backup Google, não vai ao painel. Cartas de 2026 são apagadas pelo `reset27`. Desde 15/12/2026, a carta selada mostra um lacre de cera com o monograma CG e a cruz (`LACRE`, `ENVL`), com animação de carimbo ao selar (`ctAnim='selar'`) e de lacre rompido ao abrir. O campo de data recebeu `-webkit-appearance:none` para não vazar a borda no iPhone. O lacre carimba no lugar onde a carta foi escrita e só depois a carta vai para baixo. Posição do card: no topo (`ct-slot-a`) só quando a carta está pronta, faltam 3 dias ou acabou de ser lida; nos demais casos (inclusive sem nenhuma carta) fica embaixo (`ct-slot-b`), e enquanto a pessoa escreve o card não muda de lugar.

Grifos: 7 cores desde 15/12/2026, com códigos y amarelo, g verde, b azul, p roxo, k rosa, r vermelho, o laranja (classes `hl-*`, botões em `#vsm .sw`, filtro `#gr-f` em duas linhas, cada botão com fundo suave da cor (`--t`), bolinha da cor (`--c`) e cor cheia quando selecionado; "Todos" selecionado fica claro (`--ink`), não laranja e mapa `col` em `rGrifos`). Ficam em `S.hl`, só no aparelho e no backup; não passam pelas regras do Firestore.

Púlpito (desde 15/12/2026): cada tópico pode ter cor (toque no número; `x.tc`, lista paralela a `x.tp`, apagada junto ao remover tópico). Botão "Pregar" abre o modo pregação (`#prg-sh`, `rPrg`): leitura com letra grande (A-/A+, `cig-prg-fs` no localStorage), tela sem apagar (Wake Lock) e frases destacáveis por toque (`x.hs`, chave `p|frase` para tópicos e `n|frase` para anotações; `prgPrune` remove destaques de frases que não existem mais). Esses destaques ficam só no sermão, não vão para Meus grifos. Tudo dentro de `S.sermons`, sem mudança no Firestore.

Bíblia ilustrada (desde 15/12/2026): Mais › Bíblia › "Bíblia ilustrada" (`#v-ilus`, lista por livro em `rIlus`) e detalhe em `#il-sh` (`openIl`). Os dados ficam na lista `ILUS` no index.html: `{id, b (livro, 0 a 65), ch:[capítulos], t, ref, sub, txt:[[ref, versículo exato da Bíblia Livre]], med:[[medida, no texto, côvado comum 44,5 cm, côvado longo 52 cm]], cmp:[comparações], nota, svg}`; os desenhos são SVG originais em escala (viewBox 360x230, classes `ilsvg`, `sm`, `xs`, `mu`, `dk`, `ln`; `ILPES` desenha silhuetas). A leitura do dia e a leitura livre mostram um botão `il-link` depois do capítulo que tem ilustração (uma vez por dia). Primeiro lote: arca de Noé (Gn 6), arca da aliança (Êx 25), tabernáculo (Êx 26-27), Golias (1Sm 17), templo de Salomão (1Rs 6), Nova Jerusalém (Ap 21). Segundo lote (15/12/2026): censo das tribos (Nm 1), cama de Ogue (Dt 3), os 300 de Gideão (Jz 7), mar de fundição (2Cr 4, com 1Rs 7), rio de Ezequiel (Ez 47), estátua de Nabucodonosor (Dn 3) e caminho de Emaús (Lc 24). Terceiro lote (15/12/2026), com linhas do tempo, gráficos e mapa: do exílio à volta (Ed 1), o muro em 52 dias (Ne 6), quem escreveu os Salmos (Sl 1), salmo 119 (Sl 119), profetas na linha do tempo (Is 1) e caminho do exílio (Jr 52, mapa esquemático com coordenadas aproximadas). Quarto lote (15/12/2026): idade dos patriarcas (Gn 5), viagem de Abraão (Gn 12, mapa), dez pragas (Êx 7), terra das tribos (Js 13, mapa esquemático), de Rute a Davi (Rt 4), reino dividido (1Rs 12), genealogia de Jesus 3 x 14 (Mt 1), última semana (Mt 21), viagens de Paulo (At 13, mapa) e sete igrejas (Ap 2-3, mapa). Quinto lote (15/12/2026): quem escreveu Provérbios (Pv 1), Isaías 53 e o cumprimento (Is 53), Jonas (Jn 1, esquema de direções), mar da Galileia (Mc 4, mapa), Jerusalém no tempo de Jesus (Jo 19, esquema), cartas de Paulo em ordem (Rm 1) e galeria da fé (Hb 11). Total: 36 ilustrações. Dias no plano: 2, 4, 18, 24, 37, 48, 62, 67, 73, 78, 92, 94, 114, 125, 129, 148, 184, 194, 209, 225, 245, 261, 262, 274, 286, 292, 296, 307, 312, 317, 322, 352, 359 e 365. Sexto lote (15/12/2026, pedido do Roger): os 12 filhos de Jacó (Gn 29-30), as festas de Israel (Lv 23), quanto valia um talento (Mt 25, escala logarítmica), os sete sinais de João (Jo 2), o fruto do Espírito (Gl 5) e a armadura de Deus (Ef 6). Total: 42 ilustrações (dias novos: 9, 35, 293, 307, 337 e 339). Em 15/12/2026 o Roger pediu para colocar já as 35 ilustrações guardadas (antes o combinado era esperar 2027). Lotes 7 a 10 publicados em 15/12/2026, total de 77: lote 7, Pentateuco: candelabro (Êx 25), vestes do sumo sacerdote (Êx 28), maná (Êx 16), holocausto e as cinco ofertas (Lv 1), Dia da Expiação (Lv 16), sabático e jubileu (Lv 25), acampamento das tribos (Nm 2), voto de nazireu (Nm 6), de 70 a 600 mil (Gn 46), Moisés 3 x 40 e o número 40 (Êx 2), José do poço ao palácio (Gn 37); lote 8: cidades de refúgio (Js 20), ciclo e anos dos juízes (Jz 2), Sansão e as portas de Gaza (Jz 16, perfil de altitude), Davi e a fuga de Saul (1Sm 16, mapa e linha da vida), trono de Salomão (1Rs 10), Elias do Carmelo ao Horebe (1Rs 19), túnel de Ezequias (2Rs 20), 127 províncias (Et 1); lote 9: vara e cajado (Sl 23), montes da Bíblia com altitudes (Sl 121), templo de Ezequiel (Ez 40; o texto hebraico de Ez 42:20 diz 500 canas, o desenho segue 500 côvados e a nota explica), impérios (Dn 2), moedas (Mc 12); lote 10: Nazaré, Belém e Egito (Mt 2), família dos Herodes (At 12), objetos citados por Jesus (Mt 5), casa do século I (Mc 2), barco da Galileia (Mt 8), multiplicação dos pães (Mc 6), Pedro em linha do tempo (Jo 21), Atos 1:8 (At 1), povos do Pentecostes (At 2), crescimento da igreja (At 4), naufrágio até Malta (At 27). Desde 15/12/2026, `ilLink` mostra todas as ilustrações de um capítulo (antes só a primeira): Êxodo 25 tem arca da aliança e candelabro. Teste de layout: renderizar cada `il.svg()` com a fonte Outfit 600 real (pacote npm @fontsource/outfit) e conferir com getBBox que nenhum texto sai do viewBox ou se sobrepõe a outro; sem a fonte, a medição sai errada. Os versículos de `txt` foram conferidos automaticamente com books/*.json. Distâncias de mapas: soma de trechos em linha reta entre cidades (coordenadas aproximadas), dita como "pelo menos" ou "cerca de". Datas de linha do tempo são aproximadas e as divergências ficam na `nota`. Na tabela `med`, itens podem ter só [rótulo, valor]. Na tabela `med`, colunas vazias são escondidas. Regras: citar o versículo exatamente como na Bíblia Livre; separar o que o texto diz do que é cálculo ou reconstrução; registrar variantes de manuscritos e leituras simbólicas na `nota`; não usar imagens de terceiros.

Novidades (sininho, lista `NOVIDADES`, desde 19/12/2026): atualizações (`tipo:'att'`) ficam 20 dias e avisos 60 (`nvList`). Em 30/12/2026 (`NV_CORTE`) somem todas as enviadas antes desse dia. Aparelho novo (`NV_NOVO`: sem `cig-v1`, `cig-nov` e `cig-acc`) guarda em `cig-nv-base` os ids que já existiam e não os mostra; restaurar backup limpa essa lista (`nvVelho`). Ao publicar uma novidade, use a data do dia em `d`.

Palavra da semana: quando a pessoa assiste a 90% do vídeo, o aparelho guarda `cig-pv-<id>` no localStorage e o card vira uma linha "Você já assistiu · Rever" (`pvAberto` reabre o vídeo). Desde 15/12/2026 vale 5 XP, uma vez por vídeo: conta só o tempo realmente assistido (90% da duração, pular não soma). Fica em `S.pv` (`{id, at}`) no documento `progress` e no backup; o `reset27` apaga os de 2026. Linha "Palavras da semana assistidas" em `xpParts`.

Níveis (12 desde 15/12/2026): Semeador 0, Aprendiz 150, Discípulo 400, Servo fiel 800, Testemunha 1.300, Luz do mundo 2.000, Atalaia 3.000, Mensageiro 4.200, Embaixador 5.000, Bom soldado 5.800, Coluna da fé 6.700, Coroa da vida 8.000 XP. Conta: só o plano completo dá cerca de 6.900 XP (365 leituras, 66 livros, 12 sequências), então chega ao 11; o 12 exige também anotações, jejuns, livros e objetivos. Cores (`LVS`): verde, azul-céu, magenta, azul, verde-azulado, âmbar, roxo, laranja, vermelho, cinza-aço, marrom e azul-noite com coroa de louros dourada (a coroa de Ap 2:10 é a de vitória, de louros). Símbolos novos em 15/12: Discípulo sandália, Mensageiro shofar com ondas de som, Testemunha balão com cruz, Luz do mundo lamparina, Bom soldado escudo com cruz.

## Regras de trabalho

- Responder ao Roger em português, sem emojis e sem frases introdutórias.
- Pedido explícito do Roger para fazer agora: faz agora. Ideia sugerida sem pedido dele: vai para a lista de pendências abaixo e não é implementada.
- Antes de qualquer mudança no Firestore, avisar que ele precisa colar regras novas e mandar o texto completo pronto. Atualizar `tools/firestore.rules` junto.
- Mudança no app pedida pelo Roger inclui publicar: testar localmente e publicar só pelo `tools/publicar.sh`. Mudanças só em documentação (CLAUDE.md, CHANGELOG.md) podem ir por commit simples, sem carimbar versão.
- Depois de cada publicação com mudança visível: acrescentar item em `NOVIDADES` no index.html e registrar a entrada no `CHANGELOG.md`.
- Versículos sempre exatamente como na Bíblia Livre (ou KJA, quando a tradução for essa).
- Ideias que envolvam dados ou contato entre usuários: apontar riscos de LGPD e ECA Digital (há menores no grupo).

## Pendências

- Até 30/12/2026 às 10h: retirar o anúncio do período de teste (esvaziar `ANUNCIOS` e apagar `anuncios/periodo-de-teste.jpg`).
- KJA: aguardar aprovação do layout pela Abba Press. Sem resposta até 31/12/2026, a KJA continua.
- Refazer os slides "guia das funções" e o PDF "Como acessar" (ainda mostram a aba Mais antiga).
- Palavra da semana: confirmar se as regras novas do Firestore foram coladas no console; sem elas a barra fica escondida.
- Vídeo de janeiro da Palavra da semana e criação da lista "Palavras anteriores".
- Coleção nova no Firestore para o Roger postar avisos pelo painel (aguarda decisão).
- Aviso no link antigo do Claude (ainda não feito).
- Tribos: faltam decisões do Roger (nomes e cores, forma de pontuar, escolha livre ou distribuída, placar anual ou mensal).
- Para meados de 2027, conforme combinado: planos de 6 e 3 meses; amigos, grupos e posts; quiz bíblico; "Jejuns na Bíblia"; mais temas da Pesquisa, incluindo "Parábolas de Jesus"; card do perfil para compartilhar.

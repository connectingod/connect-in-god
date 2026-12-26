# Testes do Connect in God

Feitos na revisão geral de 23/12/2026. Nada daqui entra no app. Precisa de Python com Playwright, Node 22 e o Google Chrome (`/usr/bin/google-chrome`).

## Como rodar

1. `tools/testes/prepara.sh` baixa as fontes e sobe o servidor na porta 8131, na raiz do repositório.
2. `tools/testes/regressao.sh` roda os principais e mostra só as falhas. Um só: `python3 p8.py`.
3. Para testar uma cópia de trabalho: servir a pasta dela na 8131 e usar `RAIZ=/pasta` nos testes de Node.

As fotos das telas vão para `/tmp/t` (`FORA` muda a pasta). O shell não alcança o Firebase: os testes trocam os endereços do Google por simulações.

## O que cada um faz

- `base.py`: celular simulado (`celular`, `Aparelho`), relógio controlado, banco de mentira (`Banco`) e `a.x('código')`, que roda uma expressão com acesso às variáveis internas do app. `dados.py`: pessoas de teste (`rico`, `novo`) e o banco cheio (`semente`).
- `regras.py`: segue as regras de `tools/firestore.rules` e recusa o que o Firestore recusaria. `REGRAS=arquivo` testa outra versão delas.
- `simapp.js`: roda o código do app sem tela, para simular meses em segundos. `sim1.js` (faltas ao acaso, sequência e vidas contra um modelo independente; `aj` no fim testa o plano ajustado), `sim2.js` (ano perfeito, virada, aparelho novo em cada época, cópias antigas, desmarcar), `sim3.js` (fusos com horário de verão), `sim4.js` (a mesma conta em vários aparelhos: `node sim4.js 1 6 50 2`; com `CHEIO=1`, o celular às vezes não consegue gravar). Rodar com `TZ=America/Sao_Paulo`. No `sim2.js`, as oito falhas da tela `notas` são do simulador, que não tem `querySelector` completo.
- `biblia.js` e `biblia2.js`: tudo que o app cita comparado com `books/` e `books-kja/`. As oito diferenças dos versículos do dia são cortes de propósito, como "(Selá)".
- `jesus_pers.py`: Jesus nas ações de Pedro, Mateus, Maria Madalena, Marta e Lázaro, e o menino na de Maria, do começo ao fim, sem o arquivo dele e com Reduzir movimento (servidor na porta 8791, na raiz).
- `cadastro.py`: primeiro acesso em oito tamanhos de tela, com o dedo e com o teclado, e as janelas `.modal` que não cabem na tela.
- `acoes.py`: ações de Raquel e Lia do começo ao fim (`fotos` guarda os momentos em /tmp/t).
- `estante_mv.py`: Personalizar a estante com toque na posição da tela. `porta_som.py`: som da porta em iPad e iPhone. `janelas_cima.py`: janela aberta de dentro de outra fica na frente.
- `crawl.py`: o robô que toca em todos os botões de telas e janelas (`python3 crawl.py hoje,plano 2027-07-15T21:00:00-03:00 g saida.json`; `ver.py saida.json` mostra). `varre.py`: abre as telas em várias datas e larguras. `telas.py`: deitado, tablet, computador e 280 px.
- `p2b.py` e `p2c.py` backup em dois aparelhos; `p3a.py` e `p3b.py` entrada e conta; `p4.py` leitura do dia; `p4b.py` ouvir, cards, foto; `p5.py` jejum, objetivos, livros, anotações e carta; `p5b.py` Plano, vidas e conquistas; `p6.py` Púlpito e vídeos; `p7.py` ilustrações e pesquisa; `p7b.py` páginas em 3D; `p7c.py 'id=%&v=1'` personagens; `p8.py` comentários e moderação; `p8b.py` suporte e oração; `p9.py` o que depende de data; `seg.py` textos com código; `nav.py` idas e voltas entre telas e janelas; `fraca.py` envio com internet fraca (`a.sinal=True` segura os pedidos); `dono.py` duas pessoas no mesmo celular ("Estes dados são seus?"); `semdados.py` celular que perdeu os dados com a conta conectada; `p10.py` campos com valores fora do comum; `perfil.py` cada botão Salvar do perfil; `letra.py` letra no máximo e palavras enormes em 320 px; `avisos_ab.py` avisos que só aparecem uma vez na abertura; `virada.py` ensaio da noite de 31/12; `restjan.py` backup de dezembro num celular novo em janeiro; `cheio.py` celular sem espaço; `tres.py` as 28 páginas em 3D em sequência, dentro do app; `jer_porta.py` porta Formosa e pedras do túmulo; `hist3d.py` as ilustrações que contam uma história (barra, peças, versículos e a história até o fim: `python3 hist3d.py jerico kja dark 320`); `cont.py` contagens, comentários e avisos com poucas leituras no banco; `cota.py` mede quantas leituras cada abertura gasta; `voltar_and.py` botão voltar do Android em todas as telas e janelas, e `voltar_real.py` o mesmo com o botão do Chrome (pede `xvfb` e `xdotool`); `real.py` e `real2.py` o SDK oficial do Firebase sem conexão (pedem o pacote npm `firebase@10.12.2` descompactado; `FIREBASE=pasta/` diz onde).
- Teste geral de 26/12/2026: `passeio.py` usa o app como uma pessoa, com toques reais seguidos, sem recarregar (`python3 passeio.py 3 700 2026-12-26T12:00:00-03:00 320x568 dark`); `ano.py` abre as 365 leituras nas duas traduções; `secreto.py` caderno, porta e jejum encerrado pelas duas telas; `volta.py` quem só abre dias ou meses depois da virada; `letra119.py` Salmo 119 e Cantares na citação; `temas.js` versículos dos temas da Pesquisa (no `biblia.js`, "temas da pesquisa 0" é limite dele). `sim1.js`: rodar uma semente por vez (`node sim1.js 5 5 365 aj`), porque a memória só cresce.
- `videos_teste.py` põe vídeos de mentira nas listas vazias do app; `VIDEO=0` testa como está publicado e `TR=kja` roda `crawl.py` e `passeio.py` na King James.
- `serve.py`, `wk.py` e `wk_all.py`: o motor do Safari (WebKitGTK, `apt-get install webkit2gtk-driver xvfb`), com `python3 serve.py 8140` rodando antes.
- `antigo.py`: navegadores antigos em `velhos/chrome-110.0.1` e `chrome-119.0.2` (binário `bin/chromium.br` do pacote npm `@sparticuz/chromium`, descompactado com brotli). Servem para conferir o que está em "Celulares antigos" no CLAUDE.md.

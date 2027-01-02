# Internet fraca e abrir sem internet

Ler antes de mexer no `sw.js`, no que a abertura baixa ou em arquivo novo de que ela dependa.

## Abertura com internet fraca (26/12/2026)

As letras do Google entram com `media="print" onload="this.media='all'"` no index.html, nas páginas de `3d/` e em `personagens/ver.html`. Com a folha de estilo pedida direto, a tela ficava em branco até o Google responder (9 s num caso medido; sem resposta, sem prazo). Nada de fora do repositório pode segurar a primeira imagem. Quem desenha com as letras usa `fontes([...])`, que espera no máximo 4 s, ou o evento `loadingdone`. Medir com `tools/testes/lenta.py`.

## Abrir sem internet (26/12/2026, pedido do Roger)

- `sw.js` (na raiz) guarda em `cig-app-v1` a página, as letras, o Firebase e as imagens de `icon*`, `jogos/`, `personagens/` e `trofeu/`. Os endereços das letras e do Firebase são lidos do próprio index.html. Página: rede primeiro, cópia depois de 4 s (12 s com `?v=`), sem internet ou com erro do servidor. `version.json`, Bíblias, vídeos, músicas, 3D e o banco não passam por ele.
- A versão guardada fica no cabeçalho `x-cig-v` (lida de `APP_V`); a página só é guardada inteira (`</html>` no fim) e nunca por cima de uma mais nova. Não mudar o formato de `const APP_V='...'`, do `<link>` das letras nem de `const V='...',B='...'` do Firebase sem mudar as expressões do `sw.js`.
- `bibBaixa` guarda a tradução em uso em `BOOK_CACHE` (não baixa com economia de dados, 2G ou pouco espaço); a linha `#bb-of`, nas Configurações, mostra quantos livros há.
- O Firebase pode não carregar na abertura e o app abrir mesmo assim (26/12/2026). `fbVolta` tenta de novo ao voltar a internet, ao voltar ao app e a cada 12 s: espera os três arquivos responderem e chama `__fbTenta`. O Safari guarda a falha do `import` até a página recarregar; por isso, ali, recarrega (`cig-fbv`, até duas vezes), só com a pessoa parada na Hoje ou na entrada. Sem `FB()`, nunca dizer que o backup está desligado (`esp` em `rCloud`). Testes: `semfb.py` e `offline/volta_wk.py`.
- Se der problema: `SW_ON=false` no index.html e publicar. O app tira o `sw.js` e a cópia de cada celular na abertura seguinte com internet.
- Arquivo novo de que a abertura dependa precisa entrar em `guardaExtras` ou na lista do `fetch`. Teste: `tools/testes/offline/`.

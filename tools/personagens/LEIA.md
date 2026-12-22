# Personagens em 3D: plano aprovado e como continuar

Aprovado pelo Roger em 22/12/2026: ele gostou dos bonecos de Davi, Moisés e Ester e quer que a troca siga as sugestões abaixo.

## Combinado com o Roger

- Fazer **de 3 em 3**, quando ele pedir para voltar a este trabalho, e mostrar cada grupo a ele.
- **Só publicar no app quando os 35 estiverem prontos**, todos de uma vez, para não misturar os dois estilos. Até lá, o app continua com os desenhos de `persSVG`.
- Prontos: Davi, Moisés e Ester. Faltam 32.

## Como será a troca (sugestões que ele aprovou)

1. **Miniatura esculpida**, como um boneco de coleção, com luz, sombra e tecido. Não tentar rosto realista. Manter as proporções, os olhos e a luz dos três prontos.
2. **Cada um com rosto, idade, pose, roupa e base próprios.** Nada de repetir o mesmo boneco com outra cor.
3. **Galeria para escolher vendo**, no lugar da lista só com nomes: imagem e nome, homens e mulheres separados como hoje, o escolhido marcado.
4. **Imagem pronta no perfil e 3D só ao tocar.** Nada do 3D é baixado antes do toque. Na tela do 3D: girar, aproximar (vai para o rosto), piscar e um movimento de cada personagem (Davi gira a funda, o rosto de Moisés brilha, Ester dá uma volta).
5. **O que vem da Bíblia:** cada personagem mostra os versículos que serviram de base e avisa que o resto é imaginação.
6. A escolha que cada pessoa já fez **continua salva** (`S.prof.pers` guarda a mesma chave). Sem mudança no Firestore.

## Ordem sugerida dos grupos

Sugestão do Claude, na ordem da Bíblia; o Roger pode mudar. Os versículos foram conferidos em `books/` em 22/12/2026. São ponto de partida: antes de esculpir, ler o contexto.

| Grupo | Personagem | Base no texto |
|---|---|---|
| 1 | Noé | Gn 7:6 (600 anos no dilúvio); arca |
| 1 | Abraão | Gn 15:5 (estrelas) |
| 1 | Sara | Gn 12:11 (bela à vista); tenda |
| 2 | Rebeca | Gn 24:16 (muito bela, cântaro na fonte) |
| 2 | José | Gn 37:3 (roupa de diversas cores), 39:6 (belo semblante) |
| 2 | Jó | Jó 38:1 (redemoinho) |
| 3 | Miriã | Êx 15:20 (pandeiro) |
| 3 | Josué | Js 6:4 (quem toca as trombetas são os sacerdotes) |
| 3 | Raabe | Js 2:18 (cordão de escarlate na janela) |
| 4 | Débora | Jz 4:5 (sentada debaixo da palmeira) |
| 4 | Gideão | Jz 7:16 (tocha dentro do cântaro, trombeta) |
| 4 | Rute | Rt 2:17 (espigas) |
| 5 | Ana | 1Sm 1:27 (o menino por quem orou) |
| 5 | Samuel | 1Sm 2:19 (túnica pequena), 3:3 (lâmpada); criança |
| 5 | Abigail | 1Sm 25:3 (boa aparência), 25:18 (pães, vinho, passas, figos) |
| 6 | Salomão | 1Rs 10:18 (trono de marfim) |
| 6 | Elias | 2Rs 1:8 (roupa de pelos, cinto de couro), 2:11 (carro de fogo) |
| 6 | Eliseu | 2Rs 2:23 (calvo), 2:13 (manto de Elias) |
| 7 | Jonas | Jn 1:17 (grande peixe) |
| 7 | Daniel | Dn 6:22 (leões) |
| 7 | João Batista | Mt 3:4 (pelos de camelo, cinto de couro) |
| 8 | Isabel | Lc 1:60 (disse o nome João). A tabuinha do desenho atual é de Zacarias (Lc 1:63): escolher outra cena |
| 8 | Maria | Lc 2:7 (panos e manjedoura). Não desenhar Jesus |
| 8 | Pedro | Jo 21:11 (rede com os peixes) |
| 9 | João | Jo 21:24 (escreveu estas coisas) |
| 9 | Mateus | Mt 9:9 (coletoria de impostos) |
| 9 | Marta | Lc 10:40 (ocupada em servir) |
| 10 | Maria Madalena | Mc 16:1 (especiarias), Jo 20:1 (madrugada no sepulcro). A mulher do perfume em Lc 7 não tem nome no texto |
| 10 | Paulo | 2Co 10:10 (cartas fortes, presença do corpo fraca), 2Tm 4:13 (capa e pergaminhos) |
| 10 | Lídia | At 16:14 (vendedora de púrpura) |
| 11 | Priscila | At 18:3 (fazia tendas) |
| 11 | Timóteo | 1Tm 4:12 (jovem), 2Tm 3:15 (as Escrituras desde a infância) |

Regra que já vale para a lista: sem Deus, Jesus e Espírito Santo.

## Como refazer e criar um novo

1. `tools/personagens/prepara.sh /tmp/p3` copia as fontes para uma pasta de trabalho e instala Blender em módulo (`bpy`), `meshoptimizer` e `three`.
2. Novo personagem: criar `<id>.cpp` a partir do mais parecido, com `vector<Parte> <id>(string& meta)`; declarar em `main.cpp` e acrescentar na compilação e na lista de `gera.sh`. Usar o mesmo `<id>` da lista `PERS` do app.
3. Ver durante o trabalho: `./esc <id> <id>.bin 1.5 "" <id>.json` e `v/bin/python ver.py <id> corpo,rosto,costas 20`. Fotos finais: tipos `busto` (imagem do perfil) e `inteiro`, com 72 amostras; a imagem do perfil é o busto em 480x540, `.webp`, qualidade 86. Acrescentar o enquadramento do novo id em `E['busto']` e `E['inteiro']`.
4. Versão leve: `./gera.sh <id>` cria `site/<id>.bin` (0,7 a 0,9 MB). Conferido em 22/12/2026: refaz os três arquivos iguais, byte a byte.
5. Página de teste em `site/` (artefato privado `06f56609-2174-46d5-b64e-c3aba04252d6`): acrescentar o personagem em `#dados` e atualizar o mesmo artefato. Conferir com `testa.py`.

Peças: `nuc.h` (formas por distância, mechas, malha), `gente.h` (rosto com idade, sexo, sorriso, pálpebras e sardas; mãos; pés; piscar), `roupa.h` (túnica, pregas, mangas). Partes com o nome `funda`, `pedra0`, `fogo` e `pisca*` têm tratamento próprio em `site/cena.js`.

## Quando os 35 estiverem prontos

- Pôr `personagens/<id>.webp` e `personagens/<id>.bin` no app e levar o visor de `site/cena.js` para uma folha (como `#il-3d`), usando a biblioteca de `3d/`. Ela precisa ganhar `MeshPhysicalMaterial`, `Sprite` e `SpriteMaterial` em `tools/3d/three-partes.js`.
- Trocar `persSVG` nos lugares em que aparece (`rPers`, `rPfAb` e a escolha em `#pf-pers-sel`) e depois apagar `PERS_IT` e o desenho antigo.
- Celular sem WebGL 2 ou sem internet: fica a imagem.
- Imagens da galeria carregadas aos poucos (`loading="lazy"`).
- Testar, acrescentar em `NOVIDADES`, `CHANGELOG.md` e `CLAUDE.md` e publicar pelo `tools/publicar.sh`.
- iPhone: o Roger abriu a página de teste e confirmou em 22/12/2026 que funcionou bem. Manter o mesmo peso por personagem (até uns 125 mil triângulos e 0,9 MB). Falta conferir em Android.

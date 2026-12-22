# Figuras das ilustrações em 3D

Esculturas usadas por mais de uma página de `3d/`, feitas com as formas de `tools/personagens` (`nuc.h`, `gente.h`, `roupa.h`).

- `corpo.h`: o corpo em pose neutra (em pé, braços abertos para baixo), com rosto, mãos, pés e músculos (`Corpo.f` é a força). Cada membro é uma parte separada, para o app dobrar pelas juntas. Unidade: 88 cm; +z é a frente; +x é o lado esquerdo da pessoa.
- Pessoas: `medidor.cpp` (homem de túnica curta), `jovem.cpp` (pessoa de hoje, de pijama), `sansao.cpp` (forte, sete tranças, túnica sem mangas), `filisteu.cpp` (guarda com adorno de penas, versão leve para repetir várias vezes), `golias.cpp` (cada arma é uma parte separada, para a página vestir uma de cada vez; as escamas da couraça são textura da página), `pastor.cpp` (Davi moço) `visita.cpp` (pessoa de hoje, de camiseta e jeans, régua de 1,70 m), `amigo.cpp` (os três amigos de Daniel; o tecido é claro, e a página tinge cada um), `rei.cpp` (Nabucodonosor) e `idolo.cpp` (figura da estátua, peça única, sem juntas).
- `legionario.cpp` (soldado romano; cinto, sandálias, capacete e bainha separados; a couraça é feita pela página `armadura.html`) e `paulo.cpp` (Paulo mais velho, de túnica e manto; as pernas só existem do tornozelo para baixo).
- `coisas.cpp`: peças das histórias das moedas: `palma` (mão aberta com manga, 1 = 88 cm), `peixe` (tilápia, em metros) e `bolsa` (couro, em metros).
- `cama.cpp`: peças da cama de Ogue, em metros (pé de leão, colchão, travesseiro, manta, sarcófago, dólmen e carro compacto sem marca).
- `lista.h`: nomes das figuras. `main.cpp`: malha, sombra e cor por vértice. `gera.sh <pasta> <figura>`: faz tudo e grava o `.bin`.
- No app, `3d/figura.js` lê o pacote e dá a pose. O nome da parte diz como ela dobra (`QUEM` no arquivo): `bracoD/E`, `pernaD/E`, `sandD/E`, `tunica` (com mangas), `tunicaSM` (sem mangas), `saiote`, `couraca`, `trancas`, `blusa`, `calca`, `cinto`, `tronco`, e nomes que começam assim (`tunicac`, `cintoespada`, `alcadardo`, `bracolD`, `grevaE`); o resto acompanha a cabeça.
- Pessoa nova: criar `<nome>.cpp` a partir da mais parecida, pôr em `lista.h` e rodar `gera.sh`. Túnica curta: a barra fica por volta de y = 0,46.

# Capas dos vídeos (26/12/2026, pedido do Roger)

Todo vídeo da Palavra da semana e das Recomendações de livros ganha uma capa, no lugar do quadro do vídeo.

- **Palavra da semana:** fundo laranja, tema em destaque, a pessoa recortada do vídeo sobre o círculo amarelo e o nome dela no canto de baixo, à esquerda.
- **Recomendações:** fundo verde, só o título INDICAÇÕES DE LIVROS e os nomes dos livros. Os livros desenhados são nossos: nunca usar a capa verdadeira (direito autoral). Desde 27/12/2026 (pedido do Roger), o desenho lembra o livro mostrado no vídeo pelas cores e pelo tema, sem copiar letras nem desenhos da capa.

## Passo a passo

1. Escolher um quadro com a pessoa sorrindo ou falando, olhos abertos, sem objeto na frente: `ffmpeg -ss 40.25 -i video.mov -frames:v 1 foto.png` (1920 x 1080). Preferir a cabeça reta e os olhos na câmera (escolha do Roger em 27/12/2026) e tirar do vídeo original, mais nítido que o do app.
2. `python3 luz.py foto.png foto-luz.png` acerta a luz e a cor pela parede clara do fundo (pede `opencv-contrib-python-headless`). Só isso: não retocar pele nem traços. Depois, `python3 recorte.py foto-luz.png recorte.png` tira o fundo. Pede `onnxruntime`, `pymatting`, `opencv` e o modelo `isnet-general-use.onnx` (página de versões do `danielgatis/rembg` no GitHub; os modelos BiRefNet não cabem na memória). Só recorta: não retocar o rosto.
3. `python3 capa.py palavra ...` ou `python3 capa.py livros ...` (exemplos no alto do arquivo). `*palavra*` nas linhas é a que fica grande e amarela. `--cor laranja|vinho|noite`; desenhos dos livros em `ARTE` (`oleo`, `oleoclaro`, `porta`, `portaazul`, `folha`, `estrela`; livro novo pede um desenho novo que combine com o tema dele).
   Capa de 1º/1/2027 (`-v2`): quadro 598 do vídeo do app (19,9 s), `--rosto 995 --escala .57 --x 950`. O rosto fica um pouco à esquerda do centro do círculo, para o botão de assistir não cobrir a boca na lista, em tela de 320 px (conferir ali).
4. O texto não pode encostar na pessoa: o comando mostra onde ele termina (até uns 640 na Palavra). Tema comprido: diminuir `--letra` ou `--grande`.
5. Sai também a miniatura das listas (`-m.jpg`, 400 x 320, sem texto).

O botão de assistir fica no canto de baixo, à direita, e a duração no alto, à direita: deixar esses cantos sem texto.

## Vídeo

`ffmpeg -i video.mov -vf scale=1280:720,format=yuv420p -c:v libx264 -preset veryfast -crf 26 -maxrate 1600k -bufsize 3200k -profile:v high -c:a aac -b:a 112k -map_metadata -1 -movflags +faststart saida.mp4`

Antes de publicar, conferir se o que tem letra (capa de livro, camiseta) aparece espelhado: acontece na câmera da frente. Pedir o vídeo sem logo nem nome por cima, para inverter só a filmagem.

O arquivo do celular vem em HEVC, que muitos Androids não abrem no navegador. Assim fica com uns 6 MB por minuto.

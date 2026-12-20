#!/bin/sh
# Converte os .wav gerados por compor.py para .m4a (AAC) na pasta musica/, todos no mesmo volume (-23 LUFS).
# Uso: sh tools/musica/encode.sh PASTA_DOS_WAV
set -e
SRC="$1"; DST="$(dirname "$0")/../../musica"
for f in amanhecer quietude aguas-tranquilas; do
  ffmpeg -hide_banner -loglevel error -y -i "$SRC/$f.wav" -af "loudnorm=I=-23:TP=-3:LRA=7:linear=true" -ar 44100 -c:a aac -b:a 96k -movflags +faststart "$DST/$f.m4a"
done
ls -l "$DST"

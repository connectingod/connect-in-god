#!/bin/bash
# tudo.sh : gera todas as peças e separa em fim/ (0 masculino, 1 feminino, x comum aos dois)
cd /tmp/av; P=$(grep -o 'X([a-z_0-9]*)' lista.h | sed 's/X(//;s/)//' | grep -v '^n$'); mkdir -p bin fim; rm -f fim/*
SO1="$(echo "$P" | grep -E '^(c_|h_|o_|e_)|^m_(biblia|bola|prancha|cajado|candeia|escudo)$')"; SO0="$(echo "$P" | grep -E '^b_')"; DOIS="$(echo "$P" | grep -vE '^(c_|h_|o_|e_|b_)|^m_(biblia|bola|prancha|cajado|candeia|escudo)$|^i_')"
./esc bin 0 $SO0 $DOIS 2>&1 | grep -v ' t ' ; ./esc bin 1 $SO1 $DOIS 2>&1 | grep -v ' t '
for k in $SO1; do cp bin/1-$k.bin fim/x-$k.bin; done; for k in $SO0; do cp bin/0-$k.bin fim/; done; for k in $DOIS; do cp bin/0-$k.bin bin/1-$k.bin fim/; done
# peças que só o corpo feminino usa
for k in saiaroda saiajeans saialonga pantalona vestido vestidolongo sapatilha g_perolas g_coracao; do rm -f fim/0-$k.bin; done
ls fim | wc -l; du -sh --apparent-size fim

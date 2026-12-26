#!/bin/bash
# repete todos os testes de tela na versão de trabalho
cd "$(dirname "$0")"
for f in ${@:-dono.py p4.py p5.py p5b.py p6.py p7.py p8.py p8b.py p2c.py p9.py fraca.py nav.py semdados.py perfil.py letra.py voltar_and.py secreto.py volta.py letra119.py coment.py cont.py cadastro.py cheio.py restjan.py janelas_cima.py avisos_ab.py virada.py estante_mv.py porta_som.py voltar_real.py}; do echo "== $f"; timeout 280 python3 $f 2>&1 | grep -v 'agent-proxy\|^- acc\|^If a h\|^Allowed\|^Use the R\|^  ok' | grep 'FALHOU\|conferências\|Error\|Traceback' | cut -c1-300; done

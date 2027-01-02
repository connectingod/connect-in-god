python3 trof.py esc 6 7
python3 trof.py ins2
python3 quarto.py med,$(python3 - <<'P'
import re
print(','.join(['bri-fita','bri-hex','bri-neon','bri-rack','bri-telao']))
P
) 48 500
L=rack-caixote,rack-madeira,rack-branco,rack-led,tv-tubo,tv-fina,tv-grande,tv-telao,tv-curva,vg-antigo,vg-compacto,vg-cubo,vg-torre,est-tabua,est-madeira,est-ferro,est-vitrine,cad-banquinho,cad-pufe,cad-escritorio,cad-gamer,cad-trono,tap-simples,tap-tecido,tap-redondo,tap-controle,luz-lampada,luz-fita,luz-hex,luz-neon,janela
python3 quarto.py $L 32 900
python3 quarto.py par-caiada,par-azul,par-tijolo,par-ripas,par-gamer,pis-tabuas,pis-xadrez,pis-luz 32 900
python3 quarto.py minis
echo PRONTO

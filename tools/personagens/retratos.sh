for q in ${@:-ruben simeao levi juda issacar zebulom}; do ./esc $q $q.bin .85 "" $q.json 2>/dev/null; v/bin/python ver.py $q busto 72 > r_$q.log 2>&1; python3 - $q <<'P'
import sys
from PIL import Image
q=sys.argv[1];Image.open(q+'_busto.png').resize((480,540),Image.LANCZOS).save('site/'+q+'.webp',quality=86,method=6)
P
done; echo fim

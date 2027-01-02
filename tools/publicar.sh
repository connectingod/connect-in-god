#!/bin/bash
# Publica o app: carimba a versão (atualização automática), gera version.json, confere o script e faz push.
# Uso (dentro do clone do repositório): tools/publicar.sh "Mensagem do commit"
set -e
cd "$(dirname "$0")/.."
MSG="${1:-Atualização}"
V=$(date -u +%Y%m%d%H%M%S)
python3 - "$V" <<'PY'
import re,sys
v=sys.argv[1];s=open('index.html',encoding='utf-8').read()
s2,n=re.subn(r"const APP_V='[^']*';",f"const APP_V='{v}';",s)
assert n==1,'APP_V não encontrado';open('index.html','w',encoding='utf-8').write(s2)
# personagens em 3D: o número muda só quando algum arquivo da pasta muda, para ninguém baixar tudo de novo a cada versão
import glob,hashlib
h=hashlib.sha1()
for p in sorted(glob.glob('personagens/**/*.*',recursive=True)):h.update(p.encode()+open(p,'rb').read())
s=open('index.html',encoding='utf-8').read();s3,n=re.subn(r"const PERS_V='[^']*';",f"const PERS_V='{h.hexdigest()[:8]}';",s);assert n==1,'PERS_V não encontrado';open('index.html','w',encoding='utf-8').write(s3)
# avatar da Jornada e do Connect Play: o mesmo carimbo de tools/avatar/leva.py
import os
h=hashlib.sha1()
for p in sorted(os.listdir('jogos/avatar')):h.update(p.encode()+open('jogos/avatar/'+p,'rb').read())
def carimba(f,e,v):
    t=open(f,encoding='utf-8').read();t,n=re.subn(e,lambda m:m[1]+v+m[2],t);assert n,'carimbo não encontrado em '+f;open(f,'w',encoding='utf-8').write(t)
for f in('jogos/jornada.html','jogos/connect-play.html'):carimba(f,r"(/\*AVV\*/')\w+('/\*FIM\*/)",h.hexdigest()[:8])
# imagens e efeitos da área de jogos (jogos/play)
h=hashlib.sha1()
for p in sorted(os.listdir('jogos/play')):h.update(p.encode()+open('jogos/play/'+p,'rb').read())
for f in('jogos/jornada.html','jogos/connect-play.html'):carimba(f,r"(/\*PLV\*/')\w+('/\*FIM\*/)",h.hexdigest()[:8])
for f in('jogos/jornada.html','jogos/connect-play.html','jogos/quem-sou-eu.html','jogos/linha-do-tempo.html','jogos/versiculo-embaralhado.html'):carimba(f,r'(efeitos\.js\?v=)\w+(")',h.hexdigest()[:8])
# arquivos comuns dos jogos: cada um com o carimbo do seu conteúdo
for c,F in(('figuras.js',('linha-do-tempo','versiculo-embaralhado')),('comum.js',('versiculo-embaralhado',)),('comum.css',('versiculo-embaralhado',))):
    for f in F:carimba(f'jogos/{f}.html',r'('+c.replace('.',r'\.')+r'\?v=)\w+(")',hashlib.sha1(open('jogos/'+c,'rb').read()).hexdigest()[:8])
# arquivos comuns das páginas em 3D: a versão muda junto, para ninguém ficar com o antigo
import glob
for p in glob.glob('3d/*.html'):
    h=open(p,encoding='utf-8').read();h2=re.sub(r'((?:base\.css|base\.js|bichos\.js|gente\.js|figura\.js|relevo\.js|historia\.js|cenario\.js)\?v=)\w+',r'\g<1>'+v,h)
    if h2!=h:open(p,'w',encoding='utf-8').write(h2)
PY
python3 -c "
import re;s=open('index.html',encoding='utf-8').read();open('/tmp/_cig.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[-1])"
node --check /tmp/_cig.js
# celular antigo: (?<= e (?<! derrubam o app inteiro no iPhone com iOS anterior ao 16.4; light-dark() nas páginas em 3D deixa os painéis sem cor antes do 17.5
if grep -nE '\(\?<[=!]' /tmp/_cig.js | cut -c1-120 | grep .; then echo 'NÃO PUBLICADO: expressão que não abre em iPhone antigo (ver "Celulares antigos" no CLAUDE.md)'; exit 1; fi
if grep -l 'light-dark(' 3d/*.css 3d/*.html personagens/*.html; then echo 'NÃO PUBLICADO: light-dark() nas páginas em 3D (ver "Celulares antigos" no CLAUDE.md)'; exit 1; fi
for j in jogos/comum.js jogos/figuras.js; do node --check $j; done
# jogos: versículos, ordem dos fatos, temas iguais nos arquivos e classes cp-/ph- com estilo
python3 tools/jogos/confere.py || { echo 'NÃO PUBLICADO: corrigir o que tools/jogos/confere.py mostrou'; exit 1; }
python3 tools/connect-shop/confere.py || { echo 'NÃO PUBLICADO: corrigir o que tools/connect-shop/confere.py mostrou'; exit 1; }
printf '{"v":"%s"}\n' "$V" > version.json
git add -A
git -c user.name="Connect in God" -c user.email="connectingod@users.noreply.github.com" commit -qm "$MSG"
git -c push.negotiate=true push origin HEAD 2>&1 | tail -1
echo "Publicado: versão $V"

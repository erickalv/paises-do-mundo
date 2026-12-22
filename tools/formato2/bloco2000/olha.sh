#!/bin/bash
# olha.sh ANO@lon,lat,raio ... : um processo por imagem, só com os países perto do centro
cd /home/user/b21; rm -f img/webgl*
um(){ IFS='@,' read y lo la r <<<"$1"; n=$(echo $1 | tr '@,' '__'); python3 - $lo $la $r $n $y <<'P'
import json,sys
lo,la,r=map(float,sys.argv[1:4]); y=int(sys.argv[5]); a=min(80,480/r*57.3*1.25)
S=[s for s in json.load(open('ver.json')) if s['y0']<=y<=s['y1'] and any(abs(q[0]/100-lo)<a*1.4 and abs(q[1]/100-la)<a for p in s['p'] for q in p[0][::8])]
json.dump(S,open(f'/tmp/v{sys.argv[4]}.json','w'))
P
EARCUT=/home/user/work/node_modules/earcut/src/earcut.js node /home/user/paises-do-mundo/tools/formato2/pack-tri.mjs /tmp/v$n.json /tmp/v$n.bin >/dev/null; NODE_PATH=$(npm root -g) D=1.6 timeout 80 node /home/user/paises-do-mundo/tools/formato2/harness.mjs /tmp/v$n.bin /home/user/wt-teste/android/app/src/main/java/br/erick/paises/GlobeRenderer.kt img $1 >/dev/null 2>/tmp/e$n || tail -3 /tmp/e$n; rm -f /tmp/v$n.*; }
export -f um; printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'um {}'
python3 - "$@" <<'P'
from PIL import Image,ImageDraw; import sys,os,re
A=sys.argv[1:]; n=len(A); W=Image.new('RGB',(1800,800*((n+1)//2)))
for i,s in enumerate(A):
    f='img/webgl-'+re.sub(r'[^\w.-]+','_',s)+'.png'
    if os.path.exists(f): W.paste(Image.open(f).convert('RGB'),((i%2)*900,(i//2)*800)); ImageDraw.Draw(W).text(((i%2)*900+10,(i//2)*800+10),s,fill='black')
W.save('img/folha.png')
P

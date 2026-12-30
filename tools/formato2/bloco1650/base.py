"""folha do mapa atual do app (sem formas novas). python3 base.py saida.jpg ano,x0,y0,x1,y1 ..."""
import sys,io
src=open('../b32/vista32.py').read().replace("S=[s for s in json.load(open('b32-formas.json')) if s['y0']<=1919]; E=pickle.load(open('bloco.pkl','rb'))[1]","S=[];E={}")
exec(compile(src,'vista','exec'))

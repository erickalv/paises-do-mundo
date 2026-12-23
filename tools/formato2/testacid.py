"""python3 testacid.py NN: confere as respostas de cidNN.txt na divisão (m3.pkl), antes da emenda; mostra só o que difere"""
import pickle,sys
from shapely.geometry import Point
n=sys.argv[1]; d=f'/home/user/b{n}/'; m=pickle.load(open(d+'m3.pkl','rb')); N=m[1]; T=m[0]; t=k=0
for l in open(d+f'cid{n}.txt'):
    if '|' not in l: continue
    a,b=l.rstrip('\n').split('|',1); c,x,y=a.rsplit(' ',2); p=Point(float(x),float(y)); L=[e for e in T if e['g'].contains(p)]
    for q in map(str.strip,b.split(';')):
        if not q: continue
        ano,e=q.split(' ',1); ano=int(ano); z=[f for f in L if f['y0']<=ano<=f['y1']]; v=N[max(z,key=lambda f:f['z'])['e']] if z else '-'; t+=1
        if e=='*' or any(v.startswith(w) for w in e.split('/')): k+=1
        else: print(c,ano,'esperado',e,'| veio',v)
print(k,'de',t)

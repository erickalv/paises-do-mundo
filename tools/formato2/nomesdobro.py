"""python3 nomesdobro.py bNN ANO1 ANO2: anos em que o mapa mostra dois nomes do mesmo governo com governantes diferentes (sobra de outro ano)"""
import json,sys,collections
b,A,Z=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); d=json.load(open(f'/home/user/{b}/{b}-hist2.json')); S=collections.defaultdict(list)
for y in range(A,Z+1):
    g=collections.defaultdict(dict)
    for k,u in d['u'].items():
        if k[:2]!='c-': continue
        p=next((q for q in u.get('p',[]) if q[0]<=y<=q[1]),None)
        if not p: continue
        n=next((q[2] for q in u['n'] if q[0]<=y<=q[1]),k)
        g[n.split(' (')[0]][n]=(p[2]/100,p[3]/100,p[4])
    for t,v in g.items():
        if len(v)>1: S[tuple(sorted(v))].append((y,min(v.items(),key=lambda q:q[1][2])))
for k,l in S.items(): print(l[0][0],l[-1][0],'|',' × '.join(k),'| menor:',l[0][1][0].split('(')[-1],l[0][1][1])

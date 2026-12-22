"""Coordenadas dos artigos de pontos-extra.txt (uma chamada para cada 50) -> coords.json"""
import json; from lote import api
T=sorted({t for l in open('pontos-extra.txt') if l.strip() and l[0]!='#' for t in l.strip().split('|')[3].split(';')}); C=json.load(open('coords.json')) if __import__('os').path.exists('coords.json') else {}; T=[t for t in T if t not in C]
for i in range(0,len(T),50):
    c={}
    while 1:
        d=api(prop='coordinates',titles='|'.join(T[i:i+50]),colimit=500,redirects=1,**c); q=d['query']; R={r['from']:r['to'] for k in('normalized','redirects') for r in q.get(k,[])}; P={p['title']:p.get('coordinates') for p in q['pages']}
        for t in T[i:i+50]:
            u=t
            for _ in range(3): u=R.get(u,u)
            if P.get(u): C[t]=[P[u][0]['lat'],P[u][0]['lon']]
        if 'continue' not in d: break
        c={k:v for k,v in d['continue'].items() if k!='continue'}
json.dump(C,open('coords.json','w'),indent=0); print(len(C),'de',len(T),'faltam',[t for t in T if t not in C])

"""depois de REVISADA a prova: escreve em cidNN.txt o que o mapa responde onde estava '*' e passa a cidade estável que mudou de dono para muda/cid. uso: acerta_cid.py NN 'Cidade ano,Cidade ano' (exceções a não aceitar)"""
import sys,re,collections
n=sys.argv[1]; exc=set((sys.argv[2] if len(sys.argv)>2 else '').split(',')); d=f'/home/user/b{n}/'
L=[l.rstrip('\n') for l in open(d+f'cid{n}.txt') if l.strip()]; IX={l.split(' ')[0]:i for i,l in enumerate(L)}
src=open(d+f'cidades{n}.py').read(); i=src.index("T='''")+5; T={l.split(' ')[0]:l for l in src[i:src.index("'''",i)].strip().splitlines()}
muda=collections.defaultdict(list)
for l in open(d+f'prova-cidades{n}.txt'):
    m=re.match(r'\s*DIFERE (\S+) (\d+) esperado (.*?) \| veio (.*)',l)
    if not m: continue
    c,y,e,v=m.groups(); v=v.strip().lstrip("*")
    if f'{c} {y}' in exc: continue
    if c in IX:
        a,b=L[IX[c]].split('|'); q=[f'{y} {v[:40]}' if x.startswith(y+' ') else x for x in b.split(';')]; L[IX[c]]=a+'|'+';'.join(q)
    else: muda[c].append((y,v))
for c,l in muda.items():
    a,b=T[c].split('|'); w=dict(l); q=[]
    for x in b.split(';'):
        y,r=x.split(' ',1); r=w.get(y,r)
        if not r.startswith('*None'): q.append(f'{y} {r[:40]}')
    if q: L.append(a+'|'+';'.join(q))
open(d+f'muda{n}.txt','a').write('\n'.join(muda)+'\n'); open(d+f'cid{n}.txt','w').write('\n'.join(L)+'\n'); print(len(muda),'estáveis trocadas;',sum('|' in l for l in L),'linhas')

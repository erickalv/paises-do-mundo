"""escreve cidades40.py: cidades estáveis herdadas de cidades39.py + as linhas novas de 1733-1749"""
import re
s=open('/home/user/b39/cidades39.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1750-1762','bloco 1733-1749').replace('cidades39.py [b39','cidades40.py [b40').replace("'b39-formas.json'","'b40-formas.json'").replace("s['y0']<=1762","s['y0']<=1785")
N=open('cid40.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]
    if n in novos: continue
    q=b.split(';')
    if not q[0].startswith('1750 '): continue
    x=q[0][5:]; est.append(f'{a}|1733 {x};1741 {x};1749 {x}')
open('cidades40.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

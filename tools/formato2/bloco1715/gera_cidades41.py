"""escreve cidades41.py: cidades estáveis herdadas de cidades40.py + as linhas novas de 1715-1732"""
import re
s=open('/home/user/b40/cidades40.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1733-1749','bloco 1715-1732').replace('cidades40.py [b40','cidades41.py [b41').replace("'b40-formas.json'","'b41-formas.json'").replace("s['y0']<=1762","s['y0']<=1785")
N=open('cid41.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]
    if n in novos: continue
    q=b.split(';')
    if not q[0].startswith('1733 '): continue
    x=q[0][5:]; est.append(f'{a}|1715 {x};1723 {x};1732 {x}')
open('cidades41.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

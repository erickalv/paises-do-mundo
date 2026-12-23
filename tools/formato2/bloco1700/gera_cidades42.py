"""escreve cidades42.py: cidades estáveis herdadas de cidades41.py + as linhas novas de 1700-1714"""
import re
s=open('/home/user/b41/cidades41.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1715-1732','bloco 1700-1714').replace('cidades41.py [b41','cidades42.py [b42').replace("'b41-formas.json'","'b42-formas.json'")
N=open('cid42.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]
    if n in novos or n in ('Azov','Basra','Maó','Trípoli-LY','Colônia_do_Sacramento'): continue   # já conferidas com outro nome em cid42.txt
    q=b.split(';')
    if not q[0].startswith('1715 '): continue
    x=q[0][5:]; est.append(f'{a}|1700 {x};1707 {x};1714 {x}')
cab=cab.replace('<=1785]','<=1885]')
open('cidades42.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

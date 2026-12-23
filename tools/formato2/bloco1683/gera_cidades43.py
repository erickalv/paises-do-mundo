"""escreve cidades43.py: cidades estáveis herdadas de cidades42.py + as linhas novas de 1683-1699"""
import re
s=open('/home/user/b42/cidades42.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1700-1714','bloco 1683-1699').replace('cidades42.py [b42','cidades43.py [b43').replace("'b42-formas.json'","'b43-formas.json'")
N=open('cid43.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]
    if n in novos or n in ('Basra','Colônia_do_Sacramento','San_Antonio','Azov_vila'): continue   # já conferidas com outro nome em cid43.txt
    q=b.split(';')
    if not q[0].startswith('1700 '): continue
    x=q[0][5:]; est.append(f'{a}|1683 {x};1691 {x};1699 {x}')
cab=cab.replace('<=1785]','<=1885]')
open('cidades43.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

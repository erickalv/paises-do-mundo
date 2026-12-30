"""escreve cidades44.py: cidades estáveis herdadas de cidades43.py + as linhas novas de 1660-1682"""
s=open('/home/user/b43/cidades43.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1683-1699','bloco 1660-1682').replace('cidades43.py [b43','cidades44.py [b44').replace("'b43-formas.json'","'b44-formas.json'")
N=open('cid44.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda44.txt').read().split()) if __import__('os').path.exists('muda44.txt') else set()   # mudaram de dono entre 1660 e 1682 e já estão em cid44.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1683 '): continue
    x=q[0][5:]; est.append(f'{a}|1660 {x};1671 {x};1682 {x}')
open('cidades44.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

"""escreve cidades45.py: cidades estáveis herdadas de cidades44.py + as linhas novas de 1650-1659"""
s=open('/home/user/b44/cidades44.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1660-1682','bloco 1650-1659').replace('cidades44.py [b44','cidades45.py [b45').replace("'b44-formas.json'","'b45-formas.json'")
N=open('cid45.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda45.txt').read().split()) if __import__('os').path.exists('muda45.txt') else set()   # mudaram de dono entre 1650 e 1659 e já estão em cid45.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1660 '): continue
    x=q[0][5:]; est.append(f'{a}|1650 {x};1655 {x};1659 {x}')
open('cidades45.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

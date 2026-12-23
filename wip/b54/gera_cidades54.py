"""escreve cidades54.py: cidades estáveis herdadas de cidades53.py + as linhas novas de 1450-1474"""
s=open('/home/user/b53/cidades53.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1475-1499','bloco 1450-1474').replace('cidades53.py [b53','cidades54.py [b54').replace("'b53-formas.json'","'b54-formas.json'")
N=open('cid54.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda54.txt').read().split()) if __import__('os').path.exists('muda54.txt') else set()   # mudaram de dono entre 1450 e 1475 e já estão em cid54.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1475 '): continue
    x=q[0][5:]; est.append(f'{a}|1450 {x};1462 {x};1474 {x}')
open('cidades54.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

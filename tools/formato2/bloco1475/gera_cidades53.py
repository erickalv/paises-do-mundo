"""escreve cidades53.py: cidades estáveis herdadas de cidades52.py + as linhas novas de 1475-1499"""
s=open('/home/user/b52/cidades52.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1500-1524','bloco 1475-1499').replace('cidades52.py [b52','cidades53.py [b53').replace("'b52-formas.json'","'b53-formas.json'")
N=open('cid53.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda53.txt').read().split()) if __import__('os').path.exists('muda53.txt') else set()   # mudaram de dono entre 1475 e 1500 e já estão em cid53.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1500 '): continue
    x=q[0][5:]; est.append(f'{a}|1475 {x};1487 {x};1499 {x}')
open('cidades53.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

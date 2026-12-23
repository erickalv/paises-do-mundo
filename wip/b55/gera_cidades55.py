"""escreve cidades55.py: cidades estáveis herdadas de cidades54.py + as linhas novas de 1425-1449"""
s=open('/home/user/b54/cidades54.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1450-1474','bloco 1425-1449').replace('cidades54.py [b54','cidades55.py [b55').replace("'b54-formas.json'","'b55-formas.json'")
N=open('cid55.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda55.txt').read().split()) if __import__('os').path.exists('muda55.txt') else set()   # mudaram de dono entre 1425 e 1450 e já estão em cid55.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1450 '): continue
    x=q[0][5:]; est.append(f'{a}|1425 {x};1437 {x};1449 {x}')
open('cidades55.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

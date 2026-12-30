"""escreve cidades57.py: cidades estáveis herdadas de cidades56.py + as linhas novas de 1375-1399"""
s=open('/home/user/b56/cidades56.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1400-1424','bloco 1375-1399').replace('cidades56.py [b56','cidades57.py [b57').replace("'b56-formas.json'","'b57-formas.json'")
N=open('cid57.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda57.txt').read().split()) if __import__('os').path.exists('muda57.txt') else set()   # mudaram de dono entre 1375 e 1400 e já estão em cid57.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1400 '): continue
    x=q[0][5:]; est.append(f'{a}|1375 {x};1387 {x};1399 {x}')
open('cidades57.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

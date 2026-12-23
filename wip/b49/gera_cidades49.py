"""escreve cidades49.py: cidades estáveis herdadas de cidades48.py + as linhas novas de 1575-1599"""
s=open('/home/user/b48/cidades48.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1600-1617','bloco 1575-1599').replace('cidades48.py [b48','cidades49.py [b49').replace("'b48-formas.json'","'b49-formas.json'")
N=open('cid49.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda49.txt').read().split()) if __import__('os').path.exists('muda49.txt') else set()   # mudaram de dono entre 1575 e 1600 e já estão em cid49.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1600 '): continue
    x=q[0][5:]; est.append(f'{a}|1575 {x};1587 {x};1599 {x}')
open('cidades49.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

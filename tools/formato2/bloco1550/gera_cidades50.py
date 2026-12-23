"""escreve cidades50.py: cidades estáveis herdadas de cidades49.py + as linhas novas de 1550-1574"""
s=open('/home/user/b49/cidades49.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1575-1599','bloco 1550-1574').replace('cidades49.py [b49','cidades50.py [b50').replace("'b49-formas.json'","'b50-formas.json'")
N=open('cid50.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda50.txt').read().split()) if __import__('os').path.exists('muda50.txt') else set()   # mudaram de dono entre 1550 e 1575 e já estão em cid50.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1575 '): continue
    x=q[0][5:]; est.append(f'{a}|1550 {x};1562 {x};1574 {x}')
open('cidades50.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

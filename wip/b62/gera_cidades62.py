"""escreve cidades62.py: cidades estáveis herdadas de cidades61.py + as linhas novas de 1250-1274"""
s=open('/home/user/b61/cidades61.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1275-1299','bloco 1250-1274').replace('cidades61.py [b61','cidades62.py [b62').replace("'b61-formas.json'","'b62-formas.json'")
N=open('cid62.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda62.txt').read().split()) if __import__('os').path.exists('muda62.txt') else set()   # mudaram de dono entre 1250 e 1275 e já estão em cid62.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1275 '): continue
    x=q[0][5:]; est.append(f'{a}|1250 {x};1262 {x};1274 {x}')
open('cidades62.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

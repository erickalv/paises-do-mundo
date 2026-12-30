"""escreve cidades60.py: cidades estáveis herdadas de cidades59.py + as linhas novas de 1300-1324"""
s=open('/home/user/b59/cidades59.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1325-1349','bloco 1300-1324').replace('cidades59.py [b59','cidades60.py [b60').replace("'b59-formas.json'","'b60-formas.json'")
N=open('cid60.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda60.txt').read().split()) if __import__('os').path.exists('muda60.txt') else set()   # mudaram de dono entre 1300 e 1325 e já estão em cid60.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1325 '): continue
    x=q[0][5:]; est.append(f'{a}|1300 {x};1312 {x};1324 {x}')
open('cidades60.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

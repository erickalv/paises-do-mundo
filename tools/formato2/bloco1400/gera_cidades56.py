"""escreve cidades56.py: cidades estáveis herdadas de cidades55.py + as linhas novas de 1400-1424"""
s=open('/home/user/b55/cidades55.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1425-1449','bloco 1400-1424').replace('cidades55.py [b55','cidades56.py [b56').replace("'b55-formas.json'","'b56-formas.json'")
N=open('cid56.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda56.txt').read().split()) if __import__('os').path.exists('muda56.txt') else set()   # mudaram de dono entre 1400 e 1425 e já estão em cid56.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1425 '): continue
    x=q[0][5:]; est.append(f'{a}|1400 {x};1412 {x};1424 {x}')
open('cidades56.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

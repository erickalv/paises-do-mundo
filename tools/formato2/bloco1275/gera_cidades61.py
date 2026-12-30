"""escreve cidades61.py: cidades estáveis herdadas de cidades60.py + as linhas novas de 1275-1299"""
s=open('/home/user/b60/cidades60.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1300-1324','bloco 1275-1299').replace('cidades60.py [b60','cidades61.py [b61').replace("'b60-formas.json'","'b61-formas.json'")
N=open('cid61.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda61.txt').read().split()) if __import__('os').path.exists('muda61.txt') else set()   # mudaram de dono entre 1275 e 1300 e já estão em cid61.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1300 '): continue
    x=q[0][5:]; est.append(f'{a}|1275 {x};1287 {x};1299 {x}')
open('cidades61.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

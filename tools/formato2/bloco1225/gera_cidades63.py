"""escreve cidades63.py: cidades estáveis herdadas de cidades62.py + as linhas novas de 1225-1249"""
s=open('/home/user/b62/cidades62.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1250-1274','bloco 1225-1249').replace('cidades62.py [b62','cidades63.py [b63').replace("'b62-formas.json'","'b63-formas.json'")
N=open('cid63.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda63.txt').read().split()) if __import__('os').path.exists('muda63.txt') else set()   # mudaram de dono entre 1225 e 1250 e já estão em cid63.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1250 '): continue
    x=q[0][5:]; est.append(f'{a}|1225 {x};1237 {x};1249 {x}')
open('cidades63.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

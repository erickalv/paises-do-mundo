"""escreve cidades64.py: cidades estáveis herdadas de cidades63.py + as linhas novas de 1200-1224"""
s=open('/home/user/b63/cidades63.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1225-1249','bloco 1200-1224').replace('cidades63.py [b63','cidades64.py [b64').replace("'b63-formas.json'","'b64-formas.json'")
N=open('cid64.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda64.txt').read().split()) if __import__('os').path.exists('muda64.txt') else set()   # mudaram de dono entre 1200 e 1225 e já estão em cid64.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1225 '): continue
    x=q[0][5:]; est.append(f'{a}|1200 {x};1212 {x};1224 {x}')
open('cidades64.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

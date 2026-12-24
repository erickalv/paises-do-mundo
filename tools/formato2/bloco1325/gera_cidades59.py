"""escreve cidades59.py: cidades estáveis herdadas de cidades58.py + as linhas novas de 1325-1349"""
s=open('/home/user/b58/cidades58.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1350-1374','bloco 1325-1349').replace('cidades58.py [b58','cidades59.py [b59').replace("'b58-formas.json'","'b59-formas.json'")
N=open('cid59.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda59.txt').read().split()) if __import__('os').path.exists('muda59.txt') else set()   # mudaram de dono entre 1325 e 1350 e já estão em cid59.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1350 '): continue
    x=q[0][5:]; est.append(f'{a}|1325 {x};1337 {x};1349 {x}')
open('cidades59.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

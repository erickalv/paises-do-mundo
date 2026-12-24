"""escreve cidades78.py: cidades estáveis herdadas de cidades77.py + as linhas novas de 850-874"""
s=open('/home/user/b77/cidades77.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 875-899','bloco 850-874').replace('cidades77.py [b77','cidades78.py [b78').replace("'b77-formas.json'","'b78-formas.json'")
N=open('cid78.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda78.txt').read().split()) if __import__('os').path.exists('muda78.txt') else set()   # mudaram de dono entre 850 e 875 e já estão em cid78.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('875 '): continue
    x=q[0][5:]; est.append(f'{a}|850 {x};862 {x};874 {x}')
open('cidades78.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

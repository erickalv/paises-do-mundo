"""escreve cidades72.py: cidades estáveis herdadas de cidades71.py + as linhas novas de 1000-1024"""
s=open('/home/user/b71/cidades71.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1025-1049','bloco 1000-1024').replace('cidades71.py [b71','cidades72.py [b72').replace("'b71-formas.json'","'b72-formas.json'")
N=open('cid72.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda72.txt').read().split()) if __import__('os').path.exists('muda72.txt') else set()   # mudaram de dono entre 1000 e 1025 e já estão em cid72.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1025 '): continue
    x=q[0][5:]; est.append(f'{a}|1000 {x};1012 {x};1024 {x}')
open('cidades72.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

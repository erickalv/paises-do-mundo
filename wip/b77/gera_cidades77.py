"""escreve cidades77.py: cidades estáveis herdadas de cidades76.py + as linhas novas de 875-899"""
s=open('/home/user/b76/cidades76.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 900-924','bloco 875-899').replace('cidades76.py [b76','cidades77.py [b77').replace("'b76-formas.json'","'b77-formas.json'")
N=open('cid77.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda77.txt').read().split()) if __import__('os').path.exists('muda77.txt') else set()   # mudaram de dono entre 875 e 900 e já estão em cid77.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('900 '): continue
    x=q[0][5:]; est.append(f'{a}|875 {x};887 {x};899 {x}')
open('cidades77.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

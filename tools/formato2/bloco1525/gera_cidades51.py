"""escreve cidades51.py: cidades estáveis herdadas de cidades50.py + as linhas novas de 1525-1549"""
s=open('/home/user/b50/cidades50.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1550-1574','bloco 1525-1549').replace('cidades50.py [b50','cidades51.py [b51').replace("'b50-formas.json'","'b51-formas.json'")
N=open('cid51.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda51.txt').read().split()) if __import__('os').path.exists('muda51.txt') else set()   # mudaram de dono entre 1525 e 1550 e já estão em cid51.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1550 '): continue
    x=q[0][5:]; est.append(f'{a}|1525 {x};1537 {x};1549 {x}')
open('cidades51.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

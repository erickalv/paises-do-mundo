"""escreve cidades76.py: cidades estáveis herdadas de cidades75.py + as linhas novas de 900-924"""
s=open('/home/user/b75/cidades75.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 925-949','bloco 900-924').replace('cidades75.py [b75','cidades76.py [b76').replace("'b75-formas.json'","'b76-formas.json'")
N=open('cid76.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda76.txt').read().split()) if __import__('os').path.exists('muda76.txt') else set()   # mudaram de dono entre 900 e 925 e já estão em cid76.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('925 '): continue
    x=q[0][5:]; est.append(f'{a}|900 {x};912 {x};924 {x}')
open('cidades76.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

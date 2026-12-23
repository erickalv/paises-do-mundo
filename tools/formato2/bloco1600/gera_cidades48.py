"""escreve cidades48.py: cidades estáveis herdadas de cidades47.py + as linhas novas de 1600-1617"""
s=open('/home/user/b47/cidades47.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1618-1634','bloco 1600-1617').replace('cidades47.py [b47','cidades48.py [b48').replace("'b47-formas.json'","'b48-formas.json'")
N=open('cid48.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda48.txt').read().split()) if __import__('os').path.exists('muda48.txt') else set()   # mudaram de dono entre 1600 e 1618 e já estão em cid48.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1618 '): continue
    x=q[0][5:]; est.append(f'{a}|1600 {x};1608 {x};1617 {x}')
open('cidades48.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

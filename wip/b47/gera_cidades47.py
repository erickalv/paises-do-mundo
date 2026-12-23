"""escreve cidades47.py: cidades estáveis herdadas de cidades46.py + as linhas novas de 1618-1634"""
s=open('/home/user/b46/cidades46.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1635-1649','bloco 1618-1634').replace('cidades46.py [b46','cidades47.py [b47').replace("'b46-formas.json'","'b47-formas.json'")
N=open('cid47.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda47.txt').read().split()) if __import__('os').path.exists('muda47.txt') else set()   # mudaram de dono entre 1618 e 1635 e já estão em cid47.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1635 '): continue
    x=q[0][5:]; est.append(f'{a}|1618 {x};1626 {x};1634 {x}')
open('cidades47.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

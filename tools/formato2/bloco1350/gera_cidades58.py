"""escreve cidades58.py: cidades estáveis herdadas de cidades57.py + as linhas novas de 1350-1374"""
s=open('/home/user/b57/cidades57.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1375-1399','bloco 1350-1374').replace('cidades57.py [b57','cidades58.py [b58').replace("'b57-formas.json'","'b58-formas.json'")
N=open('cid58.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda58.txt').read().split()) if __import__('os').path.exists('muda58.txt') else set()   # mudaram de dono entre 1350 e 1375 e já estão em cid58.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1375 '): continue
    x=q[0][5:]; est.append(f'{a}|1350 {x};1362 {x};1374 {x}')
open('cidades58.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

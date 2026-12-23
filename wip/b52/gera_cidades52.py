"""escreve cidades52.py: cidades estáveis herdadas de cidades51.py + as linhas novas de 1500-1524"""
s=open('/home/user/b51/cidades51.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1525-1549','bloco 1500-1524').replace('cidades51.py [b51','cidades52.py [b52').replace("'b51-formas.json'","'b52-formas.json'")
N=open('cid52.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda52.txt').read().split()) if __import__('os').path.exists('muda52.txt') else set()   # mudaram de dono entre 1500 e 1525 e já estão em cid52.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1525 '): continue
    x=q[0][5:]; est.append(f'{a}|1500 {x};1512 {x};1524 {x}')
open('cidades52.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

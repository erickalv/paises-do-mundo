"""escreve cidades71.py: cidades estáveis herdadas de cidades70.py + as linhas novas de 1025-1049"""
s=open('/home/user/b70/cidades70.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1050-1074','bloco 1025-1049').replace('cidades70.py [b70','cidades71.py [b71').replace("'b70-formas.json'","'b71-formas.json'")
N=open('cid71.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda71.txt').read().split()) if __import__('os').path.exists('muda71.txt') else set()   # mudaram de dono entre 1025 e 1050 e já estão em cid71.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1050 '): continue
    x=q[0][5:]; est.append(f'{a}|1025 {x};1037 {x};1049 {x}')
open('cidades71.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

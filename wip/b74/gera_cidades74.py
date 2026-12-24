"""escreve cidades74.py: cidades estáveis herdadas de cidades73.py + as linhas novas de 950-974"""
s=open('/home/user/b73/cidades73.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 975-999','bloco 950-974').replace('cidades73.py [b73','cidades74.py [b74').replace("'b73-formas.json'","'b74-formas.json'")
N=open('cid74.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda74.txt').read().split()) if __import__('os').path.exists('muda74.txt') else set()   # mudaram de dono entre 950 e 975 e já estão em cid74.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('975 '): continue
    x=q[0][5:]; est.append(f'{a}|950 {x};962 {x};974 {x}')
open('cidades74.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

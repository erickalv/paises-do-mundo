"""escreve cidades73.py: cidades estáveis herdadas de cidades72.py + as linhas novas de 975-999"""
s=open('/home/user/b72/cidades72.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1000-1024','bloco 975-999').replace('cidades72.py [b72','cidades73.py [b73').replace("'b72-formas.json'","'b73-formas.json'")
N=open('cid73.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda73.txt').read().split()) if __import__('os').path.exists('muda73.txt') else set()   # mudaram de dono entre 975 e 1000 e já estão em cid73.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1000 '): continue
    x=q[0][5:]; est.append(f'{a}|975 {x};987 {x};999 {x}')
open('cidades73.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

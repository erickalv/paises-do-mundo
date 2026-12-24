"""escreve cidades75.py: cidades estáveis herdadas de cidades74.py + as linhas novas de 925-949"""
s=open('/home/user/b74/cidades74.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 950-974','bloco 925-949').replace('cidades74.py [b74','cidades75.py [b75').replace("'b74-formas.json'","'b75-formas.json'")
N=open('cid75.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda75.txt').read().split()) if __import__('os').path.exists('muda75.txt') else set()   # mudaram de dono entre 925 e 950 e já estão em cid75.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('950 '): continue
    x=q[0][5:]; est.append(f'{a}|925 {x};937 {x};949 {x}')
open('cidades75.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

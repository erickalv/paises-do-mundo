"""escreve cidades79.py: cidades estáveis herdadas de cidades78.py + as linhas novas de 840-849"""
s=open('/home/user/b78/cidades78.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 850-874','bloco 840-849').replace('cidades78.py [b78','cidades79.py [b79').replace("'b78-formas.json'","'b79-formas.json'")
N=open('cid79.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda79.txt').read().split()) if __import__('os').path.exists('muda79.txt') else set()   # mudaram de dono entre 840 e 850 e já estão em cid79.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('850 '): continue
    x=q[0][5:]; est.append(f'{a}|840 {x};852 {x};849 {x}')
open('cidades79.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

"""escreve cidades70.py: cidades estáveis herdadas de cidades69.py + as linhas novas de 1050-1074"""
s=open('/home/user/b69/cidades69.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1075-1099','bloco 1050-1074').replace('cidades69.py [b69','cidades70.py [b70').replace("'b69-formas.json'","'b70-formas.json'")
N=open('cid70.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda70.txt').read().split()) if __import__('os').path.exists('muda70.txt') else set()   # mudaram de dono entre 1050 e 1075 e já estão em cid70.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1075 '): continue
    x=q[0][5:]; est.append(f'{a}|1050 {x};1062 {x};1074 {x}')
open('cidades70.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

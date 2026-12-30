"""escreve cidades69.py: cidades estáveis herdadas de cidades68.py + as linhas novas de 1075-1099"""
s=open('/home/user/b68/cidades68.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1100-1124','bloco 1075-1099').replace('cidades68.py [b68','cidades69.py [b69').replace("'b68-formas.json'","'b69-formas.json'")
N=open('cid69.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda69.txt').read().split()) if __import__('os').path.exists('muda69.txt') else set()   # mudaram de dono entre 1075 e 1100 e já estão em cid69.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1100 '): continue
    x=q[0][5:]; est.append(f'{a}|1075 {x};1087 {x};1099 {x}')
open('cidades69.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

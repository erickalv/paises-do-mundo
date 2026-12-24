"""escreve cidades66.py: cidades estáveis herdadas de cidades65.py + as linhas novas de 1150-1174"""
s=open('/home/user/b65/cidades65.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1175-1199','bloco 1150-1174').replace('cidades65.py [b65','cidades66.py [b66').replace("'b65-formas.json'","'b66-formas.json'")
N=open('cid66.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda66.txt').read().split()) if __import__('os').path.exists('muda66.txt') else set()   # mudaram de dono entre 1150 e 1175 e já estão em cid66.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1175 '): continue
    x=q[0][5:]; est.append(f'{a}|1150 {x};1162 {x};1174 {x}')
open('cidades66.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

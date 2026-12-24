"""escreve cidades65.py: cidades estáveis herdadas de cidades64.py + as linhas novas de 1175-1199"""
s=open('/home/user/b64/cidades64.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1200-1224','bloco 1175-1199').replace('cidades64.py [b64','cidades65.py [b65').replace("'b64-formas.json'","'b65-formas.json'")
N=open('cid65.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda65.txt').read().split()) if __import__('os').path.exists('muda65.txt') else set()   # mudaram de dono entre 1175 e 1200 e já estão em cid65.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1200 '): continue
    x=q[0][5:]; est.append(f'{a}|1175 {x};1187 {x};1199 {x}')
open('cidades65.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

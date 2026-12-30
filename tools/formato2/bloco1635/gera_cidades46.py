"""escreve cidades46.py: cidades estáveis herdadas de cidades45.py + as linhas novas de 1635-1649"""
s=open('/home/user/b45/cidades45.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1650-1659','bloco 1635-1649').replace('cidades45.py [b45','cidades46.py [b46').replace("'b45-formas.json'","'b46-formas.json'")
N=open('cid46.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda46.txt').read().split()) if __import__('os').path.exists('muda46.txt') else set()   # mudaram de dono entre 1635 e 1650 e já estão em cid46.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1650 '): continue
    x=q[0][5:]; est.append(f'{a}|1635 {x};1642 {x};1649 {x}')
open('cidades46.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

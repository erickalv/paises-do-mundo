"""escreve cidades68.py: cidades estáveis herdadas de cidades67.py + as linhas novas de 1100-1124"""
s=open('/home/user/b67/cidades67.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1125-1149','bloco 1100-1124').replace('cidades67.py [b67','cidades68.py [b68').replace("'b67-formas.json'","'b68-formas.json'")
N=open('cid68.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda68.txt').read().split()) if __import__('os').path.exists('muda68.txt') else set()   # mudaram de dono entre 1100 e 1125 e já estão em cid68.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1125 '): continue
    x=q[0][5:]; est.append(f'{a}|1100 {x};1112 {x};1124 {x}')
open('cidades68.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

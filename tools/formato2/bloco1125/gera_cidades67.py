"""escreve cidades67.py: cidades estáveis herdadas de cidades66.py + as linhas novas de 1125-1149"""
s=open('/home/user/b66/cidades66.py').read(); i=s.index("T='''")+5; j=s.index("'''",i)
cab,T,fim=s[:i],s[i:j],s[j:]
cab=cab.replace('bloco 1150-1174','bloco 1125-1149').replace('cidades66.py [b66','cidades67.py [b67').replace("'b66-formas.json'","'b67-formas.json'")
N=open('cid67.txt').read().strip(); novos={l.split(' ')[0] for l in N.splitlines()}
FORA=set(open('muda67.txt').read().split()) if __import__('os').path.exists('muda67.txt') else set()   # mudaram de dono entre 1125 e 1150 e já estão em cid67.txt com outro nome
est=[]
for l in T.splitlines():
    a,b=l.split('|'); n=a.split(' ')[0]; q=b.split(';')
    if n in novos or n in FORA or not q[0].startswith('1150 '): continue
    x=q[0][5:]; est.append(f'{a}|1125 {x};1137 {x};1149 {x}')
open('cidades67.py','w').write(cab+N+'\n'+'\n'.join(est)+fim); print(len(N.splitlines()),'novas',len(est),'estáveis')

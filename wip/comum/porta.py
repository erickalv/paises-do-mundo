"""copia os scripts depurados de um bloco para o anterior no tempo: python3 porta.py 50 51 1550 1525 (blocos de 25 anos)"""
import re,os,sys
a,b=sys.argv[1:3]; ya,yb=int(sys.argv[3]),int(sys.argv[4]); p=str(int(a)-1); A,B=f'/home/user/b{a}/',f'/home/user/b{b}/'
YA,YB=ya+25,ya                                  # primeiro ano do bloco seguinte (o de A e o de B)
M={str(ya):str(yb),str(ya+24):str(yb+24),str(ya+25):str(ya),str(ya+12):str(yb+12),str(ya+49):str(ya+24)}
SO=[("# interior do Brasil até 1869","for e,Y in _ganhou.items():"),("# margem leste do Paraná e Uruguai: sem governo","# corredor que o traçado de Puelmapu abria"),("# ==== acertos só deste bloco","# ---- a divisão do mundo"),("# ---- sudeste da América do Norte","# ---- a divisão do mundo"),("# Damão (1559) e Diu","engole((63.38")]   # acertos que já ficam gravados no bloco A
def tr(s,f):
    if f.startswith('emenda'):
        for i,j in SO:
            if i in s: x,y=s.index(i),s.index(j); s=s[:x]+s[y:]
        s=re.sub(r"DESDE=\{[^\n]*\}","DESDE={}",s,count=1)
    keep=[]
    def k(m): keep.append(m[0]); return f'\x02{len(keep)-1}\x03'
    s=re.sub(r"for p in \('b31'.*?\)",lambda m:k([m[0][:-1]+f",'b{a}')"] if f"'b{a}'" not in m[0] else [m[0]]),s)
    s=re.sub(r"for a in \('/home/user/relig\.txt'.*?\)",lambda m:k([re.sub(r",B33\+'religiao\d+\.txt','religiao\d+\.txt'\)",f",'/home/user/b{p}/religiao{p}.txt',B33+'religiao{a}.txt','religiao{b}.txt')",m[0])]),s)
    s=re.sub(r'(?<!\d)(%s)(?!\d)'%'|'.join(M),lambda m:M[m[1]],s)
    s=re.sub(r'(?<=[A-Za-z_])(?<!int)(%s|%s)(?!\d)'%(p,a),lambda m:{p:a,a:b}[m[1]],s)
    return re.sub('\x02(\\d+)\x03',lambda m:keep[int(m[1])],s)
F=f'emenda{a}.py indigenas{a}.py gera_cidades{a}.py licencas{a}.py vista{a}.py conf_fichas.py documenta.py finaliza.py monta{a}.py roda.py faz.sh prim.sh indigenas.sh refaz.sh refaz3.sh roda.sh emenda_confere.py'.split()
for f in F:
    g=f.replace(a,b); open(B+g,'w').write(tr(open(A+f).read(),f)); os.chmod(B+g,os.stat(A+f).st_mode)
# scripts sem número e ligações que faltarem no bloco novo; o blocoNN.py sai do bloco de origem com os anos trocados
import shutil,glob
for f in glob.glob(A+'*'):
    n=os.path.basename(f); g=B+n
    if os.path.lexists(g) or re.search(r'\d',n.replace('tab31','').replace('mapa31','')): continue
    if os.path.islink(f): os.symlink(os.readlink(f),g)
    elif n.endswith(('.py','.sh','.mjs')) and n!='geraponto.py': shutil.copy2(f,g)
for n in ('tab31.py','mapa31.py'):
    if os.path.exists(A+n) and not os.path.exists(B+n): shutil.copy2(A+n,B+n)
s=open(A+f'bloco{a}.py').read(); pr=re.search(r"PRIM=\{[^}]*\}",s)[0]; s=tr(s.replace(pr,'@PRIM@'),'bloco').replace('@PRIM@',pr if f'{a}:' in pr else pr[:-1]+f',{a}:{ya}}}')
open(B+f'bloco{b}.py','w').write(s)
# acertos próprios do bloco novo: extraNN.py = uma linha DESDE={...} (se houver) e o resto entra antes da divisão do mundo
x=B+f'extra{b}.py'; e=B+f'emenda{b}.py'
if os.path.exists(x):
    X=open(x).read(); s=open(e).read(); m=re.match(r'DESDE=\{[^\n]*\}\n',X)
    if m: s=s.replace('DESDE={}',m[0].strip(),1); X=X[m.end():]
    k='# ---- a divisão do mundo: só formas'; assert s.count(k)==1
    if X.strip(): s=s.replace(k,'# ==== acertos só deste bloco\n'+X.rstrip()+'\n'+k)
    open(e,'w').write(s)
d=B+'documenta.py'; N=dict(zip('50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78'.split(),'3.10b 3.11a 3.11b 4.1a 4.1b 4.2a 4.2b 4.3a 4.3b 4.4a 4.4b 4.5a 4.5b 4.6a 4.6b 4.7a 4.7b 4.8a 4.8b 4.9a 4.9b 4.10a 4.10b 4.11a 4.11b 4.12a 4.12b 4.13a 4.13b'.split())); s=open(d).read().replace('Bloco '+N[a],'Bloco '+N[b]); open(d,'w').write(s)

z=B+'faz.sh'; t=open(z).read()
if f' cidades{p} ' not in t: t=t.replace(f' cidades{a} ',f' cidades{a} cidades{p} ',1); open(z,'w').write(t)   # a prova do bloco anterior ao de origem também continua

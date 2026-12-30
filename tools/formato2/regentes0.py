"""python3 regentes0.py bNN ANO1 ANO2: como regentes.py, mas de bloco.pkl com funda.txt aplicado, antes de finaliza.py acabar"""
import pickle,sys,re,collections,io,contextlib
sys.path.insert(0,'/home/user'); import reforma
B,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; a,b=map(int,sys.argv[2:4])
with contextlib.redirect_stdout(io.StringIO()): reforma.aplica(E); reforma.funda(E)
Y=collections.defaultdict(set)
for f in B:
    for p,q,n in E[f['e']]['nomes']:
        if '(' in n: Y[n]|=set(range(max(a,f['y0'],p),min(b,f['y1'],q)+1))
for n in sorted(Y,key=lambda n:(min(Y[n],default=9999),n)):
    y=sorted(Y[n])
    if y: print(f'{y[0]}-{y[-1]}'+('' if len(y)==y[-1]-y[0]+1 else ' (com falhas)')+'|'+n)

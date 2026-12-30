"""Todas as provas de cidades numa passada só: lê as formas uma vez e responde as perguntas de cada cidades*.py (que também rodam sozinhas).
python3 provas.py b48-formas.json cidades48 cidades43 ... -> prova-<nome>.txt e um resumo na tela"""
import json,re,sys,os,pickle,gc,comp,shapely,numpy as np
from shapely.geometry import Polygon,Point
gc.disable(); E=pickle.load(open('bloco.pkl','rb'))[1]   # antes das formas: assim as geometrias dele já saíram da memória
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lejson import itens
S=[]; G=[]; I=[]
for i,s in enumerate(itens(sys.argv[1])):
    s.pop('k',None); S.append(s)
    for p in s.pop('p'): G.append(shapely.make_valid(Polygon(p[0],p[1:])) if len(p[0])>3 else Point(p[0][0])); I.append(i)
G=np.array(G,object); I=np.array(I); Y0=np.array([s['y0'] for s in S]); Y1=np.array([s['y1'] for s in S]); Q=shapely.STRtree(G); shapely.prepare(G)
V={}
nome=lambda i,y:next(n for a,b,n in E[S[i]['e']]['nomes'] if a<=y<=b)
def perto(lo,la,y):
    """[(forma, distância)] a menos de 1,5 km, na ordem em que o app as desenha"""
    p=Point(lo*100,la*100); k=Q.query(p.buffer(1.5)); k=k[(Y0[I[k]]<=y)&(y<=Y1[I[k]])]; d=shapely.distance(G[k],p); o={}
    for i,x in zip(I[k],d):
        if x<1.5: o[i]=min(x,o.get(i,9))
    return sorted(o.items())
def quem(lo,la,y,velho):
    L=perto(lo,la,y); dentro=[i for i,d in L if d==0]
    if L: return nome(L[-1][0] if velho or not dentro else dentro[-1],y)
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
mal=0
for m in sys.argv[2:]:
    s=open(m+'.py').read(); i=s.index("T='''")+5; T=s[i:s.index("'''",i)].strip('\n'); velho='p_=None' not in s; n=ok=0; o=[]
    for l in T.split('\n'):
        if m=='cidades':   # a primeira prova pergunta pelo código do território, não pelo nome
            c,lo,la,*r=l.split(); L=list(zip(r[::2],r[1::2]))
        else:
            c,r=l.split('|'); c,lo,la=c.rsplit(None,2); L=[t.split(' ',1) for t in re.split(r';(?! )',r)]
        for y,e in L:
            if m=='cidades': p=perto(float(lo),float(la),int(y)); q=S[p[-1][0]]['e'] if p else '-'; b=q==e
            else: q=quem(float(lo),float(la),int(y),velho); b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/'))
            n+=1; ok+=b
            if not b: o.append(f'DIFERE {c} {y} esperado {e} | veio {q}')
    o.append(f'{ok} de {n}'); open(f'prova-{m}.txt','w').write('\n'.join(o)+'\n'); print(m+':',o[-1],flush=True); mal+=n-ok
    if n-ok: print('\n'.join(o[:-1]))

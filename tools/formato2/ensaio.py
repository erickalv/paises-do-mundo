"""Ensaio barato de zonasNN.py (sem a divisão do mundo): pega erro de sintaxe, nome não definido, facção sem nome e lista onde devia haver texto, em segundos e não em 10 minutos.
Uso: python3 ensaio.py NN ANO1 ANO2 (de /home/user)"""
import sys,ast,collections,re,json,types,os
N,A1,A2=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
os.chdir(f'/home/user/b{N}'); sys.path[:0]=[f'/home/user/b{N}','/home/user/paises-do-mundo/tools/formato2']
from shapely.geometry import box,Polygon,Point,shape
from shapely.ops import unary_union
from shapely import make_valid
import cidade
CX=box(-170,-60,175,80); ANOS=range(A1,A2+1)
class DD(dict):
    def __missing__(s,k): return box(0,0,1,1)
class Terra(dict):
    def __missing__(s,k): return []
g=dict(json=json,collections=collections,re=re,os=os,sys=sys,box=box,Polygon=Polygon,Point=Point,shape=shape,unary_union=unary_union,make_valid=make_valid,cidade=cidade,ANOS=ANOS,NE=DD(),B=DD(),CID=cidade.le(),_t=__import__('time'),_t0=0,pickle=__import__('pickle'))
g['partes']=lambda x:list(getattr(x,'geoms',[x])); g['pol']=lambda x:x; g['km2']=lambda x:1; g['limpo']=lambda x,r=0:x
vistos=collections.defaultdict(set)
g['zona']=lambda dom,p,**k:{f:box(0,0,1,1) for _,_,f in p}
g['faixa']=lambda *p:Polygon(p)
G1=lambda *a,**k:box(0,0,1,1)
for n in ('adm','cl','ohm','sem','h','f23','d3'): g[n]=G1
for k in range(23,int(N)): g[f'f{k}']=G1; g[f'o{k}']=G1; g[f'd{k}']=lambda *a,**k:None
def anos(t):
    out=[]
    for p in str(t).split():
        a,_,b=p.partition('-'); out+=range(int(a),int(b or a)+1)
    return out
g['anos']=anos; g['corta']=g['como']=g['ren']=g['rt']=g['seq']=lambda *a,**k:None
g['D']={y:Terra() for y in ANOS}; g['divide']=lambda a:Terra(); g['um']=lambda *a:a[0]+'…'; g['tem']=lambda ini,ano=0:[ini+'…']; g['T_']=lambda ini,*a:[ini+'…']; g['quem']=lambda *a:''
import multiprocessing
class P_:
    def __enter__(s): return s
    def __exit__(s,*a): pass
    def map(s,f,l,chunksize=1): return [f(q) for q in l]
multiprocessing.get_context=lambda *a:types.SimpleNamespace(Pool=lambda n:P_())
arq=types.ModuleType('arquipelago'); arq.celulas=lambda *a:None; arq.donos=lambda *a:[]; arq.IOH=''; sys.modules['arquipelago']=arq
g['poe']=lambda nome,t,*a:(g['Z'].append([nome,anos(t)[0],anos(t)[-1],None,0,'']),None)[1]
FIXO={k:v for k,v in g.items() if callable(v)}
erros=0
def roda(arq,avisa):
    global erros
    for nd in ast.parse(open(arq).read()).body:
        if not avisa and not isinstance(nd,(ast.Assign,ast.FunctionDef,ast.Import,ast.ImportFrom)): continue
        if isinstance(nd,ast.FunctionDef) and nd.name in FIXO: continue
        try: exec(compile(ast.Module([nd],[]),arq,'exec'),g)
        except Exception as e:
            if avisa: erros+=1; print(f'{arq}:{nd.lineno}: {type(e).__name__}: {str(e)[:150]}')
            else:
                for t in getattr(nd,'targets',[]):
                    for q in ast.walk(t):
                        if isinstance(q,ast.Name): g[q.id]='«'+q.id+'»'
        for k,v in FIXO.items(): g[k]=v
import io,contextlib
b=io.StringIO()
with contextlib.redirect_stdout(b): roda(f'nomes{N}.py',False)
if os.path.exists(f'africa{N}.py'):
    with contextlib.redirect_stdout(b): roda(f'africa{N}.py',False)
b=io.StringIO()
with contextlib.redirect_stdout(b): roda(f'zonas{N}.py',True)
print('\n'.join(l[:220] for l in b.getvalue().split('\n') if l and not l.endswith('sem chão') and not re.search(r' \d+$',l)))
usa=collections.defaultdict(set)
for z in g.get('Z',[]): usa[z[0]]|=set(range(z[1],z[2]+1))
json.dump({k:[min(v),max(v)] for k,v in usa.items() if isinstance(k,str)},open(f'/tmp/zonas{N}.json','w'),ensure_ascii=False)
ruins=[k for k in usa if not isinstance(k,str)]; print(len(usa),'nomes em zonas;',erros,'erros; não texto:',ruins[:3])

"""relgap.py [PASTA_COM_OS_ASSETS] [--grava]: religião dos anos do mapa novo em que religion.json e hist2.json não dizem nada.
Regras: tools/religion/rules-novo.txt primeiro, depois tools/religion/rules.txt (mesmo formato; "-" = deixar sem religião de propósito).
Escreve em /tmp/relgap: feito.txt (o que foi preenchido e por qual linha), nada.txt (nenhuma regra) e trac.txt (regra "-"). Com --grava junta tudo no campo "r" de hist2.json. Pode repetir."""
import sys,json,os,collections,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__)); G='--grava' in sys.argv; P=[x for x in sys.argv[1:] if x!='--grava']; REL=os.path.join(D,'../religion')
s=iu.spec_from_file_location('gr',os.path.join(REL,'gen-religion.py')); sys.path.insert(0,REL); gr=iu.module_from_spec(s); s.loader.exec_module(gr)
rules=gr.read_rules(os.path.join(REL,'rules-novo.txt'))+gr.read_rules(os.path.join(REL,'rules.txt'))
sys.argv=['efet.py','x']+P; sys.path.insert(0,D); from efet import *
os.makedirs('/tmp/relgap',exist_ok=True)
ch=collections.defaultdict(list); nada=collections.defaultdict(list); trac=collections.defaultdict(list); feito=collections.Counter()
for k,n,i,j,r,v in linhas(RJ,'r'):
    if r is not None: continue
    f=lambda y:next(((c,m) for c,a,z,rx,m in rules if a<=y<=z and rx.search(n)),(None,0))
    for a,z,(c,m) in trechos(f,range(i,j+1)):
        if c is None: nada[(k,n)].append((a,z))
        elif c=='-': trac[(k,n)].append((a,z))
        else: ch[k].append([a,z,gr.LABELS[c]]); feito[(n,gr.LABELS[c],m)]+=z-a+1
def mostra(d,arq):
    with open(arq,'w') as f:
        for (k,n),L in sorted(d.items(),key=lambda x:x[0][1]):
            tt=next((q[2] for q in U[k].get('t',[]) if q[0]<=L[0][0]<=q[1]),None) or at(LT.get(n,[]),L[0][0])
            print(n,'|',tt,'|',(at(U[k].get('o',[]),L[0][0]) or '')[:110],'|',' '.join(f'{p}-{q}' for p,q in L),file=f)
mostra(nada,'/tmp/relgap/nada.txt'); mostra(trac,'/tmp/relgap/trac.txt')
with open('/tmp/relgap/feito.txt','w') as f:
    for (n,l,m),c in sorted(feito.items()): print(n,'|',l,'|',m,'|',c,file=f)
print('preenchidos',len({x[0] for x in feito}),'sem regra',len(nada),'regra "-"',len(trac))
if G:
    H=json.load(open(A+'hist2.json'))
    for k,L in ch.items():
        Y={y:v for a,z,v in H['u'][k].get('r',[])+L for y in range(a,z+1)}; o=[]
        for y in sorted(Y):
            if o and o[-1][1]==y-1 and o[-1][2]==Y[y]: o[-1][1]=y
            else: o.append([y,y,Y[y]])
        H['u'][k]['r']=o
    open(A+'hist2.json','w').write(json.dumps(H,ensure_ascii=False,separators=(',',':')))

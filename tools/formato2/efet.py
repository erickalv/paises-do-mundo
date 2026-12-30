"""efet.py: o que o app mostra de cada nome, ano a ano (leaders.json e religion.json primeiro; as fichas de hist2.json só nos anos em que o nome não tem nada, como Data.kt withNew). Também cruza forma de governo com o nome.
python3 efet.py tipos|relig [PASTA_COM_OS_ASSETS]"""
import json,sys,re,os,collections
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../android/app/src/main/'); A=R+'assets/' if len(sys.argv)<3 else sys.argv[2]+'/'; modo=sys.argv[1]
U=json.load(open(A+'hist2.json'))['u']; LJ=json.load(open(A+'leaders.json')); RJ=json.load(open(A+'religion.json'))
LT=LJ['t'] if 't' in LJ and isinstance(LJ['t'],dict) else {k:v['t'] for k,v in LJ.items() if isinstance(v,dict) and 't' in v}
S=re.sub(r'\s+',' ',open(R+'java/br/erick/paises/AppModel.kt').read())
K=[(m[1],m[2]) for m in re.finditer(r'(?:dep|form)\("([^"]+)", "([^"]+)"\)',S)]; FO={m[1] for m in re.finditer(r'form\("([^"]+)", ',S)}
def base(t):
    if t is None: return None
    if 'Sacro Império' in t: return 'Estados do Sacro Império'
    x=t.split(' (')[0].strip(); return next((l for l,r in K if re.match('('+r+')',x)),'?'+x)
at=lambda L,y:next((q[2] for q in L if q[0]<=y<=q[1]),None)
def trechos(f,anos):
    o=[]
    for y in anos:
        v=f(y)
        if o and o[-1][1]==y-1 and o[-1][2]==v: o[-1][1]=y
        else: o.append([y,y,v])
    return o
def linhas(J,campo):
    for k,u in U.items():
        P=[(q[0],q[1]) for q in u['p']]
        for a,z,n in u['n']:
            Y=sorted({y for p,q in P for y in range(max(a,p),min(z,q)+1)})
            if not Y: continue
            old=J.get(n,[]); new=u.get(campo,[])
            for i,j,v in trechos(lambda y:(at(old,y) or at(new,y),bool(at(old,y))),Y): yield k,n,i,j,v[0],v[1]
if __name__=='__main__':
    if modo=='tipos':
        for k,n,i,j,t,velho in linhas(LT,'t'):
            bn=base(n.split(' (')[0]) if not n.startswith('Sacro') else None
            if t is None: print('SEM |',k,'|',n,'|',i,j); continue
            bt=base(t)
            if bt[0]=='?': print('FORA |',k,'|',n,'|',t,i,j)
            if bn and bn[0]!='?' and bn!=bt: print(('J' if velho else 'H'),bn,'|',bt,'|',k,'|',n,'|',t,'|',i,j)
    else:
        g=collections.defaultdict(list)
        T={}
        for k,n,i,j,t,v in linhas(LT,'t'):
            for y in range(i,j+1): T[(k,n,y)]=t
        for k,n,i,j,r,v in linhas(RJ,'r'):
            if r is None: g[(base(T.get((k,n,i))),k,n)].append((i,j))
        for (b_,k,n),L in sorted(g.items(),key=str): print(b_,'|',k,'|',n,'|',(at(U[k].get('o',[]),L[0][0]) or '')[:60],'|',' '.join(f'{p}-{q}' for p,q in L))

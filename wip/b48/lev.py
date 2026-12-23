"""o que o mapa do app e o OpenHistoricalMap têm em 1600-1649 e não em 1650"""
import pickle,collections
ER=pickle.load(open('eras.pkl','rb')); ER[1650]=pickle.load(open('../b43/eras.pkl','rb'))[1650]; base=set(ER[1650])
A=collections.defaultdict(list)
for y in range(1600,1650):
    for n in ER[y]:
        if n not in base: A[n].append(y)
print('APP'); [print(' ',n,v[0],v[-1],len(v)) for n,v in sorted(A.items())]
N=collections.defaultdict(list); [N[n].append(y) for n in base for y in range(1600,1650) if n not in ER[y]]
print('SÓ DEPOIS'); [print(' ',n,'falta em',v[0],v[-1]) for n,v in sorted(N.items())]
B=pickle.load(open('bruto.pkl','rb')); OH={r['id']:r for r in pickle.load(open('ohm.pkl','rb'))}
print('OHM por país: muda antes de 1650')
for a,(o,f) in sorted(B.items()):
    l=[]
    for y in range(1600,1649):
        x={i for i in f[o[y]]}; z={i for i in f[o[y+1]]}
        d=[OH[i]['n']+'-' for i in x-z if i]+[OH[i]['n']+'+' for i in z-x if i]
        if d: l.append(f'{y}>{y+1}: '+', '.join(d))
    if l: print(' ',a,' | '.join(l)[:900])

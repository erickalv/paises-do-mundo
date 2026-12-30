import json,glob,sys,collections
sys.path.insert(0,'.')
from controle import pts,M
from wiki import rev
import os
def texto(k,y):
    I=json.load(open('rev/indice.json')) if os.path.exists('rev/indice.json') else {}
    v=I.get(k,{}).get(str(y))
    if v and os.path.exists(f'rev/{v[0]}.json'): return json.load(open(f'rev/{v[0]}.json'))
    r=rev(M[k][0][0],f'{y}-12-31'); return [r[0],r[1][:10],r[2]] if r else None
if __name__=='__main__':
    for a in sys.argv[1:]:
        k,y=a.split(':'); t=texto(k,y); P=pts(t[2]); C=collections.defaultdict(list)
        for p in P: C[p[2]].append(p[4])
        print('==',k,y,t[:2],len(P))
        for m,l in sorted(C.items(),key=lambda x:-len(x[1]))[:22]: print('  ',m,len(l),l[:3]+l[len(l)//2:len(l)//2+3])

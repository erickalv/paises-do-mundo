"""python3 nomesdoano.py bNN ANO [km]: nomes que aparecem de fato no mapa em 31/dez do ano (com lugar do rótulo), para ler um a um e achar nome fora da época"""
import json,sys
d=json.load(open(f'/home/user/{sys.argv[1]}/{sys.argv[1]}-hist2.json')); y=int(sys.argv[2]); L=[]
for k,u in d['u'].items():
    p=[q for q in u.get('p',[]) if q[0]<=y<=q[1]]
    if not p: continue
    n=[q[2] for q in u['n'] if q[0]<=y<=q[1]]
    L.append((n[0] if n else k,round(p[0][2]/100,1),round(p[0][3]/100,1),p[0][4]))
print(len(L)); print(' · '.join(f'{n} {x},{z}' if len(sys.argv)>3 else n for n,x,z,_ in sorted(L)))

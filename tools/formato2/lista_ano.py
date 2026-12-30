"""python3 lista_ano.py bNN-formas.json ANO [regex]: nomes em vigor no ano (rápido, sem carregar o JSON)"""
import re,sys,mmap
y=int(sys.argv[2]); q=re.compile(sys.argv[3]) if len(sys.argv)>3 else None; S={}
with open(sys.argv[1],'rb') as f:
    m=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
    for x in re.finditer(rb'"n": ?"([^"]*)", ?"y0": ?(-?\d+), ?"y1": ?(-?\d+)',m):
        n=x[1].decode(); n=n.encode().decode('unicode_escape') if '\\u' in n else n; a,b=int(x[2]),int(x[3])
        if a<=y<=b and (not q or q.search(n)): S.setdefault(n,(a,b))
for n in sorted(S): print(n,*S[n])

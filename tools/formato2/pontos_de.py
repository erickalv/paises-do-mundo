"""pontos_de.py bNN ANO 'regex': pedaços visíveis (grade de 0,25 grau) dos territórios cujo nome casa com a expressão: nº de pontos, centro e vizinhos. Para achar um governo antes de existir."""
import sys,re,collections,numpy as np
src=open('/home/user/visiveis.py').read().split("if sys.argv[-1]=='ilhas':")[0]
exec(src)
V=set()
for k,n in T.items():
    if k in V or not rx.search(n): continue
    V.add(k); q=[k]; viz=set()
    for i,j in q:
        for a in (-1,0,1):
            for b in (-1,0,1):
                t=(i+a,j+b); m=T.get(t)
                if m==n:
                    if t not in V: V.add(t); q.append(t)
                elif m: viz.add(m)
    print(n[:50],len(q),'em',f"{np.mean([X[a] for a,_ in q]):.1f},{np.mean([Y[b] for _,b in q]):.1f}",'|',' / '.join(sorted(viz))[:150])

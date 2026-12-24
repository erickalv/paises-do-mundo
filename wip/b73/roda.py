import time as _t; _t0=_t.time()
exec(open('bloco73.py').read()); print('divisão',round(_t.time()-_t0),flush=True)
exec(open('acertos73.py').read()); print('acertos',flush=True)
exec(open('zonas73.py').read()); print('zonas desenhadas',round(_t.time()-_t0),flush=True)
v=dict(D); v['Z']=[(n,a,b,g) for n,a,b,g,_,_ in Z]; pickle.dump(v,open('d2.pkl','wb')); print(len(Z),'zonas')
exec(open('monta73.py').read())
pickle.dump((FORMAS,NOMES,{k:sorted(v) for k,v in usa.items()}),open('m3.pkl','wb')); print(len(FORMAS),'formas',len(NOMES),'nomes',round(_t.time()-_t0))
novos=[n for n in usa if not any(n in ERAS[y] for y in ANOS)]; print(len(FORMAS),'formas',len(usa),'nomes; vértices',sum(len(p.exterior.coords) for f in FORMAS for p in partes(f['g'])))
print('NOVOS'); [print(n,min(usa[n]),max(usa[n])) for n in sorted(novos)]
print('VELHOS',sorted(set(usa)-set(novos)))
for y in ANOS:
    s=[n for n in ERAS[y] if n not in P[y] and not any(z[0]==n and z[1]<=y<=z[2] for z in Z3)]; print(y,'sumiram:',s)

open('mot.txt','w').write('\n'.join(f'{a} <- {b}: {len(l)} anos {l[0][0]}-{l[-1][0]} max {max(q for _,q in l)}' for (a,b),l in sorted(MOT.items(),key=lambda t:t[0])))

exec(open('bloco31.py').read().split('# ---------- 1.')[0]); src=open('bloco31.py').read(); exec(src[src.index('def anos(t)'):src.index('CC={}')]); exec(src[src.index('CC={}'):src.index('exec(open')]); D,Z=pickle.load(open('dz.pkl','rb')); exec(open('monta31.py').read())
pickle.dump((FORMAS,NOMES,{n:sorted(v) for n,v in usa.items()}),open('m3.pkl','wb'))
novos=[n for n in usa if not any(n in ERAS[y] for y in ANOS)]; print(len(FORMAS),'formas',len(usa),'nomes; vértices',sum(len(p.exterior.coords) for f in FORMAS for p in partes(f['g'])))
print('NOVOS'); [print(n,min(usa[n]),max(usa[n])) for n in sorted(novos)]
print('VELHOS',sorted(set(usa)-set(novos)))
for y in ANOS:
    s=[n for n in ERAS[y] if n not in P[y] and not any(z[0]==n and z[1]<=y<=z[2] for z in Z3)]; print(y,'sumiram:',s)

open('mot.txt','w').write('\n'.join(f'{a} <- {b}: {len(l)} anos {l[0][0]}-{l[-1][0]} max {max(q for _,q in l)}' for (a,b),l in sorted(MOT.items(),key=lambda t:t[0])))

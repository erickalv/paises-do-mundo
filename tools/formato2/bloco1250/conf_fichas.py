import pickle,re
F,NM,US=pickle.load(open('m3.pkl','rb')); ER=pickle.load(open('eras.pkl','rb')); DE={v["nomes"][-1][2] for v in pickle.load(open("../b61/bloco.pkl","rb"))[1].values()}
T={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas62.txt') if l.strip() and l[0]!='#'}
nov=[n for n in US if not any(n in ER[y] for y in range(1250,1275))]
print('faltam',[(n,min(US[n]),max(US[n])) for n in nov if n not in T and n not in DE]); print('sobram',[n for n in T if n not in US])
for n,t in T.items(): 
    if len(t)!=4: print('campo',n,len(t))
    if t[2][0]=='=' and n in US:
        f=[y for y in US[n] if not any(q in ER[y] for q in t[2][1:].split("/"))]
        if f: print('band',n,t[2],f)

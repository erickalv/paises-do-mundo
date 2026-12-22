import pickle,re
F,NM,US=pickle.load(open('m3.pkl','rb')); ER=pickle.load(open('eras.pkl','rb'))
T={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas35.txt') if l.strip() and l[0]!='#'}
nov=[n for n in US if not any(n in ER[y] for y in range(1815,1840))]
print('faltam',[(n,min(US[n]),max(US[n])) for n in nov if n not in T]); print('sobram',[n for n in T if n not in nov])
for n,t in T.items(): 
    if len(t)!=4: print('campo',n,len(t))
    if t[2][0]=='=' and n in US:
        f=[y for y in US[n] if t[2][1:] not in ER[y]]
        if f: print('band',n,t[2],f)

"""datas lidas na Wikipedia x pontos31.txt: aponta as discordâncias"""
import json,re,collections,cidade,sys
V=json.load(open('verif.json')); C=cidade.le(); ME='January February March April May June July August September October November December'.split()
AL={'Saint Petersburg':'Leningrad','Orël':'Oryol','Kholm':'Kholm, Kholmsky District, Novgorod Oblast','Kirov':'Kirov, Kaluga Oblast','Gagarin':'Gagarin, Smolensk Oblast','Vyaz’ma':'Vyazma','Donets’k':'Donetsk','Dnipropetrovs’k':'Dnipro'}
key=lambda x:AL.get(x,x.replace('’','').replace('”',''))
m='('+'|'.join(ME)+')'; DT=rf'(?:(\d\d?)(?:st|nd|rd|th)? (?:of )?{m},? (\d{{4}})|{m} (\d\d?)(?:st|nd|rd|th)?,? (\d{{4}})|{m},? (\d{{4}}))'
def data(g): 
    if g[0]: return int(g[2]),ME.index(g[1])+1,int(g[0])
    if g[4]: return int(g[5]),ME.index(g[3])+1,int(g[4])
    return int(g[7]),ME.index(g[6])+1,15
def fatos(ss):
    I=[];S=[];E=[]
    for s in ss:
        s=s.replace('&nbsp;',' ')
        for x in re.finditer(rf'(?:from|between|since) {DT} (?:to|until|till|and|through|–) {DT}',s): 
            g=x.groups(); I.append((data(g[:8]),data(g[8:]),s))
        for x in re.finditer(DT,s):
            d=data(x.groups()); pre=s[max(0,x.start()-120):x.start()].lower(); v=re.findall(r'liberat|recaptur|retak|retook|regain|occupied|captured|seized|fell|conquered|taken|took',pre)
            if v: E.append((d,v[-1],s))
    return I,E
regs=sys.argv[1].split(','); 
T=collections.defaultdict(dict)
for (r,y),l in ((k,v) for k,v in C.items() if isinstance(k,tuple)):
    if r in regs:
        for a,b,f,x in l: T[r,x][y]=f
for (r,x),F in sorted(T.items()):
    u,ss=V.get(key(x),(None,[])); I,E=fatos(ss)
    if not ss: continue
    ys=sorted(F); 
    if len(sys.argv)>2: ss=[s for s in ss if any(str(y) in s or str(y+1) in s for y in range(ys[0]-1,ys[-1]+1))]
    if ss: print(f"{x} [{' '.join(str(y%100)+F[y] for y in ys)}] "+' || '.join(re.sub(r'\s+',' ',s.replace('&nbsp;',' '))[:int(sys.argv[2]) if len(sys.argv)>2 else 200] for s in ss[:5]))

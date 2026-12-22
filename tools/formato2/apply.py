import json, sys, collections
sys.path.insert(0,'/home/user/paises-do-mundo/tools')
from histjson import load_history
h=load_history('/home/user/paises-do-mundo/android/app/src/main/assets/history.json')
atuais=set()
for e in h['eras']:
    if e['y1']<1000 or e['y0']>1300: continue
    for u in e['u']:
        if u[0]: atuais.add(u[0])
wd=json.load(open('names-wd.json')); d=json.load(open('eu-linked.json'))
m=collections.Counter()
for s in d:
    s.pop('ps',None); area=s.pop('pt',None)
    if s['f']=='Cliopatria':
        v=wd.get(s['n']); 
        if v: s['wd']=v[0]
        if v and v[1]: s['pt']=v[1]
    else:
        if area: s['pt']=area
    if s.get('pt') in atuais: s['app']=s['pt']; m['casa']+=1
    elif s.get('pt'): m['nome novo']+=1
    else: m['sem nome pt']+=1
print(m)
json.dump(d,open('eu-named.json','w'),separators=(',',':'),ensure_ascii=False)
json.dump(sorted(n for n,v in wd.items() if not v[1]),open('sem-rotulo.json','w'),ensure_ascii=False,indent=1)

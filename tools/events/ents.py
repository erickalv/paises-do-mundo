"""fetch full entities (wbgetentities, cached in ents/) for the qids of raw_*.json, their locations, countries and capitals"""
import json,os,glob,sys,time
from wd import api
os.makedirs('ents',exist_ok=True)
def load(ids):
    need=[q for q in ids if not os.path.exists(f'ents/{q}.json')]
    for i in range(0,len(need),50):
        r=api('www.wikidata.org',{'action':'wbgetentities','ids':'|'.join(need[i:i+50]),'props':'labels|claims|sitelinks','languages':'pt|en|pt-br'})
        for k,e in r.get('entities',{}).items():
            json.dump(e,open(f'ents/{k}.json','w'))
        time.sleep(0.5)
    return {q:json.load(open(f'ents/{q}.json')) for q in ids if os.path.exists(f'ents/{q}.json')}
def vals(e,p):
    out=[]
    for c in e.get('claims',{}).get(p,[]):
        if c.get('rank')=='deprecated': continue
        dv=c['mainsnak'].get('datavalue')
        if dv: out.append((dv['value'],c))
    return out
if __name__=='__main__':
    q=set()
    for f in glob.glob('raw_*.json'):
        for x in json.load(open(f)): q.add(x['e']['value'].rsplit('/',1)[1])
    E=load(sorted(q)); print('events',len(E))
    sec=set()
    for e in E.values():
        for v,_ in vals(e,'P276')+vals(e,'P17'):
            if isinstance(v,dict) and 'id' in v: sec.add(v['id'])
    S=load(sorted(sec)); print('places',len(S))
    cap=set()
    for e in S.values():
        for v,_ in vals(e,'P36'):
            if 'id' in v: cap.add(v['id'])
    C=load(sorted(cap)); print('capitals',len(C))

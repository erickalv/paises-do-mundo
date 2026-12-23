"""Geometria das divisões internas de 1750-1799 no OpenHistoricalMap (CC0). r.json: Sacro Império e vizinhos (q.txt); r2.json: resto do mundo, níveis 3 a 5 (q2.txt)"""
import json,subprocess,time,pickle
A=json.load(open('r.json'))['elements']; B=json.load(open('r2.json'))['elements']
ja={r['id'] for r in pickle.load(open('/home/user/b36/ohmde/hre.pkl','rb'))}
MENOR=('Amt ','Vogtei','Distrikt','Kreis','Bailiwick','Plebis','Dipartimento','Provincia di','Prefecture','Département','Departement')
ids=set()
for r in A+B:
    t=r['tags']; l=t.get('admin_level','9'); n=t.get('name:en') or t.get('name',''); de=r in A
    if any(k in n for k in MENOR) or 'British Empire' in n: continue
    if l in('2','3','4') or (l=='5' and r['id'] in {x['id'] for x in A}) or (l=='6' and n.startswith(('County','Lordship','Imperial','Duchy','Republic','Signori','Princ','Herrschaft'))): ids.add(r['id'])
print(len(ids),'já baixadas',len(ids&ja)); json.dump(sorted(ids),open('ids.json','w')); ids=sorted(ids-ja); out=[]
for k in range(0,len(ids),60):
    q='[out:json][timeout:200];relation(id:%s);out geom;'%','.join(map(str,ids[k:k+60])); e=[]
    for _ in range(4):
        p=subprocess.run(['curl','-s','-A','research-script/1.0','--data-urlencode','data='+q,'https://overpass-api.openhistoricalmap.org/api/interpreter'],capture_output=True,timeout=280)
        try: e=json.loads(p.stdout)['elements']; break
        except Exception: print('de novo',p.stdout[:200],flush=True); time.sleep(8)
    out+=e; print(k,len(e),len(p.stdout),flush=True)
json.dump(out,open('geo.json','w')); print('baixadas',len(out),'de',len(ids))

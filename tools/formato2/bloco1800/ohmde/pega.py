import json,subprocess,sys,time
R={r['id']:r for f in('r.json','r2.json') for r in json.load(open(f))['elements']}
ids=[]
r1={r['id'] for r in json.load(open('r.json'))['elements']}
for i,r in R.items():
    t=r['tags']; l=t.get('admin_level','9'); n=t.get('name:en') or t.get('name','')
    if (t.get('end_date') or '9999')<='1801-01-01' and (t.get('end_date') or '9999')<'1800-12-31': continue
    if i in r1 and l in '2345' and 'British Empire' not in n: ids.append(i)
    if i in r1 and l=='6' and not any(k in n for k in('Distrikt','Amt ','Kreis','Vogtei','Bezirk','Departement')): ids.append(i)
EX=[2696923,2696924,2696926,2696927,2747198,2832649,2832651,2747001,2980086,2692793,2692803,2692878,2692879,2692880,2693738,2744901,2744902,2747243,2958068,2958070,2830336,2922107,2922008,2922413,2923306,2923408,2922144,2922111,2961603,2847582,2961606,2807216,2855427,2696816,2696285,2741765,2741766,2741767,2741768,2746529,2694163,2929116,2974112,2979973]
ids=sorted(set(ids)|set(EX)); print(len(ids))
json.dump([],open('_','w'))
out=[]
for k in range(0,len(ids),60):
    q='[out:json][timeout:200];relation(id:%s);out geom;'%','.join(map(str,ids[k:k+60]))
    for t in range(4):
        p=subprocess.run(['curl','-s','-A','research-script/1.0','--data-urlencode','data='+q,'https://overpass-api.openhistoricalmap.org/api/interpreter'],capture_output=True,timeout=280)
        try: e=json.loads(p.stdout)['elements']; break
        except Exception as x: print('de novo',p.stdout[:200]); time.sleep(8)
    out+=e; print(k,len(e),len(p.stdout),flush=True)
json.dump(out,open('geo.json','w'))

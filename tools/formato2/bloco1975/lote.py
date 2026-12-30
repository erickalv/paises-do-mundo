"""Baixa em poucas chamadas as revisões de 31/dez de cada ano: lista de ids da página e depois o texto em lotes.
Guarda em rev/<título>-<ano>.json: [id, data, texto]"""
import gzip,json,os,sys,time,urllib.request,urllib.parse,urllib.error
from controle import M,pts
os.makedirs('rev',exist_ok=True)
def api(**k):
    k.update(format='json',formatversion=2,action='query',maxlag=5)
    for t in range(8):
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(k),headers={'User-Agent':'research-script/1.0','Accept-Encoding':'gzip'}),timeout=90)
            b=r.read(); b=gzip.decompress(b) if r.headers.get('content-encoding')=='gzip' else b; d=json.loads(b)
            if 'error' in d: print(d['error']['code'],flush=True); time.sleep(10); continue
            time.sleep(1); return d
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            w=int(e.headers.get('retry-after',20))+1; print('429',w,flush=True); time.sleep(w)
    raise SystemExit('limite')
def anos(t,a,b):
    R=[]; c={}
    while 1:
        d=api(prop='revisions',titles=t,rvprop='ids|timestamp',rvlimit=500,rvstart=f'{b}-12-31T23:59:59Z',rvdir='older',redirects=1,**c); p=d['query']['pages'][0]
        R+=[(r['timestamp'][:10],r['revid']) for r in p.get('revisions',[])]
        if 'continue' not in d or (R and R[-1][0]<f'{a}-01-01'): break
        c={'rvcontinue':d['continue']['rvcontinue']}
    return {y:next(((i,s) for s,i in R if s<=f'{y}-12-31'),None) for y in range(a,b+1)}
def baixa(t,a,b):
    A=anos(t,a,b); falta=sorted({v[0] for y,v in A.items() if v and not os.path.exists(f'rev/{v[0]}.json')})
    for i in range(0,len(falta),4):
        d=api(prop='revisions',revids='|'.join(map(str,falta[i:i+4])),rvprop='ids|timestamp|content',rvslots='main')
        for p in d['query']['pages']:
            for r in p.get('revisions',[]): json.dump([r['revid'],r['timestamp'][:10],r['slots']['main'].get('content','')],open(f'rev/{r["revid"]}.json','w'))
    return A
if __name__=='__main__':
    I=json.load(open('rev/indice.json')) if os.path.exists('rev/indice.json') else {}
    alvo=[(k,t,a,b) for k,(ts,a,b) in M.items() for t in ts if k in sys.argv[1:]]+[(x.split('=')[0],x.split('=')[1],int(x.split('=')[2]),int(x.split('=')[3])) for x in sys.argv[1:] if '=' in x]
    for k,t,a,b in alvo:
        A=baixa(t,a,b); I[k]={y:v for y,v in A.items()}; json.dump(I,open('rev/indice.json','w')); print(k,t,{y:v and v[1] for y,v in A.items()},flush=True)

"""Texto de uma página da Wikipedia como estava numa data. rev(titulo, 'AAAA-12-31', lang)"""
import json,os,time,urllib.request,urllib.parse,urllib.error,hashlib
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'cache'); os.makedirs(C,exist_ok=True)
def api(lang='en',**k):
    k.update(format='json',formatversion=2); u=f'https://{lang}.wikipedia.org/w/api.php?'+urllib.parse.urlencode(k); f=os.path.join(C,hashlib.md5(u.encode()).hexdigest())
    if os.path.exists(f): return json.load(open(f))
    for t in range(6):
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=60).read(); d=json.loads(b); open(f,'wb').write(b); time.sleep(.4); return d
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get('retry-after',15))+1)
    raise SystemExit('limite da Wikipedia')
def rev(t,d,lang='en'):
    p=api(lang,action='query',prop='revisions',titles=t,rvprop='ids|timestamp|content',rvslots='main',rvlimit=1,rvstart=d+'T23:59:59Z',rvdir='older',redirects=1)['query']['pages'][0]
    if 'revisions' not in p: return None
    r=p['revisions'][0]; return r['revid'],r['timestamp'],r['slots']['main'].get('content','')

"""Baixa em lotes os artigos citados como fonte (texto e id da versão) -> art/<título>.json"""
import json,os,sys,re
from lote import api
T=[l.strip() for l in open('artigos.txt') if l.strip()]
falta=[t for t in T if not os.path.exists('art/'+t.replace('/','_')+'.json')]
for i in range(0,len(falta),8):
    d=api(prop='revisions',titles='|'.join(falta[i:i+8]),rvprop='ids|timestamp|content',rvslots='main',redirects=1)['query']; vol={x['to']:x['from'] for k in('redirects','normalized') for x in d.get(k,[])}
    for p in d['pages']:
        t=p['title']; t0=vol.get(t,t); t0=vol.get(t0,t0)
        if 'revisions' not in p: print('não achado',t); continue
        r=p['revisions'][0]; json.dump([r['revid'],r['timestamp'][:10],t,r['slots']['main']['content']],open('art/'+(t0 if t0 in T else t).replace('/','_')+'.json','w'))
print(len(os.listdir('art')),'artigos')

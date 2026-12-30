"""baixa artigos (wikitexto) em lote e guarda em wiki/<título>.txt; python3 wp.py [-] títulos separados por linha no stdin"""
import os,sys,json,re
src=open('lote.py').read(); exec(src[:src.index('def anos(')].replace('from controle import M,pts',''))
T=[l.strip() for l in sys.stdin if l.strip()]; arq=lambda t:'wiki/'+t.replace('/','_')+'.txt'
T=[t for t in dict.fromkeys(T) if not os.path.exists(arq(t))]
for i in range(0,len(T),20):
    d=api(prop='revisions',titles='|'.join(T[i:i+20]),rvprop='content',rvslots='main',redirects=1)['query']
    red={x['from']:x['to'] for x in d.get('normalized',[])+d.get('redirects',[])}; P={p['title']:p['revisions'][0]['slots']['main']['content'] for p in d['pages'] if 'revisions' in p}
    for t in T[i:i+20]:
        k=t
        for _ in range(3): k=red.get(k,k)
        if k in P: open(arq(t),'w').write(('#→ '+k+'\n' if k!=t else '')+P[k])
        else: print('AUSENTE',t)

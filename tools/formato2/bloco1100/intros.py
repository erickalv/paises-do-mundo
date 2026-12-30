import re,json,sys
src=open('lote.py').read(); exec(src[:src.index('def anos(')].replace('from controle import M,pts',''))
T=sorted({l.rstrip('\n').split('|')[4] for l in open('fichas33.txt') if l.strip() and l[0]!='#'}); R={}
for i in range(0,len(T),20):
    c={}
    while 1:
        d=api(prop='extracts',exintro=1,explaintext=1,exlimit=20,titles='|'.join(T[i:i+20]),redirects=1,**c); q=d['query']
        red={x['from']:x['to'] for x in q.get('redirects',[])+q.get('normalized',[])}
        for p in q['pages']: R[p['title']]=p.get('extract') or R.get(p['title']) or ('AUSENTE' if p.get('missing') else '')
        for a,b in red.items(): R['>'+a]=b
        if 'continue' not in d: break
        c=d['continue']
json.dump(R,open('intros.json','w'),ensure_ascii=False)
for t in T:
    k=R.get('>'+t,t); k=R.get('>'+k,k); print('##',t,'->',k if k!=t else '','|',re.sub(r'\s+',' ',R.get(k,'???'))[:420])

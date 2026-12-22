import re,json
src=open('lote.py').read(); exec(src[:src.index('def anos(')].replace('from controle import M,pts',''))
T='Republic of the Rif|Chinese Soviet Republic|Raj of Sarawak|South Russia (1919–1920)|Provisional Government of the Northern Region|Provisional Priamurye Government|Persian Socialist Soviet Republic|Azerbaijan People\'s Government|Second East Turkestan Republic|First East Turkestan Republic|Mengjiang|East Hebei Autonomous Government|General Government|Italian Regency of Carnaro|Free State of Fiume|Yan\'an Soviet|Sultanate of Hobyo|Majeerteen Sultanate|Operational Zone of the Adriatic Littoral|Operational Zone of the Alpine Foothills|Francoist Spain|Second Spanish Republic|Republic of Mahabad'.split('|')
R={}
for i in range(0,len(T),8):
    d=api(titles='|'.join(T[i:i+8]),prop='revisions',rvprop='content',rvslots='main',redirects=1)
    for p in d['query']['pages']: R[p['title']]=p.get('revisions',[{}])[0].get('slots',{}).get('main',{}).get('content','')
json.dump(R,open('lid.json','w'),ensure_ascii=False)
for t,x in R.items():
    print('##',t)
    for m in re.finditer(r'\|\s*((?:year_)?(?:leader|deputy|representative)\d*|title_(?:leader|deputy)\d*)\s*=\s*([^\n]*)',x): print('  ',m[1],m[2][:160])

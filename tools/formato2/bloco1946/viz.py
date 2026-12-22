"""Mudanças de fronteira dentro do bloco: compara versões seguidas do mesmo país no OpenHistoricalMap.
python3 viz.py -> viz.json: [país, data, ganhou|perdeu, km², caixa]"""
import json,re,subprocess,collections,os
import ohm
from zonas import km2
L=json.load(open('ohm-lista.json'))
G={'Poland':'Poland','URSS':'Soviet Union','Netherlands':'Netherlands','France':'France','Italy':'Italy','Jordan':'Jordan|Transjordan','Saudi':'Saudi Arabia','Iraq':'Iraq|Hashemite Kingdom of Iraq','Sudan':'Sudan','Egypt':'Kingdom of Egypt|Republic of Egypt|United Arab Republic|Egypt','Morocco':'Morocco','Indonesia':'Indonesia','India':'India|Dominion of India','Pakistan':'Pakistan|Dominion of Pakistan','China':"People's Republic of China",'Greece':'Greece','Argentina':'Argentina','Ecuador':'Ecuador','Venezuela':'Venezuela|United States of Venezuela','Iran':'Iran','Thailand':'Thailand','Czecho':'Czechoslovak Republic|Czechoslovakia|Czechoslovak Socialist Republic','Oman':'Oman|Sultanate of Muscat and Oman','NYemen':'Kingdom of Yemen|North Yemen','Kuwait':'Kuwait|Protectorate of Kuwait','Finland':'Finland','WGer':'West Germany','EGer':'East Germany','NKorea':r'North Korea.*','SVietnam':'South Vietnam|State of Vietnam','Nigeria':'Federation of Nigeria|First Nigerian Republic|Colony and Protectorate of Nigeria','Congo':'Belgian Congo|Congo-L.*|Congo-K.*','Bhutan':'Bhutan','Turkey':'Turkey','Uruguay':'Uruguay','SAfrica':'Union of South Africa|South Africa','Uganda':'Uganda|Protectorate of Uganda','Kenya':'Kenya|British Kenya','Somali':'Somali.*Republic','Mauritania':'Mauritania.*','GoldCoast':'Ghana|Gold Coast Colony','Brazil':'Brazil','Nicaragua':'Nicaragua','Libya':'Libya','Austria':'Austria','Belgium':'Belgium','Denmark':'Denmark','Syria':'Syrian.*Republic','Qatar':'.*Qatar','Spain':'Spain','Portugal':'Portugal','Malaysia':'Malaysia','NZ':'.*New Zealand','Ukraine':'Ukrainian SSR','Georgia':'Georgian SSR'}
out=[]
import sys
for k,p in G.items():
    v=sorted([x for x in L if re.fullmatch(p,x['tags'].get('name:en') or x['tags'].get('name') or '') and (x['tags'].get('end_date')or'9')>='1946' and (x['tags'].get('start_date')or'0')<'1975' and x['tags'].get('admin_level')in('2','3')],key=lambda x:x['tags'].get('start_date') or '0')
    ids=[str(x['id']) for x in v if not os.path.exists(f'ohm/{x["id"]}.json')]
    for i in range(0,len(ids),6):
        for _ in range(3):
            r=subprocess.run(['python3','ohm.py',*ids[i:i+6]],capture_output=True,text=True)
            if all(os.path.exists(f'ohm/{j}.json') for j in ids[i:i+6]): break
    g=[]
    for x in v:
        try: s=ohm.forma(x['id']); g.append((x,s.buffer(0)))
        except Exception as e: print('erro',k,x['id'],str(e)[:60])
    for (a,ga),(b,gb) in zip(g,g[1:]):
        for t,d in(('ganhou',gb.difference(ga)),('perdeu',ga.difference(gb))):
            for q in getattr(d.buffer(-.004).buffer(.004),'geoms',[d.buffer(-.004).buffer(.004)]):
                if q.is_empty or km2(q)<60: continue
                c=q.representative_point(); r=[k,b['tags'].get('start_date'),t,round(km2(q)),[round(z,2) for z in q.bounds],a['id'],b['id']]; out.append(r); print(*r,flush=True)
json.dump(out,open('viz.json','w'))

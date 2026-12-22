"""O que a Wikipedia não deu: 1º o que o bloco 2000–2026 já tinha; 2º lugar habitado de mesmo nome no Wikidata, dentro do país da região"""
import json,urllib.request,urllib.parse,collections,re,time
P={'china':['Q148'],'vietna':['Q881'],'vietsul':['Q881'],'laos':['Q819'],'camboja':['Q424'],'mianmar':['Q836'],'kmt':['Q836'],'indonesia':['Q252'],'biafra':['Q1033'],'catanga':['Q974'],'kasai':['Q974'],'simba':['Q974'],'iemen':['Q805'],'curdos':['Q796'],'cuba':['Q241'],'sind':['Q843']}
ALT={'Harad, Yemen':['Haradh','Harad'],'Salavan, Laos':['Salavan','Saravane','Salavan District'],'Đắk Glei district':['Đắk Glei','Đắk Glei District','Đắk Glei district'],'Nam Trà My district':['Nam Trà My','Nam Trà My District','Nam Trà My district'],'Mergasor':['Mergasor','Mergasur','Mêrgesor'],'Phin District':['Phin District','Muang Phin','Phin'],'Midi, Yemen':['Midi','Maydi'],'Takaw':['Takaw','Ta-kaw'],'Mong Pan, Shan State':['Mong Pan','Mongpan'],'Khong District':['Khong District','Muang Khong','Muang Không'],"Ansai, Yan'an":['Ansai District','Ansai'],"Bei'an, Heilongjiang":["Bei'an","Bei'an City"],'Poko, Democratic Republic of the Congo':['Poko'],'Kampong Speu (city)':['Kampong Speu','Krong Chbar Mon','Chbar Mon'],'Marib':['Marib',"Ma'rib"],'Kabinda, Lomami':['Kabinda'],'Kajo Keji':['Kajo Keji','Kajo-Keji','Kajo Kaji'],"Lumbala N'guimbo":["Lumbala N'guimbo",'Lumbala Nguimbo'],'Cafunfo':['Cafunfo','Kafunfo'],'Azhara':['Azhara'],'Dolinsky, Chechen Republic':['Dolinsky','Dolinskoye'],'Kapanga':['Kapanga'],'Aysha, Ethiopia':['Aysha','Ayesha'],'Goba, Ethiopia':['Goba','Bale Goba'],'Gode, Ethiopia':['Gode','Godey'],'Shilavo':['Shilavo','Shilabo'],'Khojavend':['Khojavend','Martuni'],'Mijek':['Mijek','Miyek'],'Tappita':['Tappita','Tapeta','Tappeh'],'Mitwaba':['Mitwaba'],'Mong Mao':['Mong Mao','Mongmao'],'Tangyan':['Tangyan','Tang-yan'],'Namphan':['Namphan','Nam Hpan'],'Pangwaun':['Pangwaun','Pangwun'],'Palaly':['Palaly','Palali'],'Karora':['Karora'],'Batina, Croatia':['Batina'],'Lata, Georgia':['Lata'],'Boku, Papua New Guinea':['Boku'],'Silu, Myanmar':['Silu','Mong Hpen','Hsi-lu'],'Lainya':['Lainya'],'Petropavlovskaya, Chechen Republic':['Petropavlovskaya'],'Shatoy, Chechen Republic':['Shatoy'],'Tio, Eritrea':['Tio',"Ti'o",'Tiyo'],'Usora':['Usora','Jelah','Žabljak'],'Mundri, South Sudan':['Mundri'],'Matman':['Matman','Metman']}
C=json.load(open('coords.json')); V=json.load(open('../b21/coords.json')); F={}
for l in open('pontos-extra.txt'):
    if l.strip() and l[0]!='#':
        r,_,_,t=l.strip().split('|')
        for x in t.split(';'):
            if x not in C:
                if x in V: C[x]=V[x]
                else: F[x]=P[r]
D=collections.defaultdict(list); it=list(F.items())
for k in range(0,len(it),25):
    v=' '.join(f'({json.dumps(n,ensure_ascii=False)}@en wd:{q} {json.dumps(t,ensure_ascii=False)})' for t,Q in it[k:k+25] for q in Q for n in ALT.get(t,[t.split(',')[0]]))
    q=f'''SELECT ?t ?i ?c ?tl WHERE {{ VALUES (?n ?p ?t) {{ {v} }} ?i rdfs:label|skos:altLabel ?n; wdt:P17 ?p; wdt:P625 ?c. OPTIONAL {{ ?i wdt:P31 ?ty. ?ty rdfs:label ?tl. FILTER(LANG(?tl)="en") }} }}'''
    r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json',data=urllib.parse.urlencode({'query':q}).encode(),headers={'User-Agent':'research-script/1.0'}),timeout=60)
    for b in json.load(r)['results']['bindings']: D[b['t']['value']].append((b['i']['value'].split('/')[-1],[round(float(z),3) for z in re.findall(r'[-\d.]+',b['c']['value'])][::-1],b.get('tl',{}).get('value','')))
    time.sleep(2)
BOM=re.compile('city|town|village|settlement|municipality|commune|locality|capital|human|district|county',re.I)
O={}
for t in F:
    L=sorted(D.get(t,[]),key=lambda x:(not re.search('city|town|village|settlement|human',x[2]),not BOM.search(x[2])))
    pos={tuple(x[1]) for x in L}
    if L: C[t]=L[0][1]; O[t]=L[0]
    far=max((abs(a[0]-b[0])+abs(a[1]-b[1]) for a in pos for b in pos),default=0)
    print('FALTA' if not L else 'VER' if far>.4 else 'ok',t,L[:1] if far<=.4 else L[:6])
json.dump(C,open('coords.json','w'),indent=0); json.dump(O,open('coords-wd.json','w'),ensure_ascii=False,indent=0)

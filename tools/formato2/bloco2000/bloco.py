"""Bloco 2.1 (2000-2026, mundo inteiro): Estados e governos que o mapa de hoje não mostra, com fonte de cada data.
python3 bloco.py formas.json nomes.json   -> formas no formato de monta.py
A base do bloco continua a ser o mapa de países de hoje (Natural Earth 10m), que já traz as fronteiras reais do período;
aqui só entram os territórios em que quem governava em 31/dez não era o país daquele mapa.
Regra de entrada: governo próprio (ou administração estrangeira) num território contínuo em 31/dez, com data confirmada e forma aberta."""
import json,re,sys,collections,os
from zonas import *
from marcas import texto
from controle import pts
from shapely.prepared import prep
NE=paises()
DISP={}
for f in json.load(open('ne/ne_10m_admin_0_disputed_areas.geojson'))['features']: DISP.setdefault(f['properties']['BRK_A3'],make_valid(shape(f['geometry'])))
ADM=collections.defaultdict(dict)
for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']:
    p=f['properties']; ADM[p['adm0_a3']][p['name']]=make_valid(shape(f['geometry']))
CO=json.load(open('coords.json'))
def extra(r,y):
    out=[]
    for l in open('pontos-extra.txt'):
        if not l.strip() or l[0]=='#': continue
        a,f,an,t=l.strip().split('|'); b,c=map(int,an.split('-'))
        if a==r and b<=y<=c: out+=[(CO[x][0],CO[x][1],f) for x in t.split(';') if x in CO]
    return out
_B={}
def _buf(d):
    if id(d) not in _B: _B[id(d)]=prep(d.simplify(.02).buffer(.15)); _K.append(d)
    return _B[id(d)]
_K=[]
def modulo(k,y,mapa,dom,outros='gov'):
    """pontos da Wikipedia no ano; mapa: {cor: facção}; cor fora do mapa = outros (None = ignora)"""
    t=texto(k,y)
    if not t: return []
    L=[]; B=_buf(dom)
    for la,lo,m,_,n in pts(t[2]):
        c=cor(m)
        if not c: continue
        c=re.sub(r'_(hill|base|air|ind|industry|oil|naval)$','',c); f=mapa.get(c,outros)
        if f and B.contains(Point(lo,la)): L.append((la,lo,f))
    return L
# ---- entidades: nome por trecho, bandeira, situação ("pertence a"), forma de governo, fontes ----
E={}
def ent(k,nomes,sit,fontes,band=None,forma=None): E[k]=dict(nomes=nomes if isinstance(nomes,list) else [[-9999,9999,nomes]],sit=sit,fontes=fontes,band=band,forma=forma)
FORMAS=[]   # (entidade, y0, y1, geometria, fonte da forma, certeza 0|2)
def poe(k,y0,y1,g,f,c=2):
    if g is not None and not g.is_empty: FORMAS.append(dict(e=k,y0=y0,y1=y1,g=g,f=f,c=c))
W='Wikipedia'; T=W+': Timeline of geopolitical changes (2000–present)'; N='Natural Earth 10m (domínio público)'; Z=W+' (mapa detalhado, CC BY-SA 4.0): '
# 1. governos separatistas estáveis
ent('b-abkhazia','Abkházia','disputada (governo próprio; reivindicada pela Geórgia)',[W+': Abkhazia',T+' (12/ago/2008)','Cliopatria 1992–2024 (Russian-occupied territories)'])
g=zona(DISP['B35'],extra('abkhazia',2005)); poe('b-abkhazia',2000,2007,g['abk'],N+' + cidades: vale do Kodori com a Geórgia',0); poe('b-abkhazia',2008,2026,DISP['B35'],N)
ent('b-ossetia','Ossétia do Sul','disputada (governo próprio; reivindicada pela Geórgia)',[W+': South Ossetia',T+' (11/ago/2008)','Cliopatria 1992–2024 (Russian-occupied territories)'])
g=zona(DISP['B37'],extra('ossetia',2005)); poe('b-ossetia',2000,2007,g['oss'],N+' + cidades: Akhalgori com a Geórgia',0); poe('b-ossetia',2008,2026,DISP['B37'],N)
ent('b-transnistria','Transnístria','disputada (governo próprio; reivindicada pela Moldávia)',[W+': Transnistria','OSCE/Natural Earth: governo próprio desde 1992'])
poe('b-transnistria',2000,2026,DISP['B36'],N)
ent('b-artsaque',[[1991,2016,'República do Alto Carabaque'],[2017,2023,'República de Artsaque']],'disputada (governo próprio; reivindicada pelo Azerbaijão)',[T+' (21/fev/2017, 10/nov/2020, 20/set/2023)','OpenHistoricalMap 2748556 e 2748557 (CC0)'])
from shapely.geometry import LineString
from shapely.ops import polygonize
OH={}
for e in json.load(open('artsakh.json'))['elements']:
    L=[LineString([(p['lon'],p['lat']) for p in m['geometry']]) for m in e['members'] if m['type']=='way' and m.get('role')!='inner' and len(m.get('geometry') or [])>1]; OH[e['id']]=unary_union(list(polygonize(unary_union(L))))
poe('b-artsaque',2000,2019,OH[2748556],'OpenHistoricalMap 2748556 (CC0)'); poe('b-artsaque',2020,2022,OH[2748557],'OpenHistoricalMap 2748557 (CC0)')
ent('b-chipre-norte','Chipre do Norte','disputado (governo próprio, com tropas turcas; reivindicado por Chipre)',[W+': Northern Cyprus','OpenHistoricalMap 2801348','Cliopatria 1976–2024'])
poe('b-chipre-norte',2000,2026,DISP['B20'],N)
ent('b-chipre-onu','Zona-tampão da ONU em Chipre','administrada pela ONU (UNFICYP)',[W+': United Nations Buffer Zone in Cyprus'],band='h:un'); poe('b-chipre-onu',2000,2026,DISP['B43'],N)
ent('b-somalilandia','Somalilândia','disputada (governo próprio; reivindicada pela Somália)',[W+': Somaliland','OpenHistoricalMap 2803443',T+' (26/dez/2025)'])
# 2. administração da ONU e ocupações
ent('b-kosovo-onu','Kosovo (administração da ONU)','administrado pela ONU (Resolução 1244); formalmente parte da Sérvia',[W+': United Nations Interim Administration Mission in Kosovo',T+' (17/fev/2008)','Cliopatria 2000–2005 (Kosovo à parte)'],band='h:un'); poe('b-kosovo-onu',2000,2007,DISP['B57'],N)
ent('b-gola','Colinas de Golã','disputadas (controladas por Israel)',[W+': Golan Heights','Resolução 497 da ONU'],band='x:il'); poe('b-gola',2000,2026,DISP['B16'],N)
ent('b-gola-zona','Zona ocupada por Israel no sul da Síria','território da Síria (controlada por Israel)',[T+' (8/dez/2024)',Z+'Syrian Civil War'],band='x:il'); poe('b-gola-zona',2024,2026,DISP['B49'],N+': zona da UNDOF')
ent('b-saara-marrocos','Saara Ocidental (parte controlada pelo Marrocos)','disputado (controlado pelo Marrocos)',[W+': Western Sahara','ONU: território não autônomo','OpenHistoricalMap 2803494'],band='x:ma'); poe('b-saara-marrocos',2000,2026,DISP['B19'],N)
ent('b-abyei','Abyei','disputada entre o Sudão e o Sudão do Sul (força da ONU, UNISFA)',[W+': Abyei',T+' (9/jul/2011)']); poe('b-abyei',2011,2026,DISP['B13'],N)
bk=NE['CMR'].intersection(shape({'type':'Polygon','coordinates':[[(8.4,4.4),(8.78,4.4),(8.75,4.75),(8.65,4.9),(8.4,4.9),(8.4,4.4)]]}))
ent('b-bakassi','Bakassi','disputada (controlada pela Nigéria)',[W+': Bakassi',T+' (14/ago/2008)'],band='x:ng'); poe('b-bakassi',2000,2005,bk,N+' + limite do Rio del Rey',0)
# 3. governos rivais em guerras civis (pontos de controle por cidade)
ent('b-alianca-norte','Afeganistão (Aliança do Norte)','governo rival do Talibã, reconhecido pela ONU',[W+': Northern Alliance','Cliopatria 2000–2005 (Afghanistan)',T+' (5/set/2000)'],band='h:af92')
cl=[make_valid(shape(f['geometry'])) for f in json.load(open('clio-afg.json'))]; poe('b-alianca-norte',2000,2000,cl[0].intersection(NE['AFG']),'Cliopatria (CC BY 4.0)',0)
ent('b-curdistao-iraque','Curdistão iraquiano','governo próprio desde 1991, fora do controle de Bagdá; território do Iraque',[W+': Kurdistan Region',W+': Iraqi Kurdistan'])
poe('b-curdistao-iraque',2000,2002,unary_union([ADM['IRQ'][n] for n in('Dihok','Arbil','As-Sulaymaniyah')]),N+' (províncias)',0)
ent('b-tamil','Tamil Eelam (LTTE)','disputado (controlado pelos Tigres Tâmeis; território do Sri Lanka)',[W+': Liberation Tigers of Tamil Eelam',W+': Battle of Kilinochchi (2008–2009)'])
poe('b-tamil',2000,2008,unary_union([ADM['LKA'][n] for n in('Mulativ','Kilinŏchchi')]),N+' (distritos de Kilinochchi e Mullaitivu)',0)
ent('b-anjouan','Anjouan','separada de fato das Comores (1997–2002)',[W+': Anjouan',T+' (10/mar/2002)']); poe('b-anjouan',2000,2001,ADM['COM']['Andjouân'],N)
CV=ADM['CIV']; norte=unary_union([CV[n] for n in('Savanes','Denguélé','Worodougou','Bafing','Vallée du Bandama','Dix-Huit Montagnes')]+[CV['Zanzan'].intersection(box(-10,8.6,0,12)) if False else CV['Zanzan'].intersection(shape({'type':'Polygon','coordinates':[[(-10,8.6),(0,8.6),(0,12),(-10,12),(-10,8.6)]]}))])
ent('b-costa-marfim-norte','Costa do Marfim (norte, Forças Novas)','controlada pelas Forças Novas; território da Costa do Marfim',[W+': First Ivorian Civil War',W+': Forces Nouvelles de Côte d\'Ivoire']); poe('b-costa-marfim-norte',2002,2006,norte,N+' (regiões do norte)',0)
ent('b-mali-norte','Norte do Mali (grupos islamistas)','controlado pelo Ansar Dine e aliados; território do Mali',[T+' (12/jul/2012)',W+': Northern Mali conflict']); poe('b-mali-norte',2012,2012,unary_union([ADM['MLI'][n] for n in ADM['MLI'] if n in('Timbuktu','Tombouctou','Gao','Kidal')]),N+' (regiões de Timbuktu, Gao e Kidal)',0)
ent('b-kidal','Kidal (Coordenação dos Movimentos de Azauade)','controlada pela Coordenação dos Movimentos de Azauade; território do Mali',[W+': Coordination of Azawad Movements',W+': Battle of Kidal (2023)']); poe('b-kidal',2014,2022,ADM['MLI']['Kidal'],N+' (região de Kidal)',0)
ent('b-donetsk','República Popular de Donetsk','disputada (governo separatista apoiado pela Rússia; território da Ucrânia)',[T+' (11/mai/2014, 20/fev/2015, 30/set/2022)']); poe('b-donetsk',2014,2021,DISP['C02'],N)
ent('b-lugansk','República Popular de Lugansk','disputada (governo separatista apoiado pela Rússia; território da Ucrânia)',[T+' (11/mai/2014, 20/fev/2015, 30/set/2022)']); poe('b-lugansk',2014,2021,DISP['C03'],N)
ent('b-gaza','Faixa de Gaza (governo do Hamas)','território palestino, governado pelo Hamas',[T+' (12/set/2005; jun/2007)','Cliopatria 2014–2024 (Gaza/Hamas)'],band='x:ps'); poe('b-gaza',2007,2026,DISP['B53'],N)
ZONAS=[]
def guerra(dom,anos,pontos,ents,fonte,**k):
    """ents: {facção: entidade}; cada ano vira uma forma, e anos seguidos iguais se juntam"""
    ZONAS.append((dom,anos,pontos,ents,fonte,k))
ent('b-ei','Estado Islâmico','controlado pelo grupo Estado Islâmico',[T+' (29/jun/2014, 23/mar/2019)',Z+'Syrian Civil War; Iraqi insurgency'])
ent('b-rojava',[[-9999,2013,'Curdistão sírio (Rojava)'],[2014,2015,'Rojava'],[2016,2017,'Federação do Norte da Síria (Rojava)'],[2018,2026,'Administração Autônoma do Norte e Leste da Síria']],'governo próprio (Forças Democráticas Sírias); território da Síria',[T+' (17/mar/2016, 6/set/2018, 20/ago/2026)',Z+'Syrian Civil War'])
ent('b-siria-oposicao','Oposição síria','controlada por grupos da oposição; território da Síria',[Z+'Syrian Civil War',T+' (27/nov/2024)'])
ent('b-siria-turquia','Zona de segurança turca na Síria','controlada pela Turquia e pelo Exército Nacional Sírio; território da Síria',[T+' (29/mar/2017, 24/mar/2018, 29/out/2019)',Z+'Syrian Civil War'])
ent('b-idlib','Governo de Salvação Sírio (Idlib)','controlado pelo Hayat Tahrir al-Sham; território da Síria',[W+': Syrian Salvation Government',Z+'Syrian Civil War'])
ent('b-suwayda','Suwayda (administração drusa)','controlada por forças drusas locais; território da Síria',['EUAA: Druze armed groups controlling Sweida','Al Jazeera, 26/out/2026',Z+'Syrian Civil War'])
S=NE['SYR']; anti={'black':'ei','is':'ei','yellow':'sdf','sdf':'sdf'}
def siria(y):
    if y<2014: return modulo('siria-t',y,{'lime':'opo','yellow':'sdf','red':'gov','grey':'opo'},S,None)
    if y==2026: return modulo('siria',y,{'lime':'suw','grey':'gov','yellow':'gov','blue':None},S,None)
    if y==2025: return modulo('siria',y,{'lime':'suw','grey':'gov','yellow':'sdf','green':'gov','blue':None},S,None)
    if y==2024: return modulo('siria',y,{'yellow':'sdf','green':'trk','grey':'gov','lime':'gov','teal':'gov','blue':None},S,None)
    m={**anti,'lime':'opo','opp':'opo','grey':'opo','jan':'opo','red':'gov','gov':'gov','stable_gov_sdf':'sdf','stable_opp_trk':'opo','trk':'opo','green':None}
    P=modulo('siria',y,m,S,None)
    if y>=2017:   # Idlib (HTS) x zona turca, ao norte e ao leste
        P=[(a,b,('hts' if a<36.33 and b<37.2 else 'trk' if a>=36.2 else 'opo') if f=='opo' else f) for a,b,f in P]
    return P
guerra(S,range(2012,2027),siria,{'ei':'b-ei','sdf':'b-rojava','opo':'b-siria-oposicao','trk':'b-siria-turquia','hts':'b-idlib','suw':'b-suwayda'},Z+'Syrian Civil War',alcance={'opo':35,'sdf':35})
guerra(NE['IRQ'],range(2014,2017),lambda y:modulo('iraque',y,{'black':'ei','is':'ei'},NE['IRQ']),{'ei':'b-ei'},Z+'Iraqi insurgency')
ent('b-ucrania-ocupada','Sul e leste da Ucrânia (ocupação russa)','disputado (controlado pela Rússia; território da Ucrânia)',[T+' (24/fev/2022, 30/set/2022)',Z+'Russo-Ukrainian war'],band='x:ru')
guerra(NE['UKR'],range(2022,2027),lambda y:modulo('ucrania',y,{'red':'rus','rus':'rus','blue':'gov','ukr':'gov'},NE['UKR'],None),{'rus':'b-ucrania-ocupada'},Z+'Russo-Ukrainian war')
ent('b-libia-leste','Líbia (governo do leste)','governo rival do de Trípoli (Câmara dos Representantes e Haftar)',[T+' (16/mai/2014, 23/out/2020)',Z+'Libyan Civil War'],band='x:ly')
guerra(NE['LBY'],range(2014,2027),lambda y:modulo('libia',y,{'red':'les','black':'ei'} if y!=2014 else {'red':'les'},NE['LBY']),{'les':'b-libia-leste','ei':'b-ei'},Z+'Libyan Civil War',minkm2=1500,alcance={'ei':60})
ent('b-houthis','Iêmen (governo houthi de Saná)','governo rival do reconhecido pela ONU',[T+' (16/set/2014, 21/mar/2015)',Z+'Yemeni Civil War'],band='x:ye')
ent('b-sts','Iêmen do Sul (Conselho de Transição)','controlado pelo Conselho de Transição do Sul; território do Iêmen',[T+' (2/dez/2025, 9/jan/2026)',Z+'Yemeni Civil War'])
ent('b-aqap','Al-Qaeda na Península Arábica','controlado pela Al-Qaeda; território do Iêmen',[W+': Battle of Mukalla (2015)',Z+'Yemeni Civil War'])
def iemen(y):
    if y==2014: return modulo('iemen',y,{'yellow':'hou','red':'gov','black':'qae'},NE['YEM'],None)
    m={'lime':'hou','green':'hou','red':'gov','yellow':'sts' if 2019<=y<=2025 else 'gov','blue':None,'black':None,'grey':'qae' if y==2015 else None}
    return modulo('iemen',y,m,NE['YEM'],None)
guerra(NE['YEM'],range(2014,2027),iemen,{'hou':'b-houthis','sts':'b-sts','qae':'b-aqap'},Z+'Yemeni Civil War',minkm2=800,alcance={'qae':40})
SOMT=unary_union([NE['SOM'],NE['SOL']])
ent('b-shabaab','Al-Shabaab','controlado pelo Al-Shabaab; território da Somália',[W+': Al-Shabaab (militant group)',Z+'Somali Civil War'])
def somalia(y):
    Q=modulo('somalia',max(y,2015),{'grey':'sha','yellow':'sol','black':None,'green':'gov'},SOMT)
    Q=[(a,b,'gov' if f=='sol' and b>48 else f) for a,b,f in Q]   # leste de Sanaag: Puntlândia
    if y>=2023: Q=[(a,b,'gov' if f=='sol' and a<8.75 and b>46.2 else f) for a,b,f in Q]   # SSC-Khatumo expulsou a Somalilândia de Las Anod em 25/ago/2023
    if y<2015: Q=[(a,b,'gov' if f=='sha' or (abs(a-8.48)<.06 and abs(b-47.36)<.06 and y<2007) else f) for a,b,f in Q]
    return Q
guerra(SOMT,range(2000,2027),somalia,{'sha':'b-shabaab','sol':'b-somalilandia'},Z+'Somali Civil War',minkm2=1500)
ent('b-rsf','Sudão (Forças de Apoio Rápido)','governo rival do de Cartum (Forças de Apoio Rápido)',[T+' (15/abr/2023)',Z+'Sudanese Clashes','Al Jazeera, 14/nov/2026'])
ent('b-tigre','Tigré (governo da TPLF)','governo rival do da Etiópia na guerra de 2020–2022',[W+': Tigray War',Z+'Ethiopian wars and insurgencies'])
guerra(NE['ETH'],[2021],lambda y:modulo('etiopia',y,{'green':'tig','lime':'tig'},NE['ETH']),{'tig':'b-tigre'},Z+'Ethiopian wars and insurgencies',minkm2=2500)
ent('b-wa','Estado Wa','governo próprio desde 1989 (Exército do Estado Unido de Wa); território de Mianmar',[W+': Wa State',Z+'Myanmar Civil War'])
ent('b-arakan','Arakan (Liga Unida de Arakan)','controlado pelo Exército de Arakan; território de Mianmar',[W+': Arakan Army',Z+'Myanmar Civil War'])
ent('b-kachin','Kachin (Organização da Independência Kachin)','controlado pelo Exército da Independência Kachin; território de Mianmar',[W+': Kachin Independence Army',Z+'Myanmar Civil War'])
ent('b-kokang','Kokang (MNDAA)','controlado pelo Exército da Aliança Democrática Nacional de Mianmar; território de Mianmar',[W+': Kokang',Z+'Myanmar Civil War'])
ent('b-taang','Estado Ta\'ang (TNLA)','controlado pelo Exército de Libertação Nacional Ta\'ang; território de Mianmar',[W+': Ta\'ang National Liberation Army',Z+'Myanmar Civil War'])
def mianmar(y):
    P=[]   # o Estado Wa não muda desde 1989: antes de 2024 valem os pontos dele no mapa de 2024
    if y<2023: return [(a,b,'wa' if 'ochre' in m else 'gov') for a,b,m,_,n in pts(texto('mianmar',2024)[2]) if 'ochre' in m or cor(m)]
    for la,lo,m,_,n in pts(texto('mianmar',y)[2]):
        l=m.lower(); f='wa' if 'ochre' in l else 'taa' if 'dot yellow' in l else 'kok' if 'dot-grey' in l else 'kac' if 'dot blue' in l else 'ara' if l=='location dot green.svg' else None if cor(m) is None else 'gov'
        if f: P.append((la,lo,f))
    if y==2023: w=[(a,b,'wa') for a,b,m,_,n in pts(texto('mianmar',2024)[2]) if 'ochre' in m]; P=w+[p for p in P if all(abs(p[0]-q[0])+abs(p[1]-q[1])>.1 for q in w)]
    return P
guerra(NE['MMR'],range(2000,2027),mianmar,{'wa':'b-wa','taa':'b-taang','kok':'b-kokang','kac':'b-kachin','ara':'b-arakan'},Z+'Myanmar Civil War',minkm2=500)
ent('b-mlc','Congo (Movimento de Libertação do Congo)','governo rebelde apoiado por Uganda; território da Rep. Dem. do Congo',[W+': Second Congo War',W+': Second Congo War 2001 map'])
ent('b-rcd-goma','Congo (RCD-Goma)','governo rebelde apoiado por Ruanda; território da Rep. Dem. do Congo',[W+': Second Congo War',W+': Rally for Congolese Democracy–Goma'])
ent('b-rcd-ml','Congo (RCD-ML)','governo rebelde apoiado por Uganda; território da Rep. Dem. do Congo',[W+': Second Congo War',W+': Rally for Congolese Democracy–Liberation Movement'])
guerra(NE['COD'],range(2000,2003),lambda y:extra('congo',y),{'mlc':'b-mlc','rcdg':'b-rcd-goma','rcdml':'b-rcd-ml'},'pontos-extra.txt (cidades)',minkm2=5000,suav=6)
ent('b-m23','Kivu (M23/AFC)','controlado pelo M23; território da Rep. Dem. do Congo',['HRW, 10/jun/2026','Crisis Group 320 (dez/2025)',W+': March 23 Movement'])
KIVU=unary_union([ADM['COD']['Nord-Kivu'],ADM['COD']['Sud-Kivu']])
guerra(KIVU,[2012,2022,2023,2024,2025,2026],lambda y:extra('kivu',y),{'m23':'b-m23'},'pontos-extra.txt (cidades)',suav=2)
ent('b-ruf','Serra Leoa (RUF)','controlada pela Frente Revolucionária Unida; território de Serra Leoa',['HRW World Report 2001: Sierra Leone','ONU, relatórios da UNAMSIL (2000)'])
guerra(NE['SLE'],[2000],lambda y:extra('serraleoa',y),{'ruf':'b-ruf'},'pontos-extra.txt (cidades)',suav=3)
ent('b-boko-haram','Boko Haram','controlado pelo Boko Haram; território da Nigéria',[W+': Boko Haram insurgency'])
guerra(unary_union([ADM['NGA'][n] for n in('Borno','Yobe','Adamawa')]),[2014],lambda y:extra('bokoharam',y),{'bh':'b-boko-haram'},'pontos-extra.txt (cidades)',suav=2)

ent('b-nuba','Montes Nuba (SPLM-N)','controlados pelo Movimento Popular de Libertação do Sudão–Norte; território do Sudão',[W+': Sudan People\'s Liberation Movement–North',Z+'Sudanese Internal Conflict'])
def sudao(y):
    nub=[p for p in modulo('sudao',min(y,2022),{'yellow':'nub','red':'gov','blue':None,'green':None},NE['SDN'],None)]
    if y<2023: return nub
    P=modulo('sudao23',y,{'blue':'rsf','red':'gov','yellow':'nub','orange':'nub','purple':None},NE['SDN'],None); Q=[p for p in nub if p[2]=='nub' and all(abs(p[0]-q[0])+abs(p[1]-q[1])>.15 for q in P)]
    return P+Q
guerra(NE['SDN'],range(2015,2027),sudao,{'rsf':'b-rsf','nub':'b-nuba'},Z+'Sudanese Internal Conflict; Sudanese Clashes',minkm2=2500,alcance={'nub':45})
GZ=prep(DISP['B53'].buffer(.003))
ent('b-gaza-israel','Faixa de Gaza (zona ocupada por Israel)','território palestino (controlado por Israel)',[T+' (27/out/2023, 10/out/2025)',Z+'Israeli-Palestinian conflict'],band='x:il')
guerra(DISP['B53'],[2025,2026],lambda y:[(a,b,f) for a,b,f in modulo('gaza',y,{'blue':'isr','lime':'ham'},DISP['B53'],None) if GZ.contains(Point(b,a))],{'isr':'b-gaza-israel'},Z+'Israeli-Palestinian conflict',minkm2=8,suav=1,P=.004)
ent('b-libano-israel','Sul do Líbano (ocupação israelense)','território do Líbano (controlado por Israel)',[Z+'Israeli-Palestinian conflict; South Lebanon'],band='x:il')
guerra(NE['LBN'],[2026],lambda y:modulo('gaza',y,{'blue':'isr','red':'gov','purple':None},NE['LBN'],None)+modulo('libano',y,{'red':'gov'},NE['LBN'],None),{'isr':'b-libano-israel'},Z+'Israeli-Palestinian conflict',minkm2=40,suav=1,P=.008)
def _tarefa(i): return anos_da(ZONAS[i])
def anos_da(z):
    dom,anos,pontos,ents,fonte,k=z; out=[]; ant=None; za={}
    for y in anos:
        P=pontos(y)
        if not P: print('sem pontos',list(ents.values())[:1],y,flush=True); continue
        if P!=ant: za=zona(dom,P,**k); ant=P
        for f,e in ents.items():
            if f in za:
                g=za[f].intersection(NE['SOL'] if f=='sol' else dom)
                if not g.is_empty: out.append(dict(e=e,y0=y,y1=y,g=g,f=fonte,c=0))
    return out
if __name__=='__main__':
    from multiprocessing import Pool; import pickle
    with Pool(4) as p: R=p.map(_tarefa,range(len(ZONAS)),chunksize=1)
    for r in R: FORMAS+=r
    # anos seguidos com a mesma forma (ou quase) viram uma só
    FORMAS.sort(key=lambda s:(s['e'],s['y0'])); F=[]
    for s in FORMAS:
        a=F[-1] if F else None
        if a and a['e']==s['e'] and a['y1']==s['y0']-1 and a['f']==s['f'] and a['g'].symmetric_difference(s['g']).area<.03*a['g'].area: a['y1']=s['y1']
        else: F.append(s)
    pickle.dump((F,E),open('bloco.pkl','wb'))
    por=collections.defaultdict(list)
    for s in F: por[s['e']].append((s['y0'],s['y1'],round(km2(s['g']))))
    for k in E: print(k,por.get(k))

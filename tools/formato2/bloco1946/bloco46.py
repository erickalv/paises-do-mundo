"""Bloco 2.3 (1946-1974, mundo inteiro), emendado com os blocos 1975-2026 (../b22/bloco.pkl).
python3 bloco46.py -> bloco.pkl (formas, fichas) dos três blocos juntos, 1946-2026
Mesma regra dos blocos 2.1 e 2.2: por baixo fica o mapa de países; aqui só entra território que em 31/dez era governado por outro
(governo próprio, ocupação ou administração estrangeira), contínuo, com data confirmada em docs/bloco1946/territorios.md."""
import json,collections,pickle,copy,os,re
from zonas import *
import ohm
from shapely.geometry import box,Polygon
NE=paises(); DISP={}
for f in json.load(open('ne/ne_10m_admin_0_disputed_areas.geojson'))['features']: DISP.setdefault(f['properties']['BRK_A3'],make_valid(shape(f['geometry'])))
ADM=collections.defaultdict(lambda:collections.defaultdict(list))
for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']:
    p=f['properties']; ADM[p['adm0_a3']][p['name']].append(make_valid(shape(f['geometry'])))
adm=lambda k,*n:unary_union([g for x in n for g in ADM[k][x]])
CO=json.load(open('coords.json'))
def extra(r,y):
    out=[]
    for l in open('pontos-extra.txt'):
        if not l.strip() or l[0]=='#': continue
        a,f,an,t=l.strip().split('|'); b,c=map(int,an.split('-'))
        if a==r and b<=y<=c: out+=[(CO[x][0],CO[x][1],f) for x in t.split(';') if x in CO]
    return out
B22=pickle.load(open('../b22/bloco.pkl','rb')); E=copy.deepcopy(B22[1]); F22=B22[0]; FORMAS=[]
W='Wikipedia: '; N='Natural Earth 10m (domínio público)'; T=W+'Timeline of geopolitical changes (1900–1999)'; C='pontos-extra.txt (cidades)'; OH='OpenHistoricalMap '
def ent(k,nomes,sit,fontes,band=None): E[k]=dict(nomes=nomes if isinstance(nomes,list) else [[-9999,9999,nomes]],sit=sit,fontes=fontes,band=band,forma=None)
def poe(k,y0,y1,g,f,c=2):
    if g is not None and not g.is_empty: FORMAS.append(dict(e=k,y0=y0,y1=y1,g=g,f=f,c=c))
    else: print('VAZIA',k,y0)
def de1975(k,y0,y1=1974,c=None,n=0):
    """a mesma forma que o território já tem em 1975"""
    s=[s for s in F22 if s['e']==k and s['y0']<=1975<=s['y1']][n]; poe(k,y0,y1,s['g'],s['f'],s['c'] if c is None else c)
ZONAS=[]
def guerra(dom,anos,pontos,ents,fonte,**k): ZONAS.append((dom,list(anos),[pontos(y) for y in anos],ents,fonte,k))
faixa=lambda *p:Polygon(p)
def terra(i,*k):
    """forma do OpenHistoricalMap sem a faixa de mar"""
    return make_valid(ohm.forma(i).intersection(unary_union([NE[x] for x in k])))
def limpo(g,b=.01): return make_valid(g.buffer(-b).buffer(b))
def pedaco(g,*caixa): return g.intersection(box(*caixa))
CC=' (CC0)'
# ---------- 1. Europa: Alemanha e Áustria ocupadas
DE=NE['DEU']; LESTE_DE=adm('DEU','Brandenburg','Mecklenburg-Vorpommern','Sachsen','Sachsen-Anhalt','Thüringen'); BER=adm('DEU','Berlin'); SAAR=adm('DEU','Saarland')
US=ohm.forma(2852492).intersection(DE); UK=ohm.forma(2856524).intersection(DE).difference(US)
URS=limpo(DE.difference(US.union(UK).union(BER)).intersection(LESTE_DE.buffer(.06)),.02); FRA=limpo(DE.difference(unary_union([US,UK,URS,BER,LESTE_DE])).intersection(box(6,47.3,10.3,51)),.02)
def reparte(tudo,Z,b=0):
    """as sobras de costa e de fronteira entre as fontes vão para a zona mais próxima"""
    Z=list(Z); R=make_valid(tudo.difference(unary_union(Z).buffer(b))); ad=[[] for _ in Z]
    for p in getattr(R,'geoms',[R]):
        if p.geom_type=='Polygon': m=p.representative_point(); ad[min(range(len(Z)),key=lambda i:(round(Z[i].distance(p),3),Z[i].distance(m)))].append(p)
    return [unary_union([z,*q]).buffer(.0015).buffer(-.0015).intersection(tudo) for z,q in zip(Z,ad)]
US,UK,URS,FRA=reparte(DE.difference(BER),[US,UK,URS,FRA])
FO=[W+'Allied-occupied Germany',T]
for k,n,g,i,q in(('eua','americana',US,'2852492','pelos Estados Unidos'),('uk','britânica',UK,'2856524','pelo Reino Unido'),('fr','francesa',FRA,'2852492 e 2856524: o que sobra no oeste','pela França'),('urss','soviética',URS,'2852492 e 2856524: o que sobra no leste','pela União Soviética')):
    ent('b-alemanha-'+k,f'Alemanha (zona {n})',f'ocupada {q}',FO+[OH+i])
    if k in('eua','uk'): poe('b-alemanha-'+k,1946,1948,g,OH+i+CC)
LB=limpo(BER.difference(ohm.forma(2692239)),.003); poe('b-alemanha-urss',1946,1947,URS,OH+'2852492 e 2856524: o que sobra no leste'+CC); poe('b-alemanha-urss',1948,1948,URS.union(LB).buffer(.003).buffer(-.003),OH+'2852492 e 2856524: o que sobra no leste, com Berlim Oriental'+CC)
SARRE=ohm.forma(2690511).intersection(NE['DEU'].union(NE['LUX']).union(NE['FRA'])).intersection(DE)
poe('b-alemanha-fr',1946,1946,FRA.union(SARRE),OH+'2852492 e 2856524: o que sobra no oeste'+CC); poe('b-alemanha-fr',1947,1948,limpo(FRA.difference(SARRE)),OH+'2852492 e 2856524: o que sobra no oeste'+CC)
ent('b-sarre','Protetorado do Sarre','protetorado da França com governo próprio; voltou à Alemanha em 1º de janeiro de 1957',[W+'Saar Protectorate',OH+'2690511'],band=None); poe('b-sarre',1947,1956,SARRE,OH+'2690511'+CC)
ent('b-berlim-aliada','Berlim (administração dos quatro Aliados)','ocupada em comum por Estados Unidos, Reino Unido, França e União Soviética',[W+'Allied Kommandatura',T]); poe('b-berlim-aliada',1946,1947,BER,N)
poe('b-berlim-ocidental',1948,1971,ohm.forma(2692239),OH+'2692239'+CC); de1975('b-berlim-ocidental',1972)
AZ=dict(zip(('eua','uk','fr','urss'),reparte(NE['AUT'].difference(adm('AUT','Wien')),[ohm.forma(i).intersection(NE['AUT']).difference(adm('AUT','Wien')) for i in(2746442,2746443,2746444,2747810)])))
for k,n,i,q in(('eua','americana',2746442,'pelos Estados Unidos'),('uk','britânica',2746443,'pelo Reino Unido'),('fr','francesa',2746444,'pela França'),('urss','soviética',2747810,'pela União Soviética')):
    ent('b-austria-'+k,f'Áustria (zona {n})',f'ocupada {q}; a Áustria tinha governo próprio sob controle dos Aliados',[W+'Allied-occupied Austria',OH+str(i)]); poe('b-austria-'+k,1946,1954,AZ[k],OH+str(i)+CC)
ent('b-viena','Viena (ocupação dos quatro Aliados)','ocupada em comum por Estados Unidos, Reino Unido, França e União Soviética',[W+'Allied-occupied Austria']); poe('b-viena',1946,1954,adm('AUT','Wien'),N)
# trocas e devoluções pequenas
ent('b-elten','Elten e Selfkant (administração holandesa)','administrados pelos Países Baixos; território da Alemanha Ocidental',[W+'Dutch annexation of German territory after the Second World War',OH+'2692856']); poe('b-elten',1949,1962,limpo(ohm.forma(2692856).intersection(DE).intersection(box(5.8,50.9,6.6,52)),.003),OH+'2692856'+CC)
P1,P2=ohm.forma(2692207),ohm.forma(2878199)
ent('b-sokal','Bełz e Sokal (Polônia)','governados pela Polônia até a troca de territórios de 1951; hoje na Ucrânia',[W+'1951 Polish–Soviet territorial exchange',OH+'2692207']); poe('b-sokal',1946,1950,pedaco(limpo(P1.difference(P2)),23.5,50.2,24.5,50.8),OH+'2692207 menos 2878199'+CC)
ent('b-ustrzyki','Ustrzyki Dolne (União Soviética)','governada pela União Soviética até a troca de territórios de 1951; hoje na Polônia',[W+'1951 Polish–Soviet territorial exchange',OH+'2878199']); poe('b-ustrzyki',1946,1950,pedaco(limpo(P2.difference(P1)),22.3,49.0,22.9,49.7),OH+'2878199 menos 2692207'+CC)
f1,f2=ohm.forma(2865990),ohm.forma(2692931)
ent('b-tende','Tende e La Brigue (Itália)','governadas pela Itália até o Tratado de Paris (1947); hoje na França',[W+'Tende',W+'Treaty of Peace with Italy, 1947',OH+'2692931']); poe('b-tende',1946,1946,pedaco(limpo(f2.difference(f1),.004),6.5,43.9,7.8,45.6),OH+'2692931 menos 2865990'+CC)
ZA=adm('ITA','Trieste','Gorizia').union(adm('SVN','Bovec','Kobarid','Kanal','Brda','Nova Goriška','Šempeter-Vrtojba','Miren-Kostanjevica','Komen','Sežana')).union(NE['HRV'].intersection(Point(13.86,44.87).buffer(.06)))
ent('b-marca-juliana','Marca Juliana, Zona A (administração aliada)','administrada por Reino Unido e Estados Unidos; disputada entre a Itália e a Iugoslávia',[W+'Morgan Line',W+'Julian March']); poe('b-marca-juliana',1946,1946,ZA.buffer(.03).buffer(-.03),N+' (municípios a oeste da Linha Morgan e Pola)',0)
A,B=ohm.forma(2800540),ohm.forma(2800539); TT=[W+'Free Territory of Trieste',T]
ent('b-trieste-a','Território Livre de Trieste (Zona A)','administrado por Reino Unido e Estados Unidos',TT+[OH+'2800540']); poe('b-trieste-a',1947,1953,A.intersection(unary_union([NE['ITA'],NE['SVN']])),OH+'2800540'+CC)
ent('b-trieste-b','Território Livre de Trieste (Zona B)','administrado pela Iugoslávia',TT+[OH+'2800539']); poe('b-trieste-b',1947,1953,B.intersection(unary_union([NE['SVN'],NE['HRV'],NE['ITA']])).difference(A),OH+'2800539'+CC)
ent('b-porkkala','Porkkala (base soviética)','arrendada à União Soviética; território da Finlândia, devolvido em janeiro de 1956',[W+'Porkkala Naval Base',OH+'2959039']); poe('b-porkkala',1946,1955,pedaco(limpo(ohm.forma(2742312).difference(ohm.forma(2959039))),24,59.7,24.9,60.3).intersection(NE['FIN']),OH+'2742312 menos 2959039'+CC)
ent('b-dodecaneso','Dodecaneso (administração britânica)','administrado pelo Reino Unido; passou à Grécia em março de 1947',[W+'Dodecanese',T,OH+'2920369']); poe('b-dodecaneso',1946,1946,terra(2920369,'GRC'),OH+'2920369'+CC)
E['b-chipre-norte']['nomes']=[[-9999,1974,'Administração Autônoma Turco-Cipriota']]+[[max(a,1975),b,n] for a,b,n in E['b-chipre-norte']['nomes']]; E['b-chipre-norte']['fontes']=[W+'Autonomous Turkish Cypriot Administration']+E['b-chipre-norte']['fontes']; de1975('b-chipre-norte',1974); de1975('b-chipre-onu',1974)
# ---------- 2. Oriente Médio
IL=NE['ISR']; PS=NE['PSX'] if 'PSX' in NE else NE['PSE']
ent('b-triangulo','Pequeno Triângulo (exército do Iraque)','ocupado pelo Iraque; passou a Israel no armistício de abril de 1949',[W+'Triangle (Israel)',W+'1948 Arab–Israeli War']); poe('b-triangulo',1948,1948,IL.intersection(PS.buffer(.055)).intersection(faixa((34.93,32.07),(35.04,32.07),(35.3,32.5),(35.22,32.58),(35.02,32.53),(34.93,32.3))),'Wikipedia: Triangle (Israel) (faixa aproximada)',0)
ent('b-neguev-sul','Neguev do sul','reivindicado pela Transjordânia; Israel só o ocupou em março de 1949',[W+'Operation Uvda',W+'1948 Arab–Israeli War']); poe('b-neguev-sul',1948,1948,IL.intersection(faixa((34,30.75),(34.8,30.7),(35.6,30.75),(35.6,29),(34,29))),'Wikipedia: Operation Uvda (limite aproximado, ao norte da cratera de Ramon)',0)
EG=NE['EGY']; GZ=PS.intersection(box(34.1,31.1,34.7,31.7)); CANAL=[(32.31,31.4),(32.31,30.9),(32.32,30.75),(32.31,30.58),(32.33,30.42),(32.4,30.32),(32.53,30.23),(32.57,30.18),(32.58,30.05),(32.57,29.93),(32.5,29.85)]; SIN=EG.intersection(faixa(*CANAL,(32.6,29.6),(33.2,28.6),(34.2,27.6),(34.6,28.2),(35.0,29.6),(34.3,31.5)))
ent('b-sinai-1956','Sinai e Gaza (ocupação israelense)','ocupados por Israel desde a Crise de Suez; devolvidos até março de 1957',[W+'Suez Crisis',W+'United Nations Emergency Force']); poe('b-sinai-1956',1956,1956,SIN.intersection(faixa((33.45,31.6),(33.45,30.5),(33.5,29.7),(33.3,29.0),(33.5,28.3),(34,27.4),(35.5,27.4),(35.5,31.6))).union(GZ),'Retirada por etapas (linha aproximada de 31/dez)',0)
ent('b-canal-oeste','Margem oeste do canal de Suez (ocupação israelense)','ocupada por Israel desde a Guerra do Yom Kippur; devolvida em 1974',[W+'Yom Kippur War']); poe('b-canal-oeste',1973,1973,EG.intersection(faixa((32.31,30.5),(32.2,30.45),(32.17,30.2),(32.17,30.0),(32.25,29.87),(32.45,29.84),(32.47,29.94),(32.52,30.02),(32.58,30.03),(32.57,30.18),(32.53,30.23),(32.4,30.32),(32.33,30.42))),'Yom Kippur War: 1.600 km² a oeste do canal (contorno aproximado)',0)
E['b-sinai-egito']['fontes']=[W+'Yom Kippur War']+E['b-sinai-egito']['fontes']
poe('b-sinai-egito',1973,1973,SIN.intersection(faixa((32.2,31.3),(32.42,31.2),(32.43,30.9),(32.42,30.5),(32.36,30.47),(32.3,30.45))).union(SIN.intersection(faixa((32.5,30.2),(32.66,30.2),(32.7,29.95),(32.74,29.8),(32.5,29.8)))),'Yom Kippur War: 1.200 km² a leste do canal (contorno aproximado)',0)
poe('b-sinai-egito',1974,1974,SIN.intersection(faixa((32.2,31.4),(32.42,31.4),(32.42,30.9),(32.43,30.4),(32.65,30.22),(32.68,29.95),(32.76,29.6),(32.3,29.6),(32.2,30))),'Acordo de separação de janeiro de 1974 (faixa de cerca de 10 km)',0)
E['b-sinai-egito']['nomes']=[[-9999,1974,'Margem leste do canal de Suez (Egito)'],[1975,9999,E['b-sinai-egito']['nomes'][0][2]]]
GO=pedaco(ohm.forma(2742218),35.6,32.65,36,33.36).difference(ohm.forma(2864015)).union(ohm.forma(2734970).intersection(NE['SYR'].union(NE['ISR']).union(DISP['B16']))); poe('b-gola',1967,1973,limpo(GO,.005),OH+'2742218'+CC); de1975('b-gola',1974)
ent('b-basa','Bolsão de Sa\'sa\' (ocupação israelense)','ocupado por Israel desde a Guerra do Yom Kippur; devolvido em 1974',[W+'Yom Kippur War',W+'Agreement on Disengagement between Israel and Syria']); poe('b-basa',1973,1973,NE['SYR'].intersection(faixa((35.82,33.32),(35.98,33.36),(36.07,33.27),(36.08,33.18),(36.0,33.1),(35.87,33.07),(35.84,33.2))).difference(limpo(GO,.005)),'Yom Kippur War: saliente até perto de Sa\'sa\' (contorno aproximado)',0)
JA,JB,JC=ohm.forma(2744317),ohm.forma(2744318),NE['JOR']; ent('b-jordania-1925','Jordânia (fronteira de 1925)','parte da Jordânia até a troca de territórios de 1965; hoje na Arábia Saudita',[W+'Jordan–Saudi Arabia border',OH+'2744317'],band='x:jo'); poe('b-jordania-1925',1946,1964,limpo(JA.intersection(NE['SAU'])),OH+'2744317'+CC)
ent('b-saudita-1925','Arábia Saudita (fronteira de 1925)','parte da Arábia Saudita até a troca de territórios de 1965; hoje na Jordânia',[W+'Jordan–Saudi Arabia border',OH+'2744317'],band='x:sa'); poe('b-saudita-1925',1946,1964,limpo(JC.difference(JA).intersection(ohm.forma(2905960))),OH+'2905960'+CC)
de1975('b-zona-neutra',1946)
KU=Point(0,0).buffer(1,64); from shapely.affinity import scale,translate
CIRC=translate(scale(KU,64.4/(111.32*.8716),64.4/110.9,origin=(0,0)),47.98,29.37); SUL=pedaco(limpo(NE['SAU'].difference(ohm.forma(2905960)).difference(ohm.forma(2920916))),47.6,28.1,48.7,28.56)
ent('b-zona-neutra-kuwait','Zona Neutra (Arábia Saudita e Kuwait)','partilhada entre a Arábia Saudita e o Kuwait',[W+'Saudi Arabian–Kuwaiti neutral zone',OH+'2905960']); poe('b-zona-neutra-kuwait',1946,1968,limpo(SUL.union(pedaco(NE['KWT'],47.4,28.4,48.8,29.0).difference(CIRC)).buffer(.012).buffer(-.012)),OH+'2905960 + arco de 40 milhas de Kuwait (Uqair, 1922)')
OM=NE['OMN']; ent('b-ima-oma','Imamato de Omã','governo próprio do imã no interior; reivindicado pelo sultão de Mascate',[W+'Imamate of Oman',W+'Jebel Akhdar War']); IMA=adm('OMN','Ad Dakhliyah','Ash Sharqiyah North'); poe('b-ima-oma',1946,1953,IMA.union(adm('OMN','Al Dhahira')).buffer(.004).buffer(-.004),N+' (províncias do interior, de Ibri a Sharqiya)',0); poe('b-ima-oma',1954,1954,IMA.buffer(.004).buffer(-.004),N+' (províncias do interior, sem Ibri)',0)
ent('b-dhofar','Dhofar (PFLOAG)','controlado pela Frente Popular de Libertação; território de Omã',[W+'Dhofar War']); DH=adm('OMN','Dhofar')
poe('b-dhofar',1969,1971,DH.intersection(faixa((52.6,16.5),(53.75,16.8),(53.98,17.08),(54.35,17.13),(54.7,17.1),(55.05,17.0),(55.1,17.2),(54.6,17.32),(54.0,17.35),(53.3,17.25),(52.75,17.3))),'Dhofar War: toda a serra (contorno aproximado)',0); poe('b-dhofar',1972,1974,DH.intersection(faixa((52.6,16.5),(53.75,16.8),(53.78,17.3),(53.3,17.25),(52.75,17.3))),'Dhofar War: a oeste da Linha Hornbeam (contorno aproximado)',0)
YN=NE['YEM'].intersection(ohm.forma(2920991).union(ohm.forma(2960814)).buffer(.02)); ent('b-iemen-ima','Iêmen monarquista','controlado pelos partidários do imã al-Badr; território do Iêmen do Norte',[W+'North Yemen civil war'],band='h:yem_k'); guerra(YN,range(1962,1969),lambda y:extra('iemen',y),{'roy':'b-iemen-ima'},C,suav=2.5,minkm2=800)
ent('b-curdistao-pdk','Curdistão iraquiano (Barzani)','controlado pelo Partido Democrático do Curdistão; território do Iraque',[W+'First Iraqi–Kurdish War',W+'Second Iraqi–Kurdish War']); guerra(adm('IRQ','Arbil','As-Sulaymaniyah','Dihok','Ninawa'),range(1962,1975),lambda y:extra('curdos',y),{'pdk':'b-curdistao-pdk'},C,suav=2,minkm2=400,alcance={'pdk':35})
ent('b-kamaran','Kamaran','administrada pelo Reino Unido até 1967 e depois pelo Iêmen do Sul; tomada pelo Iêmen do Norte em 1972',[W+'Kamaran']); poe('b-kamaran',1946,1971,pedaco(NE['YEM'],42.5,15.24,42.66,15.5),N)
ent('b-kuria-muria','Ilhas Kuria Muria (britânicas)','colônia do Reino Unido; devolvidas a Omã em novembro de 1967',[W+'Kuria Muria Islands']); poe('b-kuria-muria',1946,1966,pedaco(OM,55.4,17.3,56.5,17.65).difference(OM.intersection(box(55.2,17.6,56.5,18.5))),N)
ent('b-gwadar','Gwadar (Omã)','governado por Mascate e Omã; comprado pelo Paquistão em 1958',[W+'Gwadar',OH+'2920522'],band='h:om_red'); poe('b-gwadar',1946,1957,terra(2920522,'PAK'),OH+'2920522'+CC)
# ---------- 3. África
MA=NE['MAR'].union(NE['SAH']); EM=ohm.forma(2860421).intersection(MA)
TAN=NE['MAR'].intersection(faixa((-6.1,35.62),(-5.93,35.62),(-5.8,35.6),(-5.72,35.66),(-5.68,35.83),(-5.75,35.95),(-6.1,35.95)))
NORTE=pedaco(EM,-7,34,-2,36).difference(TAN); ent('b-marrocos-espanhol','Marrocos (protetorado espanhol)','protetorado da Espanha',[W+'Spanish protectorate in Morocco',OH+'2860421'],band='h:es45'); poe('b-marrocos-espanhol',1946,1955,NORTE,OH+'2860421'+CC)
ent('b-tanger','Zona Internacional de Tânger','administração internacional',[W+'Tangier International Zone']); poe('b-tanger',1946,1955,TAN,'Tangier International Zone: 382 km² (contorno aproximado)',0)
ent('b-cabo-juby','Cabo Juby (Espanha)','administrado pela Espanha; passou ao Marrocos em abril de 1958',[W+'Cape Juby',W+'Ifni War',OH+'2860421'],band='h:es45'); poe('b-cabo-juby',1946,1957,pedaco(EM,-14,27.3,-8,29),OH+'2860421'+CC)
ent('b-ifni','Ifni (Espanha)','administrado pela Espanha; passou ao Marrocos em junho de 1969',[W+'Ifni',W+'Ifni War',OH+'2690847'],band='h:es45'); IF=terra(2690847,'MAR'); poe('b-ifni',1946,1956,IF,OH+'2690847'+CC); poe('b-ifni',1957,1968,IF.intersection(Point(-10.17,29.38).buffer(.1)),'Ifni War: só o perímetro em volta de Sidi Ifni (contorno aproximado)',0)
bt=ohm.forma(2694159).intersection(NE['GHA'].buffer(.01)); ent('b-togo-britanico','Togo Britânico','tutela da ONU administrada pelo Reino Unido; uniu-se à Costa do Ouro em dezembro de 1956',[W+'British Togoland',OH+'2694159']); poe('b-togo-britanico',1946,1955,bt.intersection(NE['GHA']),OH+'2694159'+CC)
ent('b-camaroes-britanicos','Camarões Britânicos','tutela da ONU administrada pelo Reino Unido; em 1961 o norte ficou com a Nigéria e o sul com Camarões',[W+'British Cameroons',OH+'2828750']); poe('b-camaroes-britanicos',1946,1960,terra(2828750,'NGA','CMR'),OH+'2828750'+CC)
VN,VS=ohm.forma(2917845).intersection(NE['BFA']),adm('BFA','Yatenga','Loroum','Zondoma','Sourou','Nayala','Kossi','Banwa')
ent('b-volta-niger','Níger (França), leste do Alto Volta','administrado pela colônia do Níger; o Alto Volta foi refeito em setembro de 1947',[W+'French Upper Volta',OH+'2917845']); poe('b-volta-niger',1946,1946,limpo(VN,.03),OH+'2917845'+CC)
ent('b-volta-sudao','Sudão Francês, noroeste do Alto Volta','administrado pela colônia do Sudão Francês; o Alto Volta foi refeito em setembro de 1947',[W+'French Upper Volta']); poe('b-volta-sudao',1946,1946,limpo(VS.difference(VN),.03),N+' (províncias de hoje)',0)
ET=NE['ETH']; SO=NE['SOM'].union(NE['SOL']); ent('b-ogaden-britanico',[[-9999,1947,'Ogaden e Haud (administração britânica)'],[1948,9999,'Haud (administração britânica)']],'administrado pelo Reino Unido; território da Etiópia',[W+'Ogaden',W+'Haud'])
poe('b-ogaden-britanico',1946,1947,ET.intersection(faixa((42.6,11.2),(42.75,9.6),(42.9,9.0),(42.5,7.8),(42.3,6.5),(42.0,5.6),(41.9,4.1),(45,4),(48.2,7.9),(48.2,8.2),(44,11.2))),'Ogaden: leste de Jijiga até a fronteira italiana (contorno aproximado)',0)
poe('b-ogaden-britanico',1948,1954,ET.intersection(NE['SOL'].buffer(.95)).intersection(faixa((42.7,9.75),(42.95,9.25),(43.3,8.6),(44.2,7.75),(46.4,7.0),(48.2,7.0),(48.2,8.2),(44,10.2))),'Haud: pastagens junto à Somalilândia (contorno aproximado)',0)
de1975('b-aouzou',1973)
HAL=pedaco(limpo(ohm.forma(2801037).difference(ohm.forma(2926748))),34,21.9,37.2,23.4)
ent('b-halaib','Triângulo de Halaib','disputado (administrado pelo Sudão; reivindicado pelo Egito)',[W+'Halaib Triangle',OH+'2801037'],band=None); poe('b-halaib',1956,1993,HAL.intersection(NE['EGY'].union(NE['SDN'])),OH+'2801037 menos 2926748'+CC)
BI=terra(2828654,'NGA'); ent('b-biafra','Biafra','governo próprio não reconhecido pela Nigéria',[W+'Biafra',W+'Nigerian Civil War',OH+'2828654']); guerra(BI,[1967,1968,1969],lambda y:extra('biafra',y),{'bi':'b-biafra'},C+' dentro de '+OH+'2828654',suav=1.5,minkm2=300,P=.015)
CD=NE['COD']; KT=adm('COD','Katanga'); ent('b-catanga','Estado de Catanga','governo próprio não reconhecido; território do Congo',[W+'State of Katanga',W+'Operation Grandslam']); poe('b-catanga',1960,1960,KT,N+' (província); parte do norte já resistia',0); guerra(KT,[1961,1962],lambda y:extra('catanga',y),{'kat':'b-catanga'},C,suav=4,minkm2=4000)
ent('b-kasai-sul','Kasai do Sul','governo próprio não reconhecido; território do Congo',[W+'South Kasai']); guerra(adm('COD','Kasaï-Oriental'),[1960,1961],lambda y:extra('kasai',y),{'sk':'b-kasai-sul'},C,suav=3,minkm2=2000)
ent('b-stanleyville','República Livre do Congo (Stanleyville)','governo rival de Antoine Gizenga; território do Congo',[W+'Free Republic of the Congo']); poe('b-stanleyville',1960,1960,adm('COD','Orientale','Nord-Kivu','Sud-Kivu','Maniema'),N+' (províncias Oriental e Kivu)',0)
ent('b-simba','Rebelião Simba','controlada pelos rebeldes Simba; território do Congo',[W+'Simba rebellion']); guerra(CD.intersection(box(21,-6,32,6)),[1964],lambda y:extra('simba',y),{'sim':'b-simba'},C,suav=4,minkm2=4000,alcance={'sim':110})
# ---------- 4. Ásia oriental
CN=NE['CHN']; CL=[f for f in json.load(open('/home/user/work/dl/cliopatria.geojson'))['features'] if f['properties']['Name']=='East Turkestan Republic' and f['properties']['ToYear']==1949]; TRES=make_valid(shape(CL[0]['geometry'])).intersection(CN)
ent('b-tres-distritos','Três Distritos (Ili, Tarbagatai e Altai)','governo próprio, sucessor da República do Turquestão Oriental; território da China',[W+'Second East Turkestan Republic','Cliopatria: East Turkestan Republic (1945–1949)']); poe('b-tres-distritos',1946,1948,TRES,'Cliopatria: East Turkestan Republic (CC BY 4.0)',0)
KWA=CN.intersection(faixa((120.9,38.6),(120.9,39.35),(121.65,39.36),(122.1,39.42),(122.75,39.45),(123.3,38.9),(122,38.5))); ent('b-porto-artur',[[-9999,1949,'Porto Artur e Dalian (ocupação soviética)'],[1950,9999,'Porto Artur (base soviética)']],'ocupada pela União Soviética; território da China',[W+'Dalian',W+'Lüshunkou District',W+'Kwantung Leased Territory'],band='h:su')
poe('b-porto-artur',1946,1949,KWA,'Kwantung Leased Territory: ponta da península de Liaodong (contorno aproximado)',0); poe('b-porto-artur',1950,1954,KWA.intersection(box(120.9,38.6,121.42,39.05)),'Lüshunkou District (contorno aproximado)',0)
CHD=CN.difference(unary_union([adm('CHN','Xizang'),TRES,KWA])); ent('b-china-pcc','China (Partido Comunista)','controlada pelo Partido Comunista; em guerra civil com o governo da República da China',[W+'Chinese Civil War',W+'Liaoshen campaign',W+'Pingjin campaign',W+'Huaihai campaign'])
guerra(CHD,[1946,1947,1948],lambda y:extra('china',y),{'pcc':'b-china-pcc'},C,suav=2.5,minkm2=9000,P=.05)
ent('b-roc-ilhas','República da China (Hainan e Zhoushan)','controladas pelo governo de Chiang Kai-shek; tomadas pela República Popular em abril e maio de 1950',[W+'Landing Operation on Hainan Island',W+'Zhoushan Islands'],band='x:tw'); poe('b-roc-ilhas',1949,1949,adm('CHN','Hainan').union(pedaco(CN,121.85,29.6,122.95,30.9)),N)
NK0,NK1=ohm.forma(2694474),ohm.forma(2694473); SK=NE['KOR']; NK=NE['PRK']
ent('b-coreia-sul-38',[[-9999,1947,'Coreia (ocupação americana)'],[1948,9999,'Coreia do Sul']],'fazia parte do sul até a guerra de 1950; hoje na Coreia do Norte',[W+'Division of Korea',OH+'2694474']); poe('b-coreia-sul-38',1946,1949,NK.intersection(box(124,37,131,38.0)),'Paralelo 38 e '+N)
ent('b-coreia-norte-38',[[-9999,1947,'Coreia (ocupação soviética)'],[1948,9999,'Coreia do Norte']],'fazia parte do norte até a guerra de 1950–1953; hoje na Coreia do Sul',[W+'Division of Korea',W+'Korean War',OH+'2694474']); poe('b-coreia-norte-38',1946,1950,SK.intersection(box(126,38.0,131,39)),'Paralelo 38 e '+N)
JP=NE['JPN']; ent('b-amami','Ilhas Amami (administração americana)','administradas pelos Estados Unidos; devolvidas ao Japão em dezembro de 1953',[W+'Amami Islands',W+'Tokara Islands',OH+'2970664'],band='h:us48'); AM=JP.intersection(faixa((128,26.95),(128.6,26.95),(131,28),(131,28.9),(128,28.9))); poe('b-amami',1946,1951,AM.union(pedaco(JP,128.5,28.9,130.3,30.02)),OH+'2970669 e '+N); poe('b-amami',1952,1952,AM,OH+'2970664 e '+N)
ent('b-ogasawara','Ilhas Ogasawara (administração americana)','administradas pelos Estados Unidos; devolvidas ao Japão em junho de 1968',[W+'Bonin Islands',OH+'2970663']); poe('b-ogasawara',1946,1967,JP.intersection(box(135.9,20,154.2,27.9)).difference(box(135.9,28,142,40)),OH+'2970663 e '+N)
# ---------- 5. Ásia do Sul
IN=NE['IND']; PK=NE['PAK']; ent('b-hyderabad','Hyderabad','governo próprio do nizam; anexado pela Índia em setembro de 1948',[W+'Hyderabad State',W+'Annexation of Hyderabad',OH+'2922158']); poe('b-hyderabad',1947,1947,terra(2922158,'IND'),OH+'2922158'+CC)
for k,n,i,a in(('kalat','Canato de Kalat',2922448,'Khanate of Kalat'),('kharan','Kharan',2922433,'Princely states of Pakistan'),('las-bela','Las Bela',2922435,'Princely states of Pakistan'),('makran','Makran',2922438,'Princely states of Pakistan')):
    ent('b-'+k,n,'governo próprio depois da saída dos britânicos; uniu-se ao Paquistão em março de 1948',[W+a,OH+str(i)]); poe('b-'+k,1947,1947,terra(i,'PAK'),OH+str(i)+CC)
FI=ohm.forma(2961643).intersection(IN.buffer(.02)); FJ=ohm.forma(2961649).intersection(IN.buffer(.02))
ent('b-india-francesa','Índia Francesa','colônia da França; passou à Índia em 1950 (Chandernagor) e 1954',[W+'French India',W+'Chandannagar',OH+'2961649 e 2961643']); poe('b-india-francesa',1946,1949,FJ.intersection(IN),OH+'2961649'+CC); poe('b-india-francesa',1950,1953,FI.intersection(IN),OH+'2961643'+CC)
DM=terra(2922072,'IND'); DN=terra(2922012,'IND'); DU=terra(2860995,'IND'); ent('b-damao-diu','Damão, Diu, Dadrá e Nagar Aveli (Portugal)','governados por Portugal como parte do Estado da Índia; tomados pela Índia em dezembro de 1961',[W+'Daman and Diu',OH+'2922072 e 2860995'],band='x:pt'); E['b-damao-diu']['nomes']=[[-9999,1953,'Damão, Diu, Dadrá e Nagar Aveli (Portugal)'],[1954,9999,'Damão e Diu (Portugal)']]
poe('b-damao-diu',1946,1953,unary_union([DM,DU,DN]),OH+'2922072 e 2860995'+CC); poe('b-damao-diu',1954,1960,unary_union([DM,DU]).difference(DN),OH+'2922072 e 2860995'+CC)
ent('b-dadra','Dadrá e Nagar Aveli Livres','governo próprio depois da saída dos portugueses; integradas à Índia em agosto de 1961',[W+'Free Dadra and Nagar Haveli' if os.path.exists('art/Free Dadra and Nagar Haveli.json') else W+'Dadra and Nagar Haveli',OH+'2922012']); poe('b-dadra',1954,1960,DN,OH+'2922012'+CC)
ent('b-tharparkar','Tharparkar (ocupação indiana)','ocupado pela Índia desde a guerra de dezembro de 1971; devolvido em dezembro de 1972',[W+'Indo-Pakistani war of 1971',W+'Simla Agreement']); guerra(PK.intersection(box(69,24,71.5,26.3)),[1971],lambda y:extra('sind',y),{'ind':'b-tharparkar'},C,suav=2,minkm2=500)
# ---------- 6. Sudeste Asiático
MM=NE['MMR']; WA=next(s for s in F22 if s['e']=='b-wa' and s['y0']<=2000<=s['y1'])['g']; WAN=WA.intersection(box(97,21.6,101,25)); LESTE=MM.intersection(box(98.3,21,101.3,24.3)).difference(WA.buffer(.01))
poe('b-pcb',1971,1974,WAN,'Wikipedia (mapa detalhado): Estado Wa, só o norte',0); guerra(LESTE,range(1968,1975),lambda y:extra('mianmar',y),{'sr4':'b-pcb','kok':'b-pcb'},C,suav=1.5,minkm2=200,P=.015,alcance={'sr4':35,'kok':25})
ent('b-kmt','Kuomintang na Birmânia (Mong Hsat)','controlada por tropas nacionalistas chinesas; território da Birmânia',[W+'Kuomintang in Burma']); guerra(MM.intersection(box(98,19.7,100.6,21.5)),range(1950,1954),lambda y:extra('kmt',y),{'kmt':'b-kmt'},C,suav=2,minkm2=300,alcance={'kmt':40})
VT=NE['VNM']; ent('b-viet-minh','Vietnã (Viet Minh)','controlado pela República Democrática do Vietnã, em guerra com a França',[W+'First Indochina War',W+'Operation Léa',W+'Battle of Route Coloniale 4',W+'Việt Bắc'],band='x:vn'); guerra(VT,range(1946,1954),lambda y:extra('vietna',y),{'vm':'b-viet-minh'},C,suav=2,minkm2=1200)
VS_=VT.intersection(box(104,8,110,17.02)); ent('b-grp-vietna','Vietnã do Sul (Governo Revolucionário Provisório)','controlado pelo Vietcongue e pelo Vietnã do Norte; território do Vietnã do Sul',[W+'Provisional Revolutionary Government of the Republic of South Vietnam',W+'Easter Offensive',W+'Battle of Phước Long']); guerra(VS_,range(1972,1975),lambda y:extra('vietsul',y),{'grp':'b-grp-vietna'},C,suav=2,minkm2=500)
LA=NE['LAO']; ent('b-pathet-lao','Laos (Pathet Lao)','controlado pelo Pathet Lao com apoio do Vietnã do Norte; território do Reino do Laos',[W+'Laotian Civil War',W+'Pathet Lao',W+'Battle of Luang Namtha']); H,PHO=adm('LAO','Houaphan'),adm('LAO','Phôngsali')
poe('b-pathet-lao',1953,1956,H.union(PHO),N+' (províncias de Houaphan e Phongsali)',0); poe('b-pathet-lao',1960,1960,H,N+' (província de Houaphan)',0); guerra(LA,range(1961,1975),lambda y:extra('laos',y),{'pl':'b-pathet-lao'},C,suav=2.5,minkm2=1500)
KH=NE['KHM']; ent('b-khmer-vermelho','Camboja (Khmer Vermelho e aliados)','controlado pela frente do Khmer Vermelho e pelo Vietnã do Norte; território da República Khmer',[W+'Cambodian Civil War']); guerra(KH,range(1970,1975),lambda y:extra('camboja',y),{'kr':'b-khmer-vermelho'},C,suav=2,minkm2=800)
ILH=unary_union([NE['IDN'].intersection(box(95,-6.1,106.2,6)),NE['IDN'].intersection(box(105,-9,114.7,-5.7))]).difference(adm('IDN','Kepulauan Riau','Bangka-Belitung','Bali')); ent('b-indonesia-republica','República da Indonésia','governo próprio, em guerra com os Países Baixos',[W+'Indonesian National Revolution',W+'Operation Product',W+'Renville Agreement',W+'Operation Kraai'],band='x:id')
guerra(ILH,[1946,1947],lambda y:extra('indonesia',y),{'ri':'b-indonesia-republica'},C,suav=2,minkm2=800); poe('b-indonesia-republica',1948,1948,adm('IDN','Aceh'),N+' (Aceh, fora da ofensiva de dezembro de 1948)',0)
# ---------- 7. Américas
ent('b-anguila','República de Anguila','governo próprio não reconhecido; território de São Cristóvão-Névis-Anguila',[W+'Republic of Anguilla',T]); poe('b-anguila',1967,1968,NE['AIA'],N)
ent('b-cuba-rebelde','Cuba (Movimento 26 de Julho)','controlada pelos rebeldes de Fidel Castro, um dia antes da fuga de Batista',[W+'Cuban Revolution',W+'Battle of Santa Clara']); guerra(NE['CUB'],[1958],lambda y:extra('cuba',y),{'m26':'b-cuba-rebelde'},C,suav=1.5,minkm2=300,P=.015)
def _tarefa(i):
    dom,anos,PP,ents,fonte,k=ZONAS[i]; out=[]; ant=za=None
    for y,P in zip(anos,PP):
        if P!=ant: za=zona(dom,P,**k); ant=P
        for f,e in ents.items():
            if f in za and not za[f].intersection(dom).is_empty: out.append(dict(e=e,y0=y,y1=y,g=za[f].intersection(dom),f=fonte,c=0))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: R=p.map(_tarefa,range(len(ZONAS)),chunksize=1)
    for r in R: FORMAS+=r
    jun={}
    for s in FORMAS: jun.setdefault((s['e'],s['y0'],s['y1'],s['c'],s['f']) ,[]).append(s['g'])
    FORMAS=[dict(e=k[0],y0=k[1],y1=k[2],c=k[3],f=k[4],g=unary_union(v)) for k,v in jun.items()]; T0=[s for s in F22]+FORMAS; T0.sort(key=lambda s:(s['e'],s['y0'])); F=[]
    for s in T0:
        a=F[-1] if F else None
        if a and a['e']==s['e'] and a['y1']==s['y0']-1 and (a['g'].equals(s['g']) or a['f']==s['f'] and a['g'].symmetric_difference(s['g']).area<.03*a['g'].area): a=F[-1]=dict(a,y1=s['y1'])
        else: F.append(s)
    pickle.dump((F,E),open('bloco.pkl','wb')); por=collections.defaultdict(list)
    for s in F: por[s['e']].append((s['y0'],s['y1'],round(km2(s['g']))))
    for k in E:
        l=[x for x in por.get(k,[]) if x[0]<1975]
        if l or k not in por: print(k,l)

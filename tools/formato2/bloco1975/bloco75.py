"""Bloco 2.2 (1975-1999, mundo inteiro), emendado com o bloco 2000-2026 (../b21/bloco.pkl).
python3 bloco75.py -> bloco.pkl (formas, fichas) dos dois blocos juntos, 1975-2026
Mesma regra do bloco 2.1: por baixo fica o mapa de países; aqui só entra território que em 31/dez era governado por outro
(governo próprio, ocupação ou administração estrangeira), contínuo, com data confirmada em docs/bloco1975/territorios.md."""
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
B21=pickle.load(open('../b21/bloco.pkl','rb')); E=copy.deepcopy(B21[1]); F21=B21[0]; FORMAS=[]
W='Wikipedia: '; N='Natural Earth 10m (domínio público)'; T=W+'Timeline of geopolitical changes (1900–1999)'; C='pontos-extra.txt (cidades)'; OH='OpenHistoricalMap '
def ent(k,nomes,sit,fontes,band=None,forma=None): E[k]=dict(nomes=nomes if isinstance(nomes,list) else [[-9999,9999,nomes]],sit=sit,fontes=fontes,band=band,forma=forma)
def poe(k,y0,y1,g,f,c=2):
    if g is not None and not g.is_empty: FORMAS.append(dict(e=k,y0=y0,y1=y1,g=g,f=f,c=c))
def de2000(k,y0,y1=1999,c=None,nome=None):
    """a mesma forma que o território já tem em 2000"""
    s=next(s for s in F21 if s['e']==k and s['y0']<=2000<=s['y1']); poe(k,y0,y1,s['g'],s['f'],s['c'] if c is None else c)
ZONAS=[]
def guerra(dom,anos,pontos,ents,fonte,**k): ZONAS.append((dom,list(anos),[pontos(y) for y in anos],ents,fonte,k))
faixa=lambda *p:Polygon(p)
# ---------- 1. Europa
ent('b-berlim-ocidental','Berlim Ocidental','ocupada pelos Estados Unidos, Reino Unido e França; ligada à Alemanha Ocidental',[W+'West Berlin',OH+'2694643 e 2694642'])
poe('b-berlim-ocidental',1975,1988,ohm.forma(2694643),OH+'2694643 (CC0)'); poe('b-berlim-ocidental',1989,1989,ohm.forma(2694642),OH+'2694642 (CC0)')
de2000('b-transnistria',1992); de2000('b-kosovo-onu',1999)
ent('b-gagauzia','Gagaúzia','governo próprio não reconhecido; território da Moldávia',[W+'Gagauz Republic',T]); guerra(NE['MDA'].intersection(box(28.2,45.7,29.2,46.75)),range(1991,1995),lambda y:extra('gagauzia',y),{'gag':'b-gagauzia'},C,suav=1,minkm2=60,P=.01)
ent('b-krajina','República Sérvia de Krajina','governo próprio não reconhecido; território da Croácia',[W+'Republic of Serbian Krajina',T])
ent('b-eslavonia-onu','Eslavônia Oriental (administração da ONU)','administrada pela ONU (UNTAES); território da Croácia',[W+'United Nations Transitional Administration for Eastern Slavonia, Baranja and Western Sirmium',T],band='h:un')
guerra(NE['HRV'],range(1991,1996),lambda y:extra('croacia',y),{'rsk':'b-krajina'},C,suav=1,minkm2=100,P=.015)
guerra(NE['HRV'],[1996,1997],lambda y:extra('croacia',y),{'rsk':'b-eslavonia-onu'},C,suav=1.5,minkm2=300)
ent('b-srpska','República Srpska','governo próprio não reconhecido; território da Bósnia e Herzegovina',[W+'Republika Srpska (1992–1995)',W+'Bosnian War',T])
ent('b-herceg-bosna','Herceg-Bósnia','governo próprio dos croatas da Bósnia; território da Bósnia e Herzegovina',[W+'Croatian Republic of Herzeg-Bosnia',T])
ent('b-bosnia-ocidental','Bósnia Ocidental (Velika Kladuša)','governo próprio não reconhecido; território da Bósnia e Herzegovina',[W+'Autonomous Province of Western Bosnia',T])
RS=adm('BIH','Banja Luka','Doboj','Bijeljina','Vlasenica','Sarajevo-romanija','Foča','Trebinje','Brčko Distrikt'); DEN=[]
x0,y0,x1,y1=RS.bounds; esp=[(CO[x][0],CO[x][1]) for x in('Srebrenica','Žepa','Goražde')]
fed=NE['BIH'].difference(RS.buffer(.01))
for i in range(int((x1-x0)/.08)+1):
    for j in range(int((y1-y0)/.08)+1):
        p=Point(x0+i*.08,y0+j*.08)
        if RS.buffer(-.02).contains(p) and all((p.y-a)**2+((p.x-o)*.72)**2>.12**2 for a,o in esp): DEN.append((p.y,p.x,'rs'))
        elif fed.contains(p) and p.distance(RS)<.09 and all(abs(p.y-CO[x][0])+abs(p.x-CO[x][1])>.12 for x in('Drvar','Bosansko Grahovo','Glamoč','Bosanski Petrovac','Ključ, Una-Sana Canton','Sanski Most','Kulen Vakuf','Donji Vakuf','Jajce','Ilijaš','Vogošća','Ilidža','Hadžići','Bosanska Krupa','Kupres, Canton 10')) and p.x>17.6: DEN.append((p.y,p.x,'gov'))
SRP=range(1992,1995); guerra(NE['BIH'],SRP,lambda y:[(a,o,'gov' if f=='hb' and y!=1993 else f) for a,o,f in extra('bosnia',y)+DEN],{'rs':'b-srpska','hb':'b-herceg-bosna','ap':'b-bosnia-ocidental'},N+' (limite de Dayton) + cidades',suav=1,minkm2=60,P=.015)
# ---------- 2. Cáucaso
de2000('b-abkhazia',1993); guerra(DISP['B35'],[1992],lambda y:extra('abkhazia',y),{'abk':'b-abkhazia'},C,suav=2,minkm2=150,P=.01)
de2000('b-ossetia',1992); poe('b-artsaque',1993,1999,ohm.forma(2748556),OH+'2748556 (CC0)')
guerra(NE['AZE'],[1992],lambda y:extra('karabakh',y),{'arm':'b-artsaque'},C,suav=2,minkm2=150,P=.01)
ent('b-chechenia','República Chechena da Ichkéria','governo próprio não reconhecido; território da Rússia',[W+'Chechen Republic of Ichkeria',W+'First Chechen War',OH+'2958396'])
CH=ohm.forma(2958396); poe('b-chechenia',1991,1993,CH,OH+'2958396 (CC0)',0); poe('b-chechenia',1996,1998,CH,OH+'2958396 (CC0)',0)
guerra(CH,[1994],lambda y:extra('chechenia',y),{'ich':'b-chechenia'},C,suav=2,minkm2=200,P=.01)
# ---------- 3. Oriente Médio
E['b-chipre-norte']['nomes']=[[-9999,1982,'Estado Federado Turco de Chipre'],[1983,9999,'Chipre do Norte']]; de2000('b-chipre-norte',1975); de2000('b-chipre-onu',1975)
de2000('b-gola',1975); de2000('b-curdistao-iraque',1991)
SIN=adm('EGY',"Shamal Sina'","Janub Sina'") if "Janub Sina'" in ADM['EGY'] else None
SINAI=NE['EGY'].intersection(faixa((32.31,31.4),(32.31,30.9),(32.32,30.75),(32.31,30.58),(32.33,30.42),(32.4,30.32),(32.53,30.23),(32.57,30.18),(32.58,30.05),(32.57,29.93),(32.5,29.85),(32.6,29.6),(33.2,28.6),(34.2,27.6),(34.6,28.2),(35.0,29.6),(34.3,31.5)))
ent('b-sinai-egito','Sinai (parte devolvida ao Egito)','governada pelo Egito; o resto do Sinai continua ocupado por Israel',[W+'Sinai Interim Agreement',W+'Egypt–Israel peace treaty','ONU: relatório sobre a UNEF (1975)','JTA, 1979'],band='x:eg')
FAIXA=faixa((32,31.4),(32.5,31.4),(32.47,30.9),(32.48,30.45),(32.7,30.25),(32.78,29.95),(32.85,29.6),(33.05,29.25),(33.3,28.85),(33.1,28.8),(32,29.7))
poe('b-sinai-egito',1975,1978,SINAI.intersection(FAIXA),'Acordo de 1975 (linhas E e M; ONU S/11849 e seguintes): largura aproximada',0)
OESTE=SINAI.intersection(faixa((31,32),(33.88,32),(33.88,31.1),(33.72,30.6),(33.82,30.0),(34.05,29.3),(34.2,28.6),(34.22,27.5),(31,27.5)))
PASSOS=faixa((32.95,30.65),(33.2,30.78),(34.5,30.8),(34.5,29.7),(33.3,29.7),(33.0,30.1))
poe('b-sinai-egito',1979,1979,OESTE.difference(PASSOS),'Tratado de 1979, Anexo I (etapas da retirada)',0); poe('b-sinai-egito',1980,1981,OESTE,'Tratado de 1979, Anexo I (linha El Arish–Ras Muhammad)',0)
ent('b-zona-neutra','Zona Neutra (Arábia Saudita e Iraque)','partilhada entre a Arábia Saudita e o Iraque',[W+'Saudi–Iraqi neutral zone',OH+'2849400']); poe('b-zona-neutra',1975,1981,ohm.forma(2849400),OH+'2849400 (CC0)')
LB=NE['LBN']; SEG=ohm.forma(2863761).intersection(LB)
ent('b-libano-livre','Líbano Livre (Saad Haddad)','governo próprio não reconhecido, apoiado por Israel; território do Líbano',[W+'State of Free Lebanon',T]); poe('b-libano-livre',1979,1981,SEG.intersection(NE['ISR'].union(DISP['B16']).buffer(.09)),OH+'2863761 (CC0), só a faixa junto à fronteira',0)
E['b-libano-israel']['fontes']=[W+'South Lebanon security belt',OH+'2863761']+E['b-libano-israel']['fontes']
SUL=adm('LBN','South Lebanon','An Nabatiyah'); BEK=adm('LBN','Beqaa').intersection(faixa((35,33),(37,33),(37,33.52),(35.95,33.6),(35.78,33.7),(35.7,33.8),(35,33.8)))
poe('b-libano-israel',1982,1982,unary_union([SUL,BEK,adm('LBN','Mount Lebanon').intersection(faixa((35.3,33.86),(35.55,33.83),(35.72,33.79),(36,33.5),(35,33.4)))]).buffer(.004).buffer(-.004),N+' (províncias) até o sul de Beirute',0)
poe('b-libano-israel',1983,1984,unary_union([SUL,BEK]).buffer(.004).buffer(-.004),N+' (províncias) até o rio Awali',0); poe('b-libano-israel',1985,1999,SEG,OH+'2863761 (CC0)',0)
IRF=NE['IRN'].intersection(NE['IRQ'].buffer(.75)); ent('b-ira-iraque','Oeste do Irã (ocupação iraquiana)','ocupado pelo Iraque; território do Irã',[W+'Iraqi invasion of Iran',W+'Battle of Khorramshahr (1980)',W+'Operation Tariq al-Qods'],band=None)
guerra(IRF,[1980,1981],lambda y:extra('ira',y),{'irq':'b-ira-iraque'},C,suav=1.5,minkm2=80,P=.015,alcance={'irq':30})
ent('b-faw','Península de al-Faw (ocupação iraniana)','ocupada pelo Irã; território do Iraque',[W+'First Battle of al-Faw',T]); poe('b-faw',1986,1987,NE['IRQ'].intersection(faixa((48.33,30.12),(48.6,30.05),(48.8,29.8),(48.3,29.8),(48.2,29.98))),'First Battle of al-Faw (linha aproximada)',0)
# ---------- 4. África
ent('b-saara-mauritania','Tiris al-Gharbiyya (Mauritânia)','disputada (ocupada pela Mauritânia)',[W+'Tiris al-Gharbiyya',T],band='x:mr')
SW=unary_union([DISP['B19'],NE['SAH']]).buffer(.002)
ent('b-saara-polisario','Saara Ocidental (parte controlada pela Frente Polisário)','disputado (controlado pela Frente Polisário, República Árabe Saaraui Democrática)',[W+'Moroccan Western Sahara Wall',W+'Western Sahara War'])
SULTI=faixa((-18,24),(-16.2,24),(-13,23),(-12,23),(-12,20.5),(-18,20.5)); poe('b-saara-mauritania',1976,1978,SW.intersection(SULTI),'Acordo de abril de 1976 (paralelo 24° N na costa até 23° N, 13° O)'); poe('b-saara-marrocos',1976,1978,SW.difference(SULTI),'Acordo de abril de 1976')
guerra(SW,range(1979,1987),lambda y:extra('saara',y),{'mar':'b-saara-marrocos','sadr':'b-saara-polisario'},C+'; muros marroquinos',suav=3,minkm2=2000); de2000('b-saara-marrocos',1987)
LIM=NE['TCD'].boundary.intersection(NE['LBY'].buffer(.03)); ent('b-aouzou','Faixa de Aouzou','disputada (controlada pela Líbia; território do Chade)',[W+'Aouzou Strip',W+'Chadian–Libyan War'],band='h:ly_green'); poe('b-aouzou',1975,1993,NE['TCD'].intersection(LIM.buffer(.93)),'Faixa de cerca de 100 km ao longo da fronteira',0)
ent('b-chade-norte','Norte do Chade (GUNT)','controlado pelo GUNT com tropas da Líbia; território do Chade',[W+'Chadian–Libyan War']); poe('b-chade-norte',1983,1986,NE['TCD'].intersection(box(10,16,26,25)),'Linha Vermelha: paralelo 16° N',0)
ERI=NE['ERI']; ent('b-eritreia-fple',[[-9999,1977,'Eritreia (FPLE e FLE)'],[1978,1990,'Eritreia (FPLE)'],[1991,9999,'Eritreia (governo provisório)']],'controlada pela Frente Popular de Libertação da Eritreia; território da Etiópia',[W+'Eritrean War of Independence',W+'Provisional Government of Eritrea','GlobalSecurity: The first liberation of Eritrea'])
guerra(ERI,[1977],lambda y:extra('eritreia',y),{'fple':'b-eritreia-fple'},C,suav=3,minkm2=800); guerra(ERI,range(1978,1988),lambda y:extra('eritreia',y),{'fple':'b-eritreia-fple'},C,suav=2,minkm2=500,alcance={'fple':45}); guerra(ERI,range(1988,1991),lambda y:extra('eritreia',y),{'fple':'b-eritreia-fple'},C,suav=3,minkm2=800); poe('b-eritreia-fple',1991,1992,ERI,N)
ent('b-tigre-fplt','Tigré (FPLT)','controlado pela Frente de Libertação do Povo do Tigré; território da Etiópia',[W+'Tigray People\'s Liberation Front']); poe('b-tigre-fplt',1989,1990,adm('ETH','Tigray'),N+' (região de hoje)',0)
ent('b-ogaden','Ogaden (ocupação somali)','ocupado pela Somália; território da Etiópia',[W+'Ogaden War',T]); guerra(NE['ETH'].intersection(box(39.3,3,49,11.5)),[1977],lambda y:extra('ogaden',y),{'som':'b-ogaden'},C,suav=4,minkm2=3000)
de2000('b-somalilandia',1991); de2000('b-anjouan',1997); ent('b-moheli','Mohéli','separada de fato das Comores (1997–1998)',[W+'Mohéli',T]); poe('b-moheli',1997,1997,adm('COM','Moûhîlî'),N); de2000('b-bakassi',1994)
ent('b-unita',[[-9999,1975,'Angola (UNITA e FNLA)'],[1976,9999,'Angola (UNITA)']],'controlada por movimento rival do governo de Luanda; território de Angola',[W+'Angolan Civil War',W+'Democratic People\'s Republic of Angola','HRW: Angola Unravels (1999)','Refworld: Angola, 1993'])
AO=NE['AGO']; guerra(AO,[1975],lambda y:extra('angola',y),{'pda':'b-unita'},C,suav=6,minkm2=5000); guerra(AO,range(1981,1993),lambda y:extra('angola',y),{'unita':'b-unita'},C,suav=5,minkm2=5000); guerra(AO,[1993],lambda y:extra('angola',y),{'unita':'b-unita'},C,suav=5,minkm2=5000); guerra(AO,range(1994,1999),lambda y:extra('angola',y),{'unita':'b-unita'},C,suav=4,minkm2=3000,alcance={'unita':110})
ent('b-npfl','Libéria (NPFL)','governo rival de Charles Taylor; território da Libéria',[W+'First Liberian Civil War','Refworld: Liberia, Events Since 1990 (1993)']); ent('b-ulimo','Libéria (ULIMO)','controlada pela ULIMO; território da Libéria',[W+'United Liberation Movement of Liberia for Democracy','Refworld: Liberia, What Hope for Peace? (1994)']); ent('b-lpc','Libéria (Conselho de Paz da Libéria)','controlada pelo Conselho de Paz da Libéria; território da Libéria',['Refworld: Liberia, What Hope for Peace? (1994)'])
guerra(NE['LBR'],range(1990,1997),lambda y:extra('liberia',y),{'npfl':'b-npfl','ulimo':'b-ulimo','lpc':'b-lpc'},C,suav=2,minkm2=250)
guerra(NE['SLE'],[1998,1999],lambda y:extra('serraleoa',y),{'ruf':'b-ruf'},C,suav=3)
ent('b-afdl','Leste do Zaire (AFDL)','controlado pela AFDL de Laurent Kabila; território do Zaire',[W+'First Congo War']); guerra(NE['COD'],[1996],lambda y:extra('congo',y),{'afdl':'b-afdl'},C,suav=3,minkm2=3000,alcance={'afdl':60})
guerra(NE['COD'],[1998,1999],lambda y:extra('congo',y),{'mlc':'b-mlc','rcdg':'b-rcd-goma','rcdml':'b-rcd-ml'},C,suav=6,minkm2=5000)
ent('b-spla','Sul do Sudão (SPLA)','controlado pelo Exército Popular de Libertação do Sudão; território do Sudão',[W+'Second Sudanese Civil War',W+'Operation Thunderbolt (1997)','HRW: Civilian Devastation (1993)','HRW: Famine in Sudan (1999)']); guerra(NE['SDS'],range(1989,2005),lambda y:extra('sudao',y),{'spla':'b-spla'},C,suav=4,minkm2=4000)
BAN={k:make_valid(shape(g)) for k,g in json.load(open('bantustoes.json')).items()}; FB='Commons: South Africa & South West Africa Bantustans Map (CC BY-SA 4.0)'
for k,n,a in(('transkei','Transkei',1976),('bop','Bophuthatswana',1977),('venda','Venda',1979),('ciskei','Ciskei',1981)):
    ent('b-'+k,n,'independência reconhecida só pela África do Sul; território da África do Sul',[W+n,W+'Bantustan',T]); poe('b-'+k,a,1993,BAN[k],FB)
ent('b-walvis','Walvis Bay','administrada pela África do Sul; reivindicada pela Namíbia',[W+'Walvis Bay',T],band='h:za_old'); 
wb=[make_valid(shape(f['geometry'])) for f in json.load(open('walvis.json'))]; poe('b-walvis',1977,1993,wb[0],OH+'2831878 (CC0)')
# ---------- 5. Ásia e Oceania
MM=NE['MMR']; WA=next(s for s in F21 if s['e']=='b-wa' and s['y0']<=2000<=s['y1'])['g']; WAN=WA.intersection(box(97,21.6,101,25)); poe('b-wa',1989,1995,WAN,'Wikipedia (mapa detalhado): só o norte',0); de2000('b-wa',1996)
LESTE=MM.intersection(box(98.3,21,101.3,24.3)).difference(WA.buffer(.01))
ent('b-mong-la','Mong La (NDAA)','governo próprio desde 1989 (Exército da Aliança Democrática Nacional); território de Mianmar',[W+'Shan State Special Region 4',W+'National Democratic Alliance Army'])
ent('b-pcb','Partido Comunista da Birmânia','controlado pelo Partido Comunista da Birmânia; território da Birmânia',[W+'Communist Party of Burma',W+'Wa State',W+'Kokang'])
E['b-kokang']['fontes']=[W+'Myanmar National Democratic Alliance Army']+E['b-kokang']['fontes']
mm=lambda y:[p for p in extra('mianmar',y) if p[2]!='wa']
guerra(LESTE,range(1975,1989),mm,{'sr4':'b-pcb','kok':'b-pcb'},C,suav=1.5,minkm2=200,P=.015,alcance={'sr4':35,'kok':25}); guerra(LESTE,range(1989,2009),mm,{'sr4':'b-mong-la','kok':'b-kokang'},C,suav=1.5,minkm2=200,P=.015,alcance={'sr4':35,'kok':25}); guerra(LESTE,range(2009,2027),mm,{'sr4':'b-mong-la'},C,suav=1.5,minkm2=200,P=.015,alcance={'sr4':35})
poe('b-pcb',1975,1988,WAN,'Wikipedia (mapa detalhado): Estado Wa, só o norte',0)
LT=adm('LKA','Yāpanaya','Mulativ','Kilinŏchchi'); guerra(LT,range(1990,2000),lambda y:extra('tamil',y),{'ltte':'b-tamil'},C,suav=1.5,minkm2=60,P=.01)
AF=lambda *n:adm('AFG',*n); ent('b-taliba','Talibã','controlado pelo Talibã; território do Afeganistão',[W+'Afghan Civil War (1992–1996)','Refworld: Chronologie des événements, Afghanistan (1995–1997)'],band='h:af21')
poe('b-taliba',1994,1994,AF('Kandahar'),N+' (províncias)',0); poe('b-taliba',1995,1995,AF('Kandahar','Hilmand','Nimroz','Farah','Hirat','Zabul','Ghazni','Paktika','Paktya','Wardak','Logar').union(max(ADM['AFG']['Uruzgan'],key=lambda g:-g.centroid.y)),N+' (12 províncias)',0)
NORTE=AF('Badakhshan','Takhar','Kunduz','Balkh','Jawzjan','Faryab','Baghlan','Samangan','Sari Pul','Bamyan','Parwan','Kapisa').union(max(ADM['AFG']['Uruzgan'],key=lambda g:g.centroid.y))
poe('b-alianca-norte',1996,1996,NORTE,N+' (províncias)',0); poe('b-alianca-norte',1997,1997,NORTE.difference(AF('Kunduz')),N+' (províncias)',0)
cl=next(s for s in F21 if s['e']=='b-alianca-norte'); poe('b-alianca-norte',1998,1999,cl['g'].union(AF('Takhar')),cl['f']+' + '+N+' (Takhar)',0)
ent('b-bougainville','República de Bougainville','governo próprio não reconhecido; território de Papua-Nova Guiné',[W+'Republic of Bougainville',W+'Bougainville conflict',T]); guerra(adm('PNG','North Solomons'),[1990],lambda y:extra('bougain',y),{'bra':'b-bougainville'},C,suav=1.5,minkm2=100,P=.01)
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
    from shapely.geometry import Point as _P
    en=unary_union([_P(o,a).buffer(.3) for a,o in esp]); fora={y:unary_union([s['g'] for s in FORMAS if s['e'] in('b-herceg-bosna','b-bosnia-ocidental') and s['y0']<=y<=s['y1']]) for y in SRP}
    for s in FORMAS:
        if s['e']=='b-srpska': g=make_valid(unary_union([s['g'],RS.difference(en)]).buffer(.012).buffer(-.024).buffer(.012)).intersection(NE['BIH']); s['g']=g.difference(fora[s['y0']]) if not fora[s['y0']].is_empty else g
    # várias zonas da mesma entidade no mesmo ano (ex.: PC da Birmânia) somam
    jun={}
    for s in FORMAS: jun.setdefault((s['e'],s['y0'],s['y1'],s['c'],s['f']) ,[]).append(s['g'])
    FORMAS=[dict(e=k[0],y0=k[1],y1=k[2],c=k[3],f=k[4],g=unary_union(v)) for k,v in jun.items()]; T0=[s for s in F21]+FORMAS; T0.sort(key=lambda s:(s['e'],s['y0'])); F=[]
    for s in T0:
        a=F[-1] if F else None
        if a and a['e']==s['e'] and a['y1']==s['y0']-1 and (a['g'].equals(s['g']) or a['f']==s['f'] and a['g'].symmetric_difference(s['g']).area<.03*a['g'].area): a=F[-1]=dict(a,y1=s['y1'])
        else: F.append(s)
    pickle.dump((F,E),open('bloco.pkl','wb')); por=collections.defaultdict(list)
    for s in F: por[s['e']].append((s['y0'],s['y1'],round(km2(s['g']))))
    for k in E:
        l=[x for x in por.get(k,[]) if x[0]<2000]
        if l or k not in por: print(k,l)

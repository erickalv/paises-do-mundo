"""Monta pontos57.txt: parte de quem mandava em cada cidade em 1400 (base1400.txt, tirado de ../bloco1400/pontos56.txt), troca a facção
nas que mudaram de mão em 1375-1399 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1375,1399
FORA=set()
base=[]
for l in open('base1400.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1400
def muda(reg,txt):
    """linhas 'anos fac, anos fac: cidade;cidade'"""
    for l in txt.strip().splitlines():
        if l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1)
        for x in c.split(';'):
            q=[b_ for b_ in base if b_[0]==reg and b_[3].split('@')[0].split('#')[0]==x.strip()]; assert q,(reg,x)
            for tr in h.split(','):
                p=tr.split(); f=p[-1]
                for an in p[:-1]: a,_,b=an.partition('-'); TR[reg,x.strip()].append((int(a),int(b or a),f))
novo=[]
def linha(reg,cc,txt):
    """linhas 'fac anos anos, fac anos: cidade;cidade' (a história de cada grupo de cidades)"""
    for l in txt.strip().splitlines():
        if not l.strip() or l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1); vis=set()
        for tr in h.split(','):
            p=tr.split(); f=p[0]
            for an in p[1:]:
                a,_,b=an.partition('-'); a,b=int(a),int(b or a); assert Y0<=a<=b<=Y1 and not vis&set(range(a,b+1)),l; vis|=set(range(a,b+1)); novo.append((reg,cc,f,a,b,c))
def mudapol(reg,pol,txt,so=None):
    """'anos fac, anos fac' para todas as cidades da região que caem dentro do polígono (das facções em so)"""
    v=[]
    for r,cc,f,x in base:
        if r!=reg or so and f not in so: continue
        n=x.split('@')[0].split('#')[0]; q=cidade.acha(x,cc)
        if not q or (reg,n) in TR: continue
        if pol.contains(Point(q[0][1],q[0][0])):
            v.append(n)
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
    print(reg,txt,len(v),'cidades:','; '.join(v))
def tudo(reg,fac,txt):
    """'anos fac, anos fac' para todas as cidades da região que em 1400 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1400
# França: a Normandia de Carlos II de Navarra até 1378; Cherbourg inglesa de 1378 a 1393 e navarra até 1404; Artois da condessa Margarida e do conde de Flandres até janeiro de 1384
muda('cem',"""1375-1377 nv: Évreux;Valognes;Carentan;Avranches;Bernay;Pont-Audemer
1375-1377 nv, 1378-1392 e, 1393-1399 nv: Cherbourg
1375-1383 at: Arras;Hesdin
1375-1376 e: Bergerac
1375-1383 fl, 1384-1399 b: Nevers;Cosne-Cours-sur-Loire;Rethel""")
# Lituânia, Polônia e a Ordem: Samogícia só desde outubro de 1398; Smolensk com príncipe próprio até setembro de 1395; Rutênia da Hungria até 1387; Belz dos mazóvios desde 1388; Podólia dos Koriatovich até 1394; terras de Vladislau de Opole
muda('les',"""1375-1397 l: Šiauliai;Raseiniai;Telšiai
1375-1394 sm: Dorogobuzh;Safonovo;Smolensk;Krasny;Demidov;Roslavl;Yelnya
1375-1386 hg: Lviv;Przemyśl;Sniatyn;Kolomyia;Berezhany;Ternopil
1375-1376 l, 1377-1386 hg: Chełm
1375-1376 l, 1377-1386 hg, 1387 p: Belz;Sokal
1375-1394 po: Kamianets-Podilskyi;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Letychiv;Zhvanets;Mohyliv;Khmilnyk;Haisyn
1375-1391 op: Wieluń
1375-1377 p, 1378-1391 op: Bydgoszcz
1375-1377 p, 1378-1391 op, 1392-1399 k: Rypin;Lipno;Dobrzyń""")
linha('les','PL,LT,LV,BY,UA,RU','p 1375-1377, op 1378-1391, p 1392-1399: Inowrocław@52.8,18.26;Gniewkowo@52.89,18.41')
# Bálcãs: Lazar da Sérvia até 1389; Vuk Branković até 1396; Balšić até 1385-1395; a Bósnia de Tvrtko na costa de 1385 a 1391 e na Dalmácia em 1390-1392; Kosača só desde cerca de 1398
muda('hung',"""1375-1395 br: Pristina;Kosovska Mitrovica;Vranje;Novi Pazar
1375-1377 zb, 1378-1395 br: Prizren;Peć
1375-1385 sr: Niš;Pirot
1375-1395 vd: Zaječar;Negotin
1375-1397 bo: Duvno;Konjic;Foča;Prijepolje;Mostar;Nevesinje
1375-1376 zb, 1377-1397 bo: Nikšić;Bileća;Trebinje;Risan;Herceg Novi
1375-1384 h, 1385-1390 bo: Kotor
1375-1389 h, 1390-1392 bo: Split;Trogir;Šibenik""")
# Albânia: Karl Thopia até 1388, Durrës com Jorge Thopia até 1392; Balsha em Shkodër, Vlorë e Berat até 1385; Ohrid dos Gropa até cerca de 1385
muda('alb',"""1375-1387 th: Krujë;Laç;Tirana;Elbasan;Librazhd
1375-1391 th: Durrës
1375-1392 zb, 1393-1395 o: Shkodër
1375-1391 al: Lezhë
1375-1384 zb: Berat;Vlorë;Fier;Lushnjë
1375-1384 gr: Ohrid;Struga;Pogradec
1375-1384 mu: Korçë
1375-1393 al: Debar;Peshkopi
1375-1376 mk, 1377-1390 br: Tetovo""")
# Moreia: Corinto dos Acciaiuoli até setembro de 1394, de Carlo Tocco até 1396 e do despotado até 1400
muda('mor','1375-1393 ac_, 1394-1395 to, 1396-1399 m: Corinto')
# Anatólia antes de Bayezid I: os beilhiques do Egeu e Germiyan até 1390, Hamid e Teke até 1391, Candar em Kastamonu até 1392, Canik até 1398; Eretna até 1381 e o cádi Burhan al-Din até 1398; Karaman até 1397
muda('anat',"""1375-1396 km: Konya;Niğde;Ereğli;Aksaray;Silifke;Karaman;Mut
1375-1380 et, 1381-1397 kb: Kayseri;Sivas;Tokat;Yozgat;Çorum;Suşehri;Şebinkarahisar
1375-1391 am: Amasya
1375-1397 ck: Samsun;Ordu
1375-1391 cd: Kastamonu;Boyabat;Çankırı;Safranbolu
1375-1380 hm: Akşehir
1375-1390 hm: Isparta
1375-1390 tk: Antalya
1375-1380 gm: Kütahya;Simav
1375-1389 gm: Uşak;Denizli
1375-1389 sa: Manisa
1375-1389 ay: İzmir;Tire;Aydın
1375-1389 mn: Muğla
1375-1385 qq, 1386-1387 sh, 1388-1393 qq: Erzurum;İspir;Van;Erciş;Kars;Ağrı;Iğdır;Horasan;Muş
1375-1393 kd: Bitlis;Hakkari;Başkale;Cizre;Şırnak
1375-1393 ar: Diyarbakır;Bingöl;Urfa;Viranşehir;Siverek""")
# Timur no Irã: Khorasan em 1381, Sistão em 1383, Astarabad e Rayy em 1384, Azerbaijão em 1386 (dos Qara Qoyunlu de 1388 a 1391), Mazandaran em 1392, Fars em 1393; Bagdá em 1393, retomada pelos jalaíridas em 1394
muda('pers',"""1375-1385 jl, 1388-1391 qq: Tabriz;Ardabil;Maragheh;Khoy;Urmia;Ahar;Mahabad
1375-1385 jl: Hamadan;Kermanshah;Sanandaj
1375-1383 jl: Zanjan;Qazvin;Tehran
1375-1392 mz: Qom;Isfahan;Shiraz;Kazerun;Kashan;Arak;Bushehr;Fasa;Abadeh;Yasuj;Shahr-e Kord;Behbahan;Saveh;Neyriz;Yazd;Kerman;Bam;Sirjan;Rafsanjan;Baft;Shushtar;Dezful;Ahvaz
1375-1392 jl: Hoveyzeh;Khorramshahr
1375-1385 lk: Khorramabad
1375-1383 av: Semnan;Damghan;Shahrud;Gorgan;Gonbad
1375-1391 gl: Firuzkuh
1375-1380 sb: Nishapur;Sabzevar
1375-1380 jq: Mashhad;Quchan;Bojnurd
1375-1380 kt: Torbat;Qaen;Birjand;Tabas;Gonabad;Kashmar
1375-1382 mi: Nehbandan;Zabol
1383-1399 sh: Zabol""")
muda('cauc','1375-1383 jl: Zanjan'); tudo('cauc','sh','1375-1385 jl, 1388-1391 qq')
muda('khor',"""1375-1380 sb: Nishapur;Sabzevar;Esfarayen;Jajarm;Abbasabad
1375-1380 jq: Mashhad;Sarakhs;Quchan;Bojnord
1375-1380 kt: Torbat-e Heydarieh;Torbat-e Jam;Kashmar;Taybad;Khaf;Gonabad;Birjand;Tabas;Ferdows;Qaen
1375-1382 mi: Nehbandan
1375-1383 av: Damghan;Shahrud;Gorgan""")
muda('basra','1375-1392 qq: Mosul;Sinjar;Zakho;Erbil\n1375-1392 jl: Kirkuk;Sulaymaniyah'); tudo('basra','jl','1393 sh')
muda('afeg',"""1375-1380 kt: Herat;Chaghcharan;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Tulak;Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi
1375-1382 mi: Farah;Delaram;Zaranj""")
# Índia: os Tughlaq até a invasão de Timur (dezembro de 1398); Jaunpur desde 1394; Khandesh desde 1382; Madurai até 1378; Khizr Khan no Punjab desde 1398
tudo('india','kk_','1375-1397 tg'); tudo('india','sq','1375-1393 tg'); tudo('india','tm_','1375-1397 tg'); tudo('india','mw_','1375-1397 tg'); tudo('india','gu','1375-1397 tg'); tudo('india','kz','1375-1381 tg'); tudo('india','rd','1375-1394 rk')
muda('india','1375-1377 md: Madurai;Virudhunagar;Theni;Dindigul;Palani;Ramanathapuram;Sivaganga;Pudukkottai')
# Vietnã: os Trần até março de 1400; o norte da atual costa central nas mãos de Po Binasuor de 1378 a 1390
muda('vietna','1375-1377 tn, 1378-1389 cp, 1390-1399 tn: Vinh;Hà Tĩnh;Ba Đồn;Đồng Hới;Quảng Trị;Huế;Con Cuông')
tudo('vietna','ho','1375-1399 tn'); 
# Marrocos: Marraquexe de Abd al-Rahman (1374-1384); Trípoli dos Banu Thabit até 1401
muda('mar','1375-1383 mq: Marrakech;El Kelaa;Safi')
muda('fezzan','1375-1399 bt: Tripoli;Misrata;Gharyan;Bani Walid')
# Vyazma e o leste com os príncipes de Smolensk até a tomada lituana de 1395 (artigo Vyazma: os príncipes locais foram expulsos em 1403)
muda('les','1375-1394 sm: Vyazma;Spas-Demensk')
o=open('pontos57.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1375-1399 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
def faixas(ys):
    ys=sorted(ys); o=[]
    for y in ys:
        if o and o[-1][1]==y-1: o[-1][1]=y
        else: o.append([y,y])
    return o
L=[]
for r,cc,f,x in base:
    k=(r,x.split('@')[0].split('#')[0]); tr=TR.get(k,[]); ant=set()
    for a,b,g in tr: L.append((r,cc,g,a,b,x)); assert not ant&set(range(a,b+1)),(k,tr); ant|=set(range(a,b+1))
    for a,b in faixas(set(range(Y0,Y1+1))-ant): L.append((r,cc,f,a,b,x))
for LL in(L,novo):
    G=collections.OrderedDict()
    for r,cc,f,a,b,x in LL: G.setdefault((r,cc,f,a,b),[]).append(x)
    for (r,cc,f,a,b),X in G.items(): o.write(f'{r}|{cc}|{f}|{a}-{b}|{";".join(X)}\n')
o.close()
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos57.txt')   # acertos comuns a vários blocos

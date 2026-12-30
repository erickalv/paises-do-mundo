"""Monta pontos56.txt: parte de quem mandava em cada cidade em 1425 (base1425.txt, tirado de ../bloco1425/pontos55.txt), troca a facção
nas que mudaram de mão em 1400-1424 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1400,1424
FORA=set()
base=[]
for l in open('base1425.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1425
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
    """'anos fac, anos fac' para todas as cidades da região que em 1425 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1425
# França: a Normandia tomada por Henrique V de 1417 a 1419; o tratado de Troyes (maio de 1420) e as cidades que só caíram depois
muda('cem',"""1400-1416 v, 1417-1419 n: Caen;Bayeux;Lisieux;Argentan;Alençon;Mortagne-au-Perche
1400-1417 v, 1418-1419 n: Falaise;Vire;Coutances;Saint-Lô;Carentan;Valognes;Avranches;Évreux;Louviers;Bernay;Pont-Audemer
1400-1418 v, 1419 n: Rouen;Vernon;Mantes;Dieppe;Fécamp;Gournay-en-Bray;Neufchâtel-en-Bray;Gisors;Pontoise;Montivilliers
1400-1419 v: Paris;Saint-Denis;Versailles;Chartres;Creil;Troyes;Reims;Châlons-en-Champagne;Laon;Soissons;Senlis;Beauvais;Provins;Épernay;Sézanne;Nogent-sur-Seine;Amiens;Abbeville;Saint-Quentin;Doullens;Langres;Chaumont;Melun;Sens
1400-1420 v: Dreux
1400-1421 v: Meaux;Compiègne;Château-Thierry
1400-1424 v: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe
1400-1419 v: Péronne;Montdidier;Roye;Boulogne-sur-Mer
1400-1419 v, 1420-1423 e: Mâcon;Auxerre;Bar-sur-Seine""")
muda('cem','1400-1403 nv, 1404-1417 v, 1418-1419 n: Cherbourg'); muda('cem','1400-1403 b, 1404-1419 v: Rethel'); muda('cem','1400-1403 b: Nevers;Cosne-Cours-sur-Loire')   # de Carlos III de Navarra até 1404
linha('cem','FR','n 1415-1419, e 1420-1424, v 1400-1414: Harfleur@49.507,0.198')
# Ordem Teutônica: a Samogícia de 1398 à revolta de 1409; Dobrzyń até o resgate de 1405 e de novo em 1409. Smolensk de Yuri, 1401-1404. Podólia ocidental da Coroa polonesa até 1411
muda('les',"""1400-1408 k: Šiauliai;Raseiniai;Telšiai
1401-1403 sm: Smolensk;Krasny;Demidov;Roslavl;Yelnya
1400-1410 p: Kamianets-Podilskyi;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Letychiv;Zhvanets;Mohyliv""")
linha('les','PL,LT,LV,BY,UA,RU','k 1400-1404 1409, p 1405-1408 1410-1424: Rypin@53.07,19.41;Lipno@52.85,19.18;Dobrzyń@52.64,19.32')
# Hungria e Dalmácia: Belgrado e o Mačva da Sérvia desde 1403-1404; Zadar com Ladislau de Nápoles de 1403 a 1409; Šibenik veneziana em 1412, Split e Trogir em 1420; Zeta dos Balšić até 1421
muda('hung',"""1400-1403 h: Belgrado;Šabac
1400-1401 o: Niš
1402-1411 br: Pristina;Prizren;Kosovska Mitrovica;Peć;Vranje
1400-1420 zb: Podgorica;Budva
1400-1402 h, 1403-1408 ln: Zadar;Nin
1400-1402 h, 1403-1408 ln, 1409-1411 h: Šibenik
1400-1402 h, 1403-1408 ln, 1409-1419 h: Trogir
1400-1402 h, 1403-1412 hv, 1413-1419 h: Split
1400-1419 ko: Kotor
1400-1415 bo: Makarska;Omiš Leste;Vrgorac;Metković
1400-1410 bo: Srebrenica""")
# Albânia antes da conquista otomana: Krujë (1415), Vlorë e Berat (1417), Gjirokastër (1418)
muda('alb',"""1400-1414 al: Krujë;Laç;Burrel;Rrëshen;Tirana;Elbasan;Librazhd;Kukës
1400-1416 va: Berat;Vlorë;Fier;Lushnjë
1400-1417 ze: Gjirokastër""")
# Moreia: Corinto dos hospitalários de 1400 a 1404; Tessalônica e a costa em nomes56.py
muda('mor','1400-1403 hs: Corinto')
# Anatólia: tudo de Bayezid I até a batalha de Ancara (julho de 1402); depois os beilhiques restaurados por Timur e os filhos de Bayezid
muda('anat',"""1400-1401 ot: Konya;Niğde;Ereğli;Aksaray;Silifke;Karaman;Mut;Samsun;Kastamonu;Boyabat
1400-1401 ot, 1402-1418 km: Kayseri
1402-1413 km: Akşehir;Isparta
1400-1401 ot, 1411-1413 km: Kütahya;Uşak;Simav;Denizli
1400-1401 1414-1421 ot: İzmir;Tire;Aydın
1402-1424 mn: Muğla
1402-1409 sa, 1410-1412 mh: Manisa
1402-1422 tk: Antalya
1402-1416 cd: Çankırı;Safranbolu
1402 is, 1403 mh, 1404-1409 su, 1410-1412 mh: Bursa;Balıkesir;Eskişehir;Bolu;İznik;Bergama
1402-1403 mh, 1404-1409 su, 1410-1412 mh: Ankara
1402-1412 mh: Sivas;Tokat;Suşehri;Yozgat;Çorum;Amasya;Ordu
1400-1409 er: Erzincan;Kemah;Bayburt;Tercan
1400-1405 sh: Erzurum;İspir;Van;Erciş;Hakkari;Başkale;Kars;Ağrı;Iğdır;Horasan;Bitlis;Muş
1400-1401 sh: Diyarbakır;Siverek;Viranşehir;Urfa;Bingöl;Cizre;Şırnak
1400-1408 ar: Mardin""")
# Timur até fevereiro de 1405 ("sh": Timur e depois Shah Rukh); Omar e Abu Bakr no oeste até 1408 ("mk"); os Qara Qoyunlu no Azerbaijão desde 1406; Shah Rukh em Tabriz no fim de 1420
muda('pers',"""1405-1407 mk: Zanjan;Hamadan;Kermanshah;Qazvin;Sanandaj;Khorramabad;Arak;Saveh;Tehran
1419 qq: Zanjan;Qazvin;Saveh
1405-1413 fa: Isfahan;Shiraz;Kazerun;Qom;Kashan;Bushehr;Fasa;Abadeh;Yasuj;Shahr-e Kord;Behbahan;Yazd;Neyriz
1411-1420 jl: Shushtar;Dezful;Ahvaz;Hoveyzeh;Khorramshahr""")
tudo('pers','qq','1400-1404 sh, 1405 mk, 1420 sh'); muda('cauc','1405-1407 mk, 1419 qq, 1400-1404 1408-1418 1420-1424 sh: Zanjan'); tudo('cauc','qq','1400-1404 sh, 1405 mk, 1420 sh')
muda('basra',"""1401 sh, 1400 1402 jl, 1403-1404 sh, 1405-1410 jl: Baghdad;Badra;Samarra;Tikrit;Khanaqin;Ana
1400-1404 sh: Kirkuk;Sulaymaniyah;Mosul;Sinjar;Erbil;Zakho""")
muda('afeg','1405-1406 ph: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi;Kabul;Ghazni;Jalalabad;Gardez;Khost;Bamiyan;Charikar;Sharana;Waras;Mehtar Lam;Asadabad Sul;Panjshir')
muda('badk','1405-1406 ph: Balkh;Mazar-i-Sharif;Khulm;Aybak;Taloqan;Kunduz;Khost wa Fereng;Baghlan')
tudo('tra','sh','1405-1408 kh')
# Índia: os Tughlaq em Délhi até 1413; Khizr Khan no Punjab e em Multan desde 1398; Kondavidu dos Reddi até 1424; Warangal dos velamas; Malwa e Guzerate
muda('india',"""1400-1413 kk_: Ludhiana;Ferozepur;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Fazilka;Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan;Lahore;Gujranwala;Kasur;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Attock;Hasan Abdal;Bhakkar;Mianwali;Haripur;Abbottabad;Mansehra;Dera Ismail Khan
1400-1423 rk: Guntur;Narasaraopet;Ongole;Vijayawada
1400-1423 ra_: Warangal;Khammam;Nalgonda""")
tudo('india','sy','1400-1413 tg')
# Gales de Owain Glyndŵr: as montanhas desde 1401, quase tudo de 1404 a 1406, só o noroeste em 1407 e 1408 (Harlech cai em fevereiro de 1409)
linha('gales','GB','i 1400-1424: Caernarfon@53.14,-4.27;Conwy@53.28,-3.83;Beaumaris@53.26,-4.09;Holyhead@53.31,-4.63;Rhuddlan@53.29,-3.47;Flint@53.25,-3.13;Denbigh@53.18,-3.42;Wrexham@53.05,-2.99;Shrewsbury@52.71,-2.75;Welshpool@52.66,-3.15;Montgomery@52.56,-3.15;Ludlow@52.37,-2.72;Hereford@52.06,-2.72;Monmouth@51.81,-2.71;Abergavenny@51.82,-3.02;Brecon@51.95,-3.39;Swansea@51.62,-3.94;Pembroke@51.67,-4.91;Tenby@51.67,-4.7;Haverfordwest@51.8,-4.97')
linha('gales','GB','i 1400, g 1401-1408, i 1409-1424: Dolgellau@52.74,-3.89;Bala@52.91,-3.6;Machynlleth@52.59,-3.85')
linha('gales','GB','i 1400-1402, g 1403-1406, i 1407-1424: Llandovery@51.99,-3.8;Llandeilo@51.88,-3.99;Llanidloes@52.45,-3.54;Corwen@52.98,-3.38;Rhayader@52.3,-3.51;Tregaron@52.22,-3.93')
linha('gales','GB','i 1400-1403, g 1404-1408, i 1409-1424: Harlech@52.86,-4.11;Porthmadog@52.93,-4.13')
linha('gales','GB','i 1400-1403, g 1404-1407, i 1408-1424: Aberystwyth@52.41,-4.08')
linha('gales','GB','i 1400-1403, g 1404-1405, i 1406-1424: Cardiff@51.48,-3.18;Carmarthen@51.86,-4.31;Cardigan@52.08,-4.66')
# Ceilão: Gampola até a subida de Parakramabahu VI
tudo('ceilao','p','1400-1411 gp')
# Vietnã: a dinastia Hồ (1400-1407), os Trần posteriores (até 1413) e a ocupação Ming
muda('vietna',"""1400-1406 ho, 1407-1412 lt, 1413-1423 mi: Con Cuông
1400-1406 ho, 1407-1412 lt, 1413-1424 mi: Thanh Hóa;Vinh;Hà Tĩnh;Ba Đồn;Đồng Hới;Quảng Trị;Huế
1400-1406 ho, 1407-1424 mi: Hòa Bình;Sơn La;Điện Biên
1402-1406 ho: Đà Nẵng;Hội An;Tam Kỳ;Quảng Ngãi""")
tudo('vietna','mi','1400-1406 ho')
# Marrocos: Marraquexe ainda merínida; Argel zianida; Mutapa só por volta de 1430; Ifat até 1415; Gao e Tombuctu do Mali
tudo('mar','hi','1400-1424 mr'); tudo('saara','th','1400-1424 zy'); tudo('az','mup','1400-1424 x'); tudo('ch','har','1400-1414 if')
o=open('pontos56.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1400-1424 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos56.txt')   # acertos comuns a vários blocos

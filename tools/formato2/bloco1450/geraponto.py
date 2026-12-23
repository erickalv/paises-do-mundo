"""Monta pontos54.txt: parte de quem mandava em cada cidade em 1475 (base1475.txt, tirado de ../bloco1475/pontos53.txt), troca a facção
nas que mudaram de mão em 1450-1474 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1450,1474
FORA=set()
base=[]
for l in open('base1475.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1475
def muda(reg,txt):
    """linhas 'anos fac: cidade;cidade'"""
    for l in txt.strip().splitlines():
        if l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1); p=h.split(); f=p[-1]
        for x in c.split(';'):
            q=[b_ for b_ in base if b_[0]==reg and b_[3].split('@')[0].split('#')[0]==x.strip()]; assert q,(reg,x)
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
    """'anos fac, anos fac' para todas as cidades da região que em 1475 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1475
# Prússia: a Ordem Teutônica até a revolta de fevereiro de 1454; na Guerra dos Treze Anos, as cidades que voltaram à Ordem; paz de Toruń em outubro de 1466
muda('les',"""1450-1453 k: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola;Toruń;Brodnica;Grudziądz;Elbląg;Malbork;Sztum;Nowy Staw;Lidzbark Warmiński;Braniewo;Orneta;Olsztyn;Biskupiec
1454-1465 k: Chojnice
1454-1456 k: Tczew;Malbork;Sztum;Nowy Staw
1457-1459 k: Malbork
1457-1465 k: Sztum;Brodnica;Starogard
1460-1463 k: Puck
1455-1463 k: Lidzbark Warmiński;Orneta;Olsztyn;Biskupiec
1455-1460 k: Braniewo
1450-1461 mz: Rawa""")
linha('les','PL,RU','k 1450-1453 1455-1474, p 1454: Kaliningrad;Chernyakhovsk;Sovetsk;Gusev;Kętrzyn;Bartoszyce;Ełk;Giżycko')
linha('les','PL','k 1450-1453 1455-1465, p 1454 1466-1474: Iława Norte@53.62,19.57')
linha('les','PL,UA','mz 1450-1461, p 1462-1474: Belz@50.38,24.01;Sokal')
# Sérvia: o Despotado até junho de 1459; Kosovo e o vale do Lab desde 1455, Kruševac desde 1454. Bósnia: reino até junho de 1463; Jajce húngara desde dezembro. Terras dos Kosača até 1465
muda('hung',"""1450-1458 sr: Smederevo;Valjevo;Lazarevac;Kragujevac;Kraljevo;Užice;Šabac
1450-1457 sr: Požarevac
1450-1453 sr: Kruševac
1450-1454 sr: Pristina;Prizren;Kosovska Mitrovica;Peć;Vranje;Novi Pazar;Podgorica
1455-1473 zc: Podgorica
1450-1462 bo: Zenica;Livno;Glamoč;Bosansko Grahovo;Jajce;Banja Luka;Doboj
1450-1462 bo: Tuzla
1450 bo: Sarajevo
1450-1464 sav: Duvno;Konjic;Foča;Nevesinje;Bileća;Nikšić;Prijepolje
1450-1465 sav: Mostar;Trebinje
1450-1470 sav: Makarska;Omiš Leste;Vrgorac;Metković""")
linha('hung','BA,RS','bo 1450-1461, o 1462-1474: Srebrenica;Zvornik')
# Albânia: a liga de Skanderbeg até a morte dele, em janeiro de 1468; depois Veneza guarda Krujë; Elbasan otomana desde 1466
linha('alb','AL,MK','sk 1450-1467, v 1468-1474: Krujë@41.51,19.79;Laç@41.64,19.71')
linha('alb','AL,MK','sk 1450-1467, x 1468-1474: Burrel;Rrëshen;Tirana@41.33,19.82')
linha('alb','AL,MK','sk 1450-1465, o 1466-1474: Elbasan;Librazhd')
linha('alb','AL,MK,XK','o 1450-1474: Berat;Vlorë;Gjirokastër;Korçë;Fier;Lushnjë;Pogradec;Ohrid;Debar;Struga;Kukës;Tetovo;Peshkopi')
linha('alb','AL','v 1450-1474: Durrës;Shkodër;Lezhë')
# Anatólia: Karaman até 1468-1474; Candar e Trebizonda até 1461; os Qara Qoyunlu até 1467; Harput dos Dulkadir até 1465
muda('anat',"""1450-1467 km: Konya
1450-1473 km: Silifke;Mut
1450-1469 km: Aksaray;Niğde;Ereğli
1450-1473 km: Karaman
1450-1467 km: Kayseri
1450-1460 tz: Trabzon;Giresun;Rize
1450-1460 x: Gümüşhane
1450-1472 aq: Şebinkarahisar
1450-1464 dk: Harput
1450-1467 qq: Van;Erciş;Hakkari;Başkale;Kars;Ağrı;Iğdır;Horasan;Bitlis;Muş;Erzurum;Tercan;İspir;Bayburt
1450-1456 qq: Erzincan;Kemah""")
linha('anat','TR','cd 1450-1460, ot 1461-1474: Kastamonu;Sinop;İnebolu;Boyabat')
linha('anat','TR','ot 1450-1474: Samsun;Çankırı@40.60,33.62;Çorum;Amasya;Ankara;Safranbolu;Ordu;Akşehir;Antalya;Isparta')
linha('anat','TR','al 1450-1470, ot 1471-1474: Alanya')
# Irã, Iraque e Cáucaso: os Qara Qoyunlu até a derrota de novembro de 1467 e a morte de Hasan Ali em 1468; o Irã central com o timúrida Muhammad até 1451; Bagdá até 1469
Q='Tabriz;Marand;Maragheh;Ahar;Sarab;Khoy;Salmas;Urmia;Maku;Mahabad;Yerevan;Ejmiatsin;Gavar;Nakhchivan;Julfa;Ganja;Barda;Shusha;Kapan;Goris;Shamkir;Ijevan;Ardabil;Zanjan;Lankaran'
muda('cauc','1450-1467 qq: '+Q+'\n1450-1474 sv: Derbent')
muda('basra','1450-1467 qq: Mosul;Sinjar;Erbil;Zakho\n1450-1468 qq: Baghdad;Kut;Ad Diwaniyah;Najaf;Karbala;Hillah;Badra;Ali al-Gharbi;Samarra;Samawah;Al-Rumaitha;Kirkuk;Sulaymaniyah;Tikrit;Khanaqin;Ana;Amarah')
muda('pers',"""1450-1467 qq: Tabriz;Ardabil;Maragheh;Khoy;Urmia;Zanjan;Ahar;Mahabad;Hamadan;Kermanshah;Qazvin;Sanandaj
1450-1451 ti: Qom;Isfahan;Shiraz;Kazerun;Tehran;Kashan;Arak;Khorramabad;Bushehr;Fasa;Abadeh;Yasuj;Shahr-e Kord;Behbahan;Saveh;Neyriz;Kerman;Yazd;Bam;Sirjan;Rafsanjan;Baft;Lar;Jiroft;Kahnuj
1452-1468 qq: Qom;Isfahan;Shiraz;Kazerun;Tehran;Kashan;Arak;Khorramabad;Bushehr;Fasa;Abadeh;Yasuj;Shahr-e Kord;Behbahan;Saveh;Neyriz;Kerman;Yazd;Bam;Sirjan;Rafsanjan;Baft;Lar;Jiroft;Kahnuj
1450-1468 tm: Semnan;Firuzkuh""")
# Transoxiana e Afeganistão: Herat de Abul-Qasim Babur até 1457; Abu Said em Samarcanda desde 1451, em Balkh desde 1454, em Herat desde 1459, até fevereiro de 1469
tudo('khor','p','1450-1458 tm, 1459-1468 as')
muda('pers','1459-1468 as: Mashhad;Nishapur;Sabzevar;Torbat;Qaen;Birjand;Quchan;Bojnurd;Gorgan;Damghan;Shahrud;Tabas;Gonabad;Kashmar;Nehbandan;Gonbad')
tudo('afeg','tm','1459-1468 as'); tudo('afeg','ct','1450-1458 tm, 1459-1468 as')
tudo('badk','tm','1454-1468 as')
muda('badk','1450-1465 bdx: Fayzabad;Jurm;Rustaq\n1466-1468 as: Fayzabad;Jurm;Rustaq'); tudo('badk','hm','1450 tm, 1451-1468 as')
tudo('tra','sm','1450 ab, 1451-1468 as'); tudo('tra','fe','1450 ab, 1451-1468 as')
# Índia: os Sayyid em Délhi até abril de 1451; Junagadh dos Chudasama até 1470; a costa de Andhra e o Telangana leste dos Gajapati; Goa e Belgaum de Vijayanagara até 1472
muda('india',"""1450 sy: Delhi;Gurgaon;Meerut;Bulandshahr;Rewari;Rohtak;Jhajjar
1450-1469 cd_: Junagadh;Porbandar
1450-1471 vj: Belgaum;Kittur;Savantwadi
1450-1453 vj: Guntur;Narasaraopet;Ongole
1450-1459 vj: Nellore;Kavali
1460-1470 or: Warangal;Khammam;Bhadrachalam""")
# Ceilão: Parakramabahu VI reina na ilha inteira, com Jaffna de 1450 a 1467; Kandy se separa por volta de 1469
tudo('ceilao','jf','1450-1466 p'); tudo('ceilao','k','1450-1468 p')
# Vietnã: Champa até a queda de Vijaya, em março de 1471
muda('vietna','1450-1470 cp: Đà Nẵng;Hội An;Tam Kỳ;Quảng Ngãi;Quy Nhơn;Phù Mỹ')
# Japão: antes da guerra de Ōnin (1467) não há domínios à parte
for f in 'od hk as am ou im tk us da sh ot'.split(): tudo('jap',f,'1450-1466 x')
# Marrocos: os merínidas até 1465, o xerife idríssida até 1471, depois os oatácidas; Tânger e Arzila em b53 já são portuguesas
tudo('mar','oa','1450-1464 mr, 1465-1471 jo')
# Iêmen: os rassúlidas até 1454
tudo('iem','tt','1450-1453 rs')
# Songhai: Tombuctu dos tuaregues até 1468; Djenné até 1473; o resto do delta com o Mali até Sunni Ali
muda('ao',"""1450-1467 tua: Tombouctou;Goundam
1450-1472 dj: Djénné
1450-1467 mal: Mopti;Ténenkou;Niafunké;Bandiagara""")
# Hasankeyf dos aiúbidas até a tomada por Uzun Hasan (1462)
muda('anat','1450-1461 ayb: Hasankeyf;Siirt')
o=open('pontos54.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1450-1474 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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

"""Monta pontos70.txt: parte de quem mandava em cada cidade em 1075 (base1075.txt, tirado de ../bloco1075/pontos69.txt), troca a facção
nas que mudaram de mão em 1050-1074 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1050,1074
FORA=set()
base=[]
for l in open('base1075.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1075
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
    """'anos fac, anos fac' para todas as cidades da região que em 1075 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1075
# França: o Maine de Hugo IV até março de 1051, de Godofredo Martel até novembro de 1060, de Herberto II até 1062, normando de 1063 à revolta de 1069 e de novo desde 1073; Saintes angevina até 1062; a Gasconha separada da Aquitânia até 1058
muda('cem',"""1050 me_, 1051-1059 aj_, 1060-1062 me_, 1063-1068 nb_, 1069-1072 me_, 1073-1074 nb_: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe
1050-1061 aj_, 1062-1074 aq_: Saintes
1050-1057 ga_, 1058-1074 aq_: Auch;Condom;La Réole;Bordeaux;Bayonne;Dax;Mont-de-Marsan;Libourne""")
# Gales: Powys de Gruffydd ap Llywelyn e de Bleddyn ap Cynfyn, com Gwynedd; a fronteira de Montgomery galesa até 1063
tudo('gales','pm_','1050-1074 go_'); muda('gales','1050-1062 go_: Montgomery;Wrexham')
# Rus: Yaroslav, o Sábio, até fevereiro de 1054; depois Iziaslav em Kiev, Sviatoslav em Chernigov, Vsevolod em Pereiaslavl, Vyacheslav (até 1057) e Igor (até 1060) em Smolensk; Sviatoslav em Kiev desde março de 1073
muda('les',"""1050-1053 kv, 1054-1074 vv_: Poltava;Lubny;Myrhorod;Hadiach;Pereiaslav
1050-1053 kv, 1054-1072 sm_, 1073-1074 vv_: Toropets;Zapadnaya Dvina;Nelidovo;Bely;Velizh;Krychaw;Mstsislaw;Safonovo;Dorogobuzh;Spas-Demensk;Vyazma;Roslavl;Yelnya;Smolensk;Krasny;Demidov
1050-1053 kv, 1054-1072 cg, 1073-1074 kv: Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Sevsk;Kursk;Rylsk;Putyvl;Starodub;Zhizdra;Kirov;Chernihiv;Trubchevsk;Mglin;Pochep;Karachev;Bryansk;Sumy;Serpeisk;Mosalsk;Meshchovsk
1050-1053 kv, 1054-1056 vo_, 1057-1074 kv: Lutsk;Kovel;Chełm;Volodymyr;Rivne;Ostroh;Zbarazh;Sokal;Belz""")
# Estônia: Yuryev (Tartu) da Rus de 1030 a 1061
muda('liv','1050-1060 kv: Tartu')
# Hungria: a Sírmia bizantina até a guerra de 1071
muda('hung','1050-1070 bz: Sremska Mitrovica;Zemun;Šabac')
# Anatólia: bizantina até depois de Manziquerta (agosto de 1071); Ani bizantina de 1045 a agosto de 1064, seljúcida e dos xadádidas desde 1072; o Reino de Kars até 1065; Roussel de Bailleul em Ancira (1073) e em Amasya (1074)
muda('anat',"""1050-1071 bz, 1072-1074 tk_: Kastamonu;Kayseri;Sivas;Yozgat;Çorum;Suşehri;Şebinkarahisar
1050-1071 bz, 1072 tk_, 1073 ro_, 1074 tk_: Çankırı
1050-1072 bz, 1073 ro_, 1074 bz: Ankara
1050-1071 bz, 1072-1073 tk_, 1074 ro_: Tokat;Amasya
1050-1070 bz, 1071-1074 fl_: Elbistan;Göksun;Afşin;Maraş;Kahta;Adıyaman
1050-1072 bz, 1073-1074 fl_: Malatya;Darende;Gaziantep;Birecik;Kilis;Siverek;Tarsus;Mersin;Adana;Pozantı;Kozan;Kadirli;Harput;Tunceli
1050-1070 bz: Başkale;Van;Erciş;Muş;Bingöl;Erzincan;Kemah;Divriği
1050-1070 bz: Erzurum;İspir;Bayburt;Tercan;Horasan
1050-1074 bz: Gümüşhane
1050-1064 ka_, 1065-1073 bz: Kars
1050-1063 bz, 1064-1071 sj: Ani;Digor
1050-1063 bz: Iğdır
1050-1070 bz: Ağrı""")
# Cáucaso e noroeste da Pérsia: Azerbaijão dos rauádidas até Alp Arslan os tirar (1070-1071), Ganja e Dvin dos xadádidas
muda('cauc',"""1050-1069 rw_: Tabriz;Sarab;Marand;Ahar;Khoy;Salmas;Urmia;Maku;Mahabad;Ardabil;Maragheh
1050-1074 xg_: Ganja;Barda;Shamkir
1050-1063 xg_: Yerevan;Ejmiatsin
1050-1063 rw_: Nakhchivan;Julfa
1050-1074 siu: Goris;Shusha;Gavar""")
muda('pers',"""1050-1069 rw_: Tabriz;Ardabil;Khoy;Urmia;Ahar;Mahabad;Maragheh
1050 kk_: Isfahan;Kashan;Shahr-e Kord;Yazd
1050-1054 an_: Kermanshah;Sanandaj
1050-1054 bu_: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful;Behbahan
1050-1061 bu_, 1062 sk_, 1063-1074 sj: Shiraz;Kazerun;Bushehr;Fasa;Lar;Yasuj;Abadeh;Neyriz""")
# Iraque: os búyidas até Tughril entrar em Bagdá em dezembro de 1055; al-Basasiri de 27 de dezembro de 1058 a dezembro de 1059
muda('basra',"""1050-1054 bu_, 1055-1057 sj, 1058 bsi, 1059-1074 sj: Baghdad;Samarra;Tikrit;Ana;Hillah;Karbala;Najaf;Ad Diwaniyah
1050-1054 bu_: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Nasiriyah;Shatrah;Al-Rumaila;Al-Majar;Kut;Ali al-Gharbi;Amarah;Samawah;Al-Rumaitha;Badra;Khanaqin""")
# Iêmen: os sulaíidas nascem no monte Haraz em 1047; Zabid em 1060, Áden em 1062, Sanaa em 1063
muda('iem',"""1050-1062 sn_: Sanaa;Dhamar;Rada
1050-1059 nj_: Zabid;Hodeidah;Bayt al-Faqih;Mokha;Luhayyah
1050-1061 mn_: Aden;Lahij;Ad Dali
1050-1061 x: Taizz;Ibb""")
# Tunísia: os ziridas em Cairuão até 1057; Gafsa desde c. 1053, Tunis desde c. 1059, Sfax desde c. 1059
tudo('tun','sr_','1050-1056 zi_, 1057-1074 sr_'); tudo('tun','kb_','1050-1056 zi_, 1057-1058 sr_, 1059-1074 kb_'); tudo('tun','sf_','1050-1058 zi_, 1059-1074 sf_'); tudo('tun','rd_','1050-1052 zi_, 1053-1074 rd_'); tudo('tun','gj_','1050-1056 zi_, 1057-1074 gj_')
# Marrocos: os almorávidas em Sijilmassa em 1055, no Sus em 1056, em Aghmat em 1058; Fez e o norte dos magrauas até c. 1069-1070, Tadla e Salé dos Banu Ifran, Tamesna dos bargauatas
muda('mar',"""1050-1068 mf_: Fès;Sefrou;Meknès;Ksar el-Kebir;Ouezzane;Taza;Guercif;Azrou;Al Hoceima Sul
1050-1057 if_: Khenifra;Beni Mellal;Kasba Tadla;Azilal
1050-1062 bg_: Salé;Rabat;Khouribga;Casablanca;Settat
1050-1054 sj_: Rissani;Errachidia;Erfoud;Zagora;Midelt
1050-1057 ag_: Marrakech;El Kelaa;Tinmel;Essaouira;Safi
1050-1055 su_: Agadir;Tiznit;Taroudant;Tafraout;Guelmim;Tata;Sidi Ifni""")
# Índia: Vengi dos Chalukyas orientais (Rajaraja Narendra até 1061, Vijayaditya VII depois), sob a tutela dos Chola
muda('india','1050-1074 ec_: Rajahmundry;Masulipatam;Eluru;Vijayawada;Guntur;Narasaraopet')
# Bengala: a revolta dos caivartas em Varendra é do reinado de Mahipala II (c. 1070-1071)
tudo('india','kv_','1050-1070 pl_, 1071-1074 kv_')
# Ceilão: Rajarata dos Chola até 1070; Rohana dos príncipes locais e de Vijayabahu desde 1055
muda('ceilao',"""1050-1069 co_: Puttalam;Chilaw;Kurunegala;Matale;Dambulla;Anuradhapura;Polonnaruwa;Medawachchiya;Vavuniya;Trincomalee;Batticaloa;Mannar;Jaffna;Kilinochchi;Mullaitivu
1050-1069 ro_: Kandy;Ratnapura;Kegalle;Kalutara;Horana;Gampaha;Negombo;Colombo;Badulla;Monaragala;Wellawaya;Bibile;Ampara Oeste;Tissamaharama;Pottuvil;Balangoda;Hambantota;Matara;Akuressa;Galle;Nuwara Eliya;Mahiyangana;Kalmunai""")
# Vietnã: Quảng Bình de Champa até a campanha de 1069; Birmânia: o sul dos mons até Anawrahta tomar Thaton em maio de 1057
muda('vietna','1050-1068 cp: Ba Đồn;Đồng Hới')
muda('birm','1050-1056 mn_: Bago;Pathein;Maubin;Thanlyin;Yangon;Hinthada;Mottama;Mawlamyine;Ye;Thaton;Hpa-An\n1050-1056 x: Dawei;Myeik;Tanintharyi')
o=open('pontos70.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1050-1074 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos70.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos70.txt').read().splitlines(); open('pontos70.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

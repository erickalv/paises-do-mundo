"""Monta pontos69.txt: parte de quem mandava em cada cidade em 1100 (base1100.txt, tirado de ../bloco1100/pontos68.txt), troca a facção
nas que mudaram de mão em 1075-1099 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1075,1099
FORA=set()
base=[]
for l in open('base1100.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1100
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
    """'anos fac, anos fac' para todas as cidades da região que em 1100 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1100
# França: a Normandia de Guilherme I até setembro de 1087, de Roberto Curthose até 1096 e penhorada a Guilherme II desde então; o Maine normando até 1089, de Hugo V até 1092, de Elias até 1097 e de Guilherme II em 1098-1099
tudo('cem','rb_','1075-1086 nb_, 1087-1095 rb_, 1096-1099 nb_')
tudo('cem','me_','1075-1086 nb_, 1087-1089 rb_, 1090-1097 me_, 1098-1099 nb_')
# Gales: o noroeste normando de 1081 a 1094 (Roberto de Rhuddlan e Hugo de Chester), Gwynedd de Trahaearn antes; o sudoeste de Rhys ap Tewdwr até abril de 1093, tomado pelos normandos em 1093; Pembroke normanda desde 1093; Cardiff e Brecon desde 1093; Swansea desde c. 1100
muda('gales',"""1075-1080 go_, 1081-1093 i, 1094-1099 go_: Caernarfon;Beaumaris;Holyhead;Dolgellau;Harlech;Porthmadog;Conwy
1075-1080 go_, 1081-1099 i: Denbigh
1075-1077 go_, 1078-1099 i: Rhuddlan;Flint
1075-1092 dh_, 1093 i, 1094-1099 pm_: Tregaron;Aberystwyth;Cardigan
1075-1092 dh_, 1093-1099 i: Carmarthen;Llandovery;Llandeilo;Pembroke;Tenby;Haverfordwest
1075-1092 mg_, 1093-1099 i: Swansea;Cardiff
1075-1092 br_, 1093-1099 i: Brecon
1075-1092 pm_, 1093-1099 i: Rhayader""")
# Rus: Sviatoslav II em Kiev até dezembro de 1076, com Chernigov, a Volínia e Novgorod; Iziaslav I em 1077; Vsevolod I de outubro de 1078 a abril de 1093, com Chernigov, Smolensk e Pereiaslavl; Peremyshl e Terebovl dos Rostislavichi desde c. 1085; a Volínia de Davi Igorevich desde o conselho de Liubech (1097); Chernigov de Monômaco em 1093 e dos filhos de Sviatoslav desde julho de 1094
muda('les',"""1075-1076 vv_, 1077 vv_, 1078-1092 kv, 1093-1099 mo_: Poltava;Lubny;Myrhorod;Hadiach;Pereiaslav;Toropets;Zapadnaya Dvina;Nelidovo;Bely;Velizh;Krychaw;Mstsislaw;Safonovo;Dorogobuzh;Spas-Demensk;Vyazma;Roslavl;Yelnya;Smolensk;Krasny;Demidov
1075-1076 kv, 1077 vv_, 1078-1092 kv, 1093 mo_, 1094-1099 cg: Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Sevsk;Kursk;Rylsk;Putyvl;Starodub;Zhizdra;Kirov;Chernihiv;Trubchevsk;Mglin;Pochep;Karachev;Bryansk;Sumy;Serpeisk;Mosalsk;Meshchovsk
1075-1084 kv, 1085-1099 ha_: Tulchyn;Yampil;Kalnyk;Vinnytsia;Bratslav;Haisyn;Khmilnyk;Kamianets-Podilskyi;Zhvanets;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Mohyliv;Letychiv;Chortkiv;Ternopil;Sniatyn;Kolomyia;Berezhany;Lviv;Przemyśl
1075-1096 kv, 1097-1099 vo_: Lutsk;Kovel;Chełm;Volodymyr;Rivne;Ostroh;Zbarazh;Sokal;Belz""")
# Hungria: a Eslavônia da coroa croata até a ocupação de Ladislau I (1091); a Croácia do litoral independente até a batalha do monte Gvozd (1097)
muda('hung',"""1075-1090 cr_: Koprivnica;Križevci;Bjelovar;Virovitica;Daruvar;Pakrac
1075-1090 cr_, 1091-1099 h: Karlovac;Sisak;Petrinja;Kostajnica;Prijedor
1075-1096 cr_: Ogulin;Senj;Otočac;Bihać;Cazin;Udbina;Gospić;Gračac;Korenica;Lički Osik;Benkovac;Obrovac;Karin;Nin
1075-1082 bz: Užice;Kraljevo;Novi Pazar;Prijepolje
1075-1082 du_: Bileća;Metković;Nevesinje;Mostar""")
# Albânia: Durazzo e a costa dos normandos de Roberto Guiscardo (1081-1085); a costa de Vlorë já em 1081, Durazzo em fevereiro de 1082, perdidas entre 1083 e 1085
muda('alb',"""1081-1084 ap_: Vlorë;Fier
1082-1084 ap_: Durrës;Lushnjë
1082 ap_: Berat;Gjirokastër;Korçë;Elbasan""")
# Anatólia: bizantina de nome depois de Manziquerta (1071), com os turcomanos senhores do planalto; Niceia de Suleiman desde c. 1078 e de volta aos bizantinos em junho de 1097; a costa egeia de Çaka e de Tangripermes até 1097; Filareto em Maraş, Melitene, Edessa e na Cilícia até 1084-1086
muda('anat',"""1075-1077 bz, 1078-1096 ru, 1097-1099 bz: İznik;İzmit;Bursa;Eskişehir;Bolu;Kütahya
1075-1080 bz, 1081-1096 ck_, 1097-1099 bz: İzmir;Manisa;Tire;Aydın;Muğla
1075-1080 bz, 1081-1096 ru, 1097-1099 bz: Uşak;Simav
1075-1080 bz, 1081-1099 ru: Denizli;Isparta
1075-1077 bz, 1078-1099 ru: Akşehir;Konya;Karaman;Aksaray;Niğde;Ereğli;Ankara;Mut
1075-1080 tk_, 1081-1099 ru: Çankırı;Kastamonu
1075-1085 tk_, 1086-1099 dm_: Kayseri;Sivas;Tokat;Yozgat;Çorum;Amasya;Suşehri;Şebinkarahisar
1075-1080 bz, 1081-1099 dm_: Boyabat
1075-1086 fl_, 1087-1099 gm_: Malatya;Darende
1075-1086 fl_, 1087-1096 sj, 1097-1099 bz: Maraş
1075-1086 fl_, 1087-1097 sj, 1098-1099 atq: Elbistan;Göksun;Afşin
1075-1077 bz, 1078-1083 fl_, 1084-1086 ru, 1087-1097 sj, 1098-1099 atq: Antakya;İskenderun
1075-1083 fl_, 1084-1096 ru, 1097-1099 atq: Tarsus;Mersin;Adana
1075-1079 fl_, 1080-1099 cl: Pozantı;Kozan;Kadirli
1075-1081 fl_, 1082-1099 kg_: Kahta;Adıyaman
1075-1076 bz, 1077-1086 fl_, 1087-1093 sj, 1094-1097 th_, 1098-1099 ed_: Urfa
1075-1086 fl_, 1087-1097 sj, 1098-1099 ed_: Gaziantep;Birecik;Kilis;Siverek
1075-1084 mw_, 1085-1099 sj: Hasankeyf;Viranşehir;Bingöl;Mardin
1075-1084 mw_, 1085-1097 sj, 1098-1099 in_: Diyarbakır;Siirt
1075-1085 fl_, 1086-1099 cb_: Harput;Tunceli
1075-1084 mw_, 1085-1099 sj: Bitlis;Erciş;Muş;Van;Başkale;Cizre;Şırnak
1075-1099 sj: Ağrı;Iğdır
1075-1079 ge, 1080-1099 st_: Kars""")
# Cáucaso: Ganja dos xadádidas até 1075 (31/dez: seljúcida); Tashir
# Oriente: o Khorasan de Malik Shah até 1092, de Arslan Arghun até 1096 e de Sanjar desde 1097; Mosul dos uqáilidas até 1096
tudo('basra','lu','1075-1095 uq_, 1096-1099 lu')
muda('pers','1075-1089 sj: Alamut;Lambsar;Maymun-Diz\n1075-1091 sa_, 1092-1099 nz: Qaen;Birjand;Tabas;Gonabad;Kashmar')
# Iêmen: Sanaa e as terras altas sulaíidas até 1098; Áden dos zuraídas desde 1083
muda('iem','1075-1098 sy_: Sanaa;Manakhah;Dhamar;Rada\n1075-1088 sy_: Zabid;Hodeidah;Bayt al-Faqih;Mokha;Luhayyah\n1075-1082 sy_: Aden;Lahij;Ad Dali')
# Tunísia e Argélia: Sfax de Hammu ibn Malil até 1099-1100; Tlemcen dos magrauas até c. 1080 e Argel almorávida desde 1082
muda('tun','1075-1099 sf_: Sfax')
muda('saara','1075-1080 mz_, 1081-1099 av_: Tlemcen;Oran;Mostaganem;Arzew;Mascara;Saïda;Relizane;Frenda;Sebdou;Tiaret')
tudo('saara','av_','1075-1081 hd_, 1082-1099 av_')
muda('mar','1075-1077 ce_: Tétouan;Chefchaouen\n1075-1079 mz_, 1080-1099 av_: Nador Sul')
tudo('nepal','mk','1075-1096 mt0, 1097-1099 mk')   # Mithila antes de Nanyadeva
# Índia: o Doab dos gahadavalas desde c. 1089; antes, de senhores raxtracutas em Kannauj; a Varendra dos caivartas até c. 1082
muda('india',"""1075-1096 pl_: Muzaffarpur;Darbhanga;Motihari;Purnia
1075-1096 pl_: Mymensingh
1075-1081 kv_: Rajshahi;Dinajpur;Malda;Bogra;Pabna
1075-1088 kn_, 1089-1099 gv_: Etawah;Mainpuri;Etah;Fatehpur;Kanpur;Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Lakhimpur;Unnao;Balrampur;Nighasan;Farrukhabad;Faizabad;Sultanpur
1075-1088 ktr, 1089-1099 gv_: Allahabad;Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur;Sasaram;Chapra;Azamgarh;Basti;Gorakhpur;Pratapgarh""")
o=open('pontos69.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1075-1099 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos69.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos69.txt').read().splitlines(); open('pontos69.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

"""Monta pontos67.txt: parte de quem mandava em cada cidade em 1150 (base1150.txt, tirado de ../bloco1150/pontos66.txt), troca a facção
nas que mudaram de mão em 1125-1149 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1125,1149
FORA=set()
base=[]
for l in open('base1150.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1150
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
    """'anos fac, anos fac' para todas as cidades da região que em 1150 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1150
# França: a Normandia de Henrique I e de Estêvão, tomada por Geoffrey de Anjou de 1135 a 1144; o ducado da Aquitânia à parte até Leonor casar com Luís VII (julho de 1137)
muda('cem',"""1125-1134 nb_, 1135-1149 aj_: Alençon;Argentan
1125-1137 nb_, 1138-1149 aj_: Caen;Bayeux
1125-1140 nb_, 1141-1149 aj_: Lisieux;Falaise;Bernay
1125-1141 nb_, 1142-1149 aj_: Vire;Avranches;Coutances
1125-1142 nb_, 1143-1149 aj_: Saint-Lô;Carentan;Valognes;Cherbourg
1125-1143 nb_, 1144-1149 aj_: Louviers;Rouen;Montivilliers;Fécamp;Harfleur;Pont-Audemer;Neufchâtel-en-Bray;Gournay-en-Bray;Évreux;Gisors
1125-1144 nb_, 1145-1149 aj_: Dieppe
1125-1149 aj_: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe;Tours;Angers;Laval;Saumur;Cholet
1125-1136 aq_, 1137-1149 v: Poitiers;Guéret;Limoges;Périgueux;Saintes;Angoulême;Auch;Condom;Niort;Thouars;La Rochelle;Fontenay-le-Comte;Parthenay;Cognac;Tulle;Brive-la-Gaillarde;Bergerac;La Réole;Bordeaux;Bayonne;Dax;Mont-de-Marsan;Blaye;Libourne""")
# Gales: Gruffudd ap Cynan até 1137 e Owain depois; Ceredigion dos Clare até a batalha de Crug Mawr (outubro de 1136); Carmarthen normanda até 1146; Mold e o Tegeingl desde 1146; Powys de Maredudd até 1132 e de Madog depois
muda('gales',"""1125-1145 i, 1146-1149 go_: Rhuddlan;Flint
1125-1135 i, 1136-1149 go_: Tregaron;Aberystwyth
1125-1135 i, 1136-1149 dh_: Llandovery
1125-1145 i, 1146-1149 dh_: Carmarthen""")
# Rus: tudo de Mstislav de Kiev até abril de 1132 (menos Chernihiv e a Galícia), com Polotsk tomada em 1129; Polônia de Boleslau III até outubro de 1138, com a Pomerélia; Ladislau II em Cracóvia, na Silésia e em Sandomierz até 1146
muda('les',"""1125-1131 kv: Starokostiantyniv;Biała Podlaska;Białystok;Bielsk Podlaski;Brest;Kobryn;Tykocin;Zbarazh;Zviahel;Sarny;Ostroh;Rivne;Lutsk;Kovel;Chełm;Volodymyr;Sokal
1125-1131 kv: Poltava;Lubny;Myrhorod;Hadiach;Pereiaslav
1125-1131 kv: Toropets;Zapadnaya Dvina;Nelidovo;Bely;Velizh;Krychaw;Mstsislaw;Safonovo;Dorogobuzh;Spas-Demensk;Vyazma;Roslavl;Yelnya;Smolensk;Krasny;Demidov
1125-1131 kv: Babruysk;Mogilev;Shklow;Rahachow;Minsk;Barysaw;Talachyn;Bykhaw
1129-1131 kv: Usvyaty;Vitebsk;Orsha;Surazh;Lepel;Hlybokaye;Haradok;Polotsk;Verkhnyadzvinsk
1125-1137 b3: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola
1125-1137 b3, 1138-1149 b4: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łowicz;Rawa;Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Toruń;Brodnica;Grudziądz
1125-1137 b3, 1138-1145 ld_, 1146-1149 b4: Wrocław;Legnica;Głogów;Opole;Racibórz;Świdnica;Jelenia Góra;Cieszyn;Bytom;Gliwice;Nysa;Brzeg;Wałbrzych;Żagań
1125-1137 b3, 1138-1145 ld_, 1146-1149 b4: Częstochowa;Oświęcim;Nowy Sącz;Kraków;Bochnia;Wieliczka;Łęczyca
1125-1137 b3, 1138-1145 ld_, 1146-1149 hs: Sieradz;Piotrków;Lublin;Zamość;Rzeszów;Krosno;Tarnów;Siedlce;Radom;Sandomierz;Kielce;Łuków""")
tudo('les','gp','1125-1137 b3, 1138-1149 gp')
# Hungria e Bálcãs: Split, Trogir e Šibenik venezianas de 1125 a 1132; a Bósnia dos senhores locais até Béla II (1135-1137); o interior da Dóclea perdido para Desa em 1149
muda('hung',"""1125-1132 vz, 1133-1149 h: Split;Trogir;Šibenik
1125-1136 bs_, 1137-1149 h: Konjic;Zenica;Sarajevo;Foča;Srebrenica;Zvornik
1125-1148 du_, 1149 se: Podgorica;Nikšić;Trebinje""")
muda('alb','1125-1148 du_, 1149 se: Shkodër')
# Anatólia: os danismêndidas de Emir Ghazi e de Mehmed até 1142 (Ancara, Çankırı e Kastamonu desde 1127, Kastamonu e Çankırı bizantinas em 1135), depois Mesud; Elbistan de Mesud em 1144; Maraş franca até 1149; o condado de Edessa; a Cilícia de Leão I (planície de 1132 a 1136), bizantina desde 1137 e Thoros II desde 1145; Trebizonda de Gabras 1126-1139
muda('anat',"""1125-1126 ru, 1127-1142 dm_, 1143-1149 ru: Ankara
1125-1126 ru, 1127-1134 dm_, 1135 bz, 1136-1142 dm_, 1143-1149 ru: Çankırı;Kastamonu
1125-1143 dm_, 1144-1149 ru: Elbistan;Afşin;Göksun
1125-1148 ed_, 1149 ru: Maraş
1125-1141 dm_, 1142-1149 dk_: Kayseri
1125-1141 dm_, 1142-1149 ds_: Sivas;Tokat;Yozgat;Çorum;Amasya;Boyabat;Suşehri;Şebinkarahisar
1125-1141 dm_, 1142-1149 da_: Malatya;Darende
1125-1141 mk_, 1142-1149 dv_: Divriği
1125-1149 ed_: Kahta;Adıyaman;Gaziantep;Birecik;Kilis
1125-1143 ed_, 1144-1149 zh_: Urfa;Siverek
1125-1143 ar, 1144-1149 zh_: Viranşehir
1125-1131 atq, 1132-1136 cl, 1137-1149 bz: Tarsus;Mersin;Adana
1125-1136 cl, 1137-1144 bz, 1145-1149 cl: Pozantı;Kozan;Kadirli
1126-1139 gb_: Trabzon;Giresun;Rize
1125 ge, 1126-1149 sd_: Ani;Digor""")
# Azerbaijão: Eldiguz só desde 1136
tudo('cauc','ez','1125-1135 sj, 1136-1149 ez'); tudo('pers','ez','1125-1135 sj, 1136-1149 ez')
muda('cauc','1125-1135 sj, 1136-1149 am_: Tabriz;Sarab'); muda('pers','1125-1135 sj, 1136-1149 am_: Tabriz')
# Pérsia: Fars dos atabeis seljúcidas até os salgúridas (1148)
tudo('pers','sg_','1125-1147 sj, 1148-1149 sg_')
# Iraque: Mosul e Sinjar de al-Bursuqi e do filho até 1127, de Zengi desde então
# Transoxiana e Afeganistão: o Chu e o Talas dos caracânidas do leste até Yelü Dashi (c. 1134); Bamiyan gaznévida até 1145; Ghazni de Sayf al-Din Suri no inverno de 1148-1149
BAM='1125-1144 gz, 1145-1149 gh: Bamiyan;Waras'; GH8='1148 gh: Ghazni;Sharana'
muda('afeg',BAM+'\n'+GH8)
muda('tra',"""1125-1133 ko: Taraz;Naryn;Talas;Toktogul;Suzak;Almaty;Shu;Karakol;Balykchy;Bishkek;Tokmok;Balkhash
"""+BAM+'\n'+GH8)
# Índia: o Malwa dos paramaras até Jayasimha Siddharaja (1136) e de novo de 1144 a 1149; os palas no norte de Bengala e no Bihar oriental; os varmans em Vikrampur; Vengi sob os Chalukyas até 1126 e depois dos Chodas de Velanati
muda('india',"""1125-1135 pm, 1136-1143 sk_, 1144-1149 pm: Indore;Ujjain;Dhar;Ratlam;Guna;Mandsaur;Rajgarh;Vidisha
1125-1149 pl_: Bhagalpur;Deoghar;Rajshahi;Dinajpur;Malda;Bogra;Pabna
1125-1149 vr_: Dhaka;Faridpur
1125-1129 pl_, 1130-1149 sn_: Murshidabad;Birbhum;Krishnanagar;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta;Khulna;Jessore""")
tudo('india','ve_','1125-1131 vw_, 1132-1149 ve_')
# Ceilão: Vikramabahu I em Polonnaruwa até 1132, os primos no sudoeste e em Rohana
# Iêmen: Ibb e Taizz da rainha Arwa até 1138
muda('iem','1125-1137 sy_, 1138-1149 zr_: Taizz;Ibb')
# Magrebe: os almorávidas até Tremecém e Orã (1145), Fez e Argel; Túnis governada pelos hamádidas de 1128 a 1148; os ziridas em Mahdia até junho de 1148; Djerba siciliana desde 1135 e Trípoli desde junho de 1146
tudo('saara','al_','1125-1144 av_, 1145-1149 al_')
muda('saara','1125-1144 av_, 1145-1149 hd_: Algiers;Blida;Boufarik;Miliana;Médéa')
muda('tun',"""1125-1127 kb_, 1128-1148 hd_, 1149 kb_: Tunis;Nabeul;Zaghouan
1125-1147 zi_, 1148-1149 si: Sousse;Sfax;Mahdia
1125-1147 gj_, 1148-1149 si: Gabès
1125-1134 zi_, 1135-1149 si: Houmt Souk""")
muda('fezzan','1125-1145 mt_, 1146-1149 si: Tripoli;Misrata')
muda('mar',"""1125-1138 av_, 1139-1149 al_: Al Hoceima Sul
1125-1141 av_, 1142-1149 al_: Taza;Guercif;Midelt;Khenifra;Azrou;Kasba Tadla;Beni Mellal
1125-1140 av_, 1141-1149 al_: Agadir;Tiznit;Taroudant;Tafraout;Guelmim;Tata;Sidi Ifni;Azilal
1125-1144 av_, 1145-1149 al_: Nador Sul;Rissani;Errachidia;Erfoud;Zagora
1125-1145 av_, 1146-1149 al_: Fès;Sefrou;Meknès;Salé;Rabat;Tétouan;Ksar el-Kebir;Chefchaouen;Ouezzane"""); tudo('mar','al_','1125-1146 av_, 1147-1149 al_')
linha('mar','MA','al_ 1125-1149: Tinmel@30.985,-8.228')
o=open('pontos67.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1125-1149 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos67.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos67.txt').read().splitlines(); open('pontos67.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

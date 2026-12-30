"""Monta pontos71.txt: parte de quem mandava em cada cidade em 1050 (base1050.txt, tirado de ../bloco1050/pontos70.txt), troca a facção
nas que mudaram de mão em 1025-1049 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1025,1049
FORA={'badk','afeg'}   # já copiadas para 'tra' no bloco 1050-1074
base=[]
for l in open('base1050.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1050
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
    """'anos fac, anos fac' para todas as cidades da região que em 1050 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1050
# França: Tours do conde de Blois até Godofredo Martel a tomar (agosto de 1044); Saumur angevina desde 1026; Saintes cedida pelo duque Guilherme VI a Godofredo Martel (libertado por volta de 1036)
muda('cem',"""1025-1043 v, 1044-1049 aj_: Tours
1025 v, 1026-1049 aj_: Saumur
1025-1035 aq_, 1036-1049 aj_: Saintes""")
# Gales: Rhydderch ab Iestyn dominou o sul e Powys até 1033; Gruffydd ap Llywelyn em Gwynedd e Powys desde 1039
muda('gales','1025-1032 dh_, 1033-1049 go_: Rhayader;Welshpool;Machynlleth;Llanidloes;Montgomery')
# Rus: Mstislav em Chernigov e na margem esquerda do Dniepre desde a batalha de Listven (1024) até morrer (c. 1036); as cidades de Cherven polonesas de 1018 a 1031
muda('les',"""1025-1035 cg, 1036-1049 kv: Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Sevsk;Kursk;Rylsk;Putyvl;Starodub;Zhizdra;Kirov;Chernihiv;Trubchevsk;Mglin;Pochep;Karachev;Bryansk;Sumy;Serpeisk;Mosalsk;Meshchovsk;Poltava;Lubny;Myrhorod;Hadiach;Pereiaslav
1025-1030 b3, 1031-1049 kv: Chełm;Belz;Sokal;Przemyśl
1025-1037 b3, 1038-1046 mc_, 1047-1049 b3: Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Siedlce;Rawa""")
# Estônia: Yaroslav funda Yuryev (Tartu) em 1030
muda('liv','1025-1029 es_, 1030-1049 kv: Tartu')
# Bálcãs: a Dóclea sob Bizâncio até a revolta de Estêvão Vojislav (c. 1040); a revolta búlgara de Pedro Delyan no fim de 1040
muda('hung',"""1025-1039 bz, 1040-1049 du_: Bileća;Metković;Nevesinje;Mostar;Trebinje;Nikšić;Podgorica;Kotor;Risan;Herceg Novi;Budva
1040 pd_: Belgrado;Zemun;Smederevo;Požarevac;Niš;Pirot;Vranje;Prizren;Kragujevac;Kruševac;Pristina;Kosovska Mitrovica;Zaječar;Negotin""")
muda('alb',"""1025-1039 bz, 1040-1049 du_: Shkodër;Lezhë
1040 pd_: Durrës;Ohrid;Struga;Tetovo;Debar;Pogradec;Elbasan;Tirana;Krujë;Librazhd;Peshkopi;Kukës""")
# Bulgária e Macedônia: a revolta de Pedro Delyan (fim de 1040) teve centro em Belgrado e Skopje
linha('bulg','MK','bz 1025-1039 1041-1049, pd_ 1040: Skopje@42.0,21.43;Kumanovo@42.13,21.71;Štip@41.74,22.2;Veles@41.71,21.78;Prilep@41.35,21.55;Bitola@41.03,21.33')
linha('bulg','MK','bz 1025-1049: Strumica@41.44,22.64;Gevgelija@41.14,22.5;Berovo@41.71,22.86')
linha('bulg','XK','bz 1025-1039 1041-1049, pd_ 1040: Pristina@42.66,21.17;Gjilan@42.46,21.47;Prizren@42.21,20.74;Kosovska Mitrovica@42.89,20.87')
linha('bulg','BG',"""bz 1025-1049: Sofia@42.7,23.32;Pernik@42.6,23.03;Kyustendil@42.28,22.69;Blagoevgrad@42.02,23.1;Dupnitsa@42.27,23.12;Botevgrad@42.9,23.79;Vratsa@43.2,23.55;Montana@43.41,23.22
bz 1025-1049: Vidin@43.99,22.87;Belogradchik@43.63,22.68;Lom@43.83,23.24;Kozloduy@43.78,23.73
bz 1025-1049: Sandanski@41.57,23.28;Melnik@41.52,23.39;Petrich@41.4,23.21;Razlog@41.89,23.47;Gotse Delchev@41.57,23.73
bz 1025-1049: Pleven@43.41,24.62;Lovech@43.13,24.72;Veliko Tarnovo@43.08,25.63;Ruse@43.85,25.96;Pliska@43.38,27.12;Preslav@43.16,26.81;Varna@43.2,27.91;Silistra@44.12,27.26;Dobrich@43.57,27.83;Gabrovo@42.87,25.32
bz 1025-1049: Plovdiv@42.15,24.75;Pazardzhik@42.19,24.33;Stara Zagora@42.42,25.63;Burgas@42.5,27.47;Sliven@42.68,26.32;Smolyan@41.58,24.7;Kardzhali@41.64,25.37;Karlovo@42.64,24.81;Velingrad@42.03,23.99""")
linha('bulg','GR',"""bz 1025-1049: Edessa@40.8,22.05;Veria@40.52,22.2;Servia@40.18,22.0;Kozani Leste@40.3,21.79;Grevena@40.08,21.43;Katerini@40.27,22.5
bz 1025-1049: Kastoria@40.52,21.26;Florina@40.78,21.41;Aridaia@40.97,22.06;Konitsa@40.05,20.75
bz 1025-1049: Ioannina@39.66,20.85;Arta@39.16,20.99;Preveza Leste@38.97,20.76;Agrinio@38.62,21.41;Metsovo@39.77,21.18;Igoumenitsa@39.5,20.27
bz 1025-1049: Larissa@39.64,22.42;Trikala@39.55,21.77;Elassona@39.89,22.19;Karditsa@39.36,21.92;Farsala@39.29,22.38;Volos@39.37,22.94;Domokos@39.13,22.3
bz 1025-1049: Lamia@38.9,22.43;Tebas@38.32,23.32;Atenas@37.98,23.73;Livadeia@38.43,22.87;Salônica@40.64,22.94;Kilkis@40.99,22.87;Serres@41.09,23.55;Drama@41.15,24.15;Kavala@40.94,24.41;Poligiros@40.38,23.44;Xanthi@41.14,24.89;Patras@38.24,21.74;Corinto@37.94,22.93""")
# Anatólia: Ani dos bagrátidas até 1045; Edessa numáirida até Jorge Maniaces a tomar (outubro de 1031)
muda('anat',"""1025-1044 arm_, 1045-1049 bz: Ani;Digor;Iğdır
1025-1030 nu_, 1031-1049 bz: Urfa""")
linha('cauc','AM','arm_ 1025-1044, bz 1045-1049: Gyumri@40.79,43.85;Talin@40.39,43.88')
muda('cauc',"""1025-1049 rw_: Lankaran
1025-1041 tr_, 1042-1049 sj: Zanjan""")
# Pérsia: o Jibal de Majd al-Dawla até Mahmud de Gázni o prender (maio de 1029), gaznévida até c. 1037, dos kakuyidas até Ibrahim Inal e Tughril (1042); Khorasan gaznévida até Dandanaqan (maio de 1040), com Nishapur seljúcida em 1038; Fars, Cuzistão e Kerman de Abu Kalijar; Gorgan e o Tabaristão dos ziáridas
muda('pers',"""1025-1028 ry_, 1029-1037 gz, 1038-1041 kk_, 1042-1049 sj: Qazvin;Tehran;Qom;Arak;Saveh
1025-1046 kk_, 1047-1049 sj: Hamadan;Khorramabad
1025-1041 tr_, 1042-1049 sj: Zanjan
1025-1041 gl, 1042-1049 sj: Alamut;Lambsar;Maymun-Diz
1025-1043 fk_, 1044-1049 bu_: Yasuj;Lar;Shiraz;Kazerun;Bushehr;Fasa;Abadeh;Neyriz;Behbahan;Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful
1025-1027 qw_, 1028-1043 fk_, 1044-1047 bu_, 1048-1049 ks_: Jiroft;Kahnuj;Kerman;Bam;Sirjan;Rafsanjan;Baft
1025-1040 zy_, 1041-1049 sa_: Shahrud;Gorgan;Gonbad
1025-1040 zy_, 1041-1049 bv_: Sari;Amol;Babol;Nowshahr
1025-1028 ry_, 1029-1039 gz, 1040-1049 sa_: Semnan;Damghan
1025-1037 gz, 1038 sa_, 1039 gz, 1040-1049 sa_: Quchan;Bojnurd;Mashhad;Nishapur;Sabzevar;Torbat;Qaen;Birjand;Tabas;Gonabad;Kashmar
1025-1028 gz: Nehbandan;Zabol""")
# Transoxiana, Corásmia e Khorasan: Ali-Tigin em Bukhara e Samarcanda até 1034, os filhos até Böritigin (c. 1040); o canato parte-se em dois em 1041-1042; Merv seljúcida desde 1037; a Corásmia de Altuntash e dos filhos até 1041, de Shah Malik até 1042
muda('tra',"""1025-1041 kc_, 1042-1049 kk: Tashkent;Chirchiq;Shymkent;Sayram;Angren;Andijan;Osh;Namangan;Kokand;Khujand;Fergana;Isfara;Batken;Jalal-Abad
1025-1041 kc_, 1042-1049 ko: Taraz;Naryn;Talas;Toktogul;Suzak;Almaty;Shu;Karakol;Balykchy;Bishkek;Tokmok;Balkhash
1025-1036 gz, 1037-1049 sa_: Merv;Serhetabad;Murghab;Ashgabat;Sarakhs
1025-1037 gz, 1038 sa_, 1039 gz, 1040-1049 sa_: Quchan;Mashhad
1025-1039 gz, 1040-1049 sa_: Kerki;Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Taloqan;Kunduz;Khost wa Fereng;Baghlan;Hisar;Bokhtar;Kulob;Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy;Termez Leste
1025-1028 gz: Farah;Delaram;Zaranj""")
# Iêmen: os sulaíidas nascem no monte Haraz em 1047
muda('iem','1025-1046 x: Manakhah')
# Índia: os Pratiharas em Kannauj até c. 1036; Benares dos Pala em 1026 (inscrição de Sarnath) e de Gangeyadeva em 1034; os Chandra na Bengala oriental; Multan gaznévida desde 1010 e outra vez ismaelita desde 1041; Mansura dos habáridas até Mahmud a tomar (1026)
muda('india',"""1025-1036 gp_: Etawah;Mainpuri;Etah;Fatehpur;Kanpur;Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Lakhimpur;Unnao;Balrampur;Nighasan;Farrukhabad;Faizabad;Sultanpur;Allahabad;Pratapgarh;Bijnor;Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur
1025-1033 pl_, 1034-1049 ktr: Benares;Jaunpur;Ghazipur;Azamgarh;Sasaram;Chapra;Gorakhpur
1025-1049 ca_: Dhaka;Faridpur;Comilla;Sylhet;Barisal;Noakhali
1025-1040 gz, 1041-1049 mu_: Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan
1025 hb_, 1026-1049 so: Sukkur;Thatta;Badin;Hyderabad do Sind;Mirpur Khas;Sehwan;Sanghar;Khipro""")
# Ceilão: a ilha inteira dos Chola de 1017 a c. 1029; depois os príncipes de Rohana (Kassapa VI)
tudo('ceilao','ro_','1025-1028 co_, 1029-1049 ro_')
# Birmânia: antes de Anawrahta (1044) Pagan ia só de c. 19,7 a 22,5 graus norte, ao longo do Irauádi
muda('birm','1025-1043 x: Yamethin;Toungoo;Pyinmana;Nyaunglebin;Pyay;Thayetmyo;Gangaw')
o=open('pontos71.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1025-1049 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos71.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos71.txt').read().splitlines(); open('pontos71.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

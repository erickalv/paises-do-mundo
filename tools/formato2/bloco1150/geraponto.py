"""Monta pontos66.txt: parte de quem mandava em cada cidade em 1175 (base1175.txt, tirado de ../bloco1175/pontos65.txt), troca a facção
nas que mudaram de mão em 1150-1174 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1150,1174
FORA=set()
base=[]
for l in open('base1175.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1175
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
    """'anos fac, anos fac' para todas as cidades da região que em 1175 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1175
# França: a Aquitânia do rei Luís VII até o divórcio de Leonor (março de 1152); Gisors e o Vexin normando com o rei de 1151 a novembro de 1160; Amiens e o Vermandois só de Flandres com a morte de Raul II (1167)
muda('cem',"""1150-1151 v, 1152-1174 e: Poitiers;Guéret;Limoges;Périgueux;Saintes;Angoulême;Auch;Condom;Niort;Thouars;La Rochelle;Fontenay-le-Comte;Parthenay;Cognac;Tulle;Brive-la-Gaillarde;Bergerac;La Réole;Bordeaux;Bayonne;Dax;Mont-de-Marsan;Blaye;Libourne
1150 e, 1151-1159 v, 1160-1174 e: Gisors
1150-1166 v, 1167-1174 fl: Amiens;Montdidier;Roye;Doullens;Saint-Quentin;Péronne""")
# Gales: Owain Gwynedd até novembro de 1170, com Tegeingl perdida de 1157 a 1167; os filhos até Dafydd tomar tudo (1174). Powys inteira de Madog até 1160. Ceredigion de Gwynedd até 1153, de Deheubarth, dos Clare (1158-1164) e de Rhys
muda('gales',"""1150-1169 go_, 1170-1173 gx_, 1174 gd_: Caernarfon;Beaumaris;Holyhead;Dolgellau;Harlech;Porthmadog;Conwy
1150-1156 go_, 1157-1166 i, 1167-1169 go_, 1170-1173 gx_, 1174 gd_: Rhuddlan;Flint;Denbigh
1150-1159 pm_, 1160-1174 pw_: Welshpool;Machynlleth;Llanidloes
1150-1159 pm_, 1160-1174 pf_: Bala;Corwen
1150-1152 go_, 1153-1157 dh_, 1158-1163 i, 1164-1174 dh_: Aberystwyth;Tregaron
1150-1164 i, 1165-1174 dh_: Cardigan
1150-1157 dh_, 1158-1161 i, 1162-1174 dh_: Llandovery
1150-1157 dh_, 1158-1174 i: Carmarthen""")
# Polônia: Boleslau IV em Cracóvia e na Mazóvia até janeiro de 1173; Henrique em Sandomierz até outubro de 1166; Turov com quem tinha Kiev até Yuri Yaroslavich (1157)
# Silésia: com Boleslau IV até ele a devolver aos filhos de Ladislau, o Exilado (1163)
linha('les','PL',"""b4 1150-1162: Wrocław;Legnica;Głogów;Opole;Racibórz;Świdnica;Jelenia Góra;Cieszyn;Bytom;Gliwice;Nysa;Brzeg;Wałbrzych;Żagań""")
muda('les',"""1150-1172 b4, 1173-1174 mz: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łęczyca;Łowicz;Rawa;Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Toruń;Brodnica;Grudziądz
1150-1172 b4, 1173-1174 kr: Częstochowa;Oświęcim;Nowy Sącz;Kraków;Bochnia;Wieliczka
1150-1165 hs, 1166-1172 b4, 1173-1174 kp: Sieradz;Piotrków;Lublin;Zamość;Rzeszów;Krosno;Tarnów;Siedlce;Radom;Sandomierz;Kielce;Łuków
1150-1156 kv, 1157-1174 tu: Gomel;Olevsk;Slutsk;Mazyr;Pinsk""")
# Hungria e Bálcãs: Dalmácia, Croácia do sul e Bósnia húngaras até a campanha bizantina de 1165 (Šibenik de novo em 1166); a Sírmia cedida em 1164, disputada em 1166, bizantina desde 1167; Zadar veneziana, menos em 1164; Borić na Bósnia 1154-1163; Desa no interior da Dóclea até 1162
muda('hung',"""1150-1164 h, 1165-1174 bz: Knin;Vrlika;Drniš;Skradin;Klis;Split;Trogir;Sinj;Trilj;Omiš Leste;Makarska;Imotski;Vrgorac;Doboj;Tuzla;Srebrenica;Zvornik;Duvno;Jajce;Banja Luka;Livno;Glamoč;Bosansko Grahovo;Foča
1150-1164 h, 1165 bz, 1166 h, 1167-1174 bz: Šibenik
1150-1163 h, 1164-1165 bz, 1166 h, 1167-1174 bz: Sremska Mitrovica;Novi Sad;Šabac
1150-1163 h, 1164-1174 bz: Zemun
1150-1163 vz, 1164 h, 1165-1174 vz: Zadar
1150-1153 h, 1154-1163 bo, 1164 h, 1165-1174 bz: Konjic;Zenica;Sarajevo
1150-1161 se, 1162-1174 du_: Podgorica;Nikšić""")
muda('alb','1150-1161 se, 1162-1174 du_: Shkodër')
# Anatólia: danismêndidas de Sivas até 1174 e de Kayseri até 1169; Adana de Thoros II de 1151 a 1158 e de novo de 1162; Urfa de Nur ad-Din até 1174; Aintab bizantina em 1150, de Rum até 1155; Birecik bizantina em 1150; Ani georgiana em 1161-1163 e em 1174
muda('anat',"""1150-1173 ds_, 1174 ru: Sivas;Tokat;Yozgat;Çorum;Amasya;Boyabat;Suşehri;Şebinkarahisar
1150-1168 dk_, 1169-1174 ru: Kayseri
1150 bz, 1151-1157 cl, 1158-1161 bz, 1162-1174 cl: Adana
1150-1151 bz, 1152-1157 cl, 1158-1174 bz: Tarsus;Mersin
1150-1173 zh_, 1174 mo_: Urfa;Viranşehir;Siverek
1150 bz, 1151-1154 ru, 1155-1174 zh_: Gaziantep
1150 bz, 1151-1174 zh_: Birecik
1150-1160 sd_, 1161-1163 ge, 1164-1173 sd_, 1174 ge: Ani;Digor""")
# Tabriz dos ahmadilis até 1174-1175
muda('cauc','1150-1174 am_: Tabriz;Sarab'); muda('pers','1150-1174 am_: Tabriz')
# Iraque: o califa só se livra dos seljúcidas quando Mas'ud morre (outubro de 1152); Sinjar à parte desde 1171
muda('basra',"""1150-1151 sj, 1152-1174 ab: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Nasiriyah;Shatrah;Al-Rumaila;Al-Majar;Kut;Ad Diwaniyah;Najaf;Karbala;Hillah;Ali al-Gharbi;Amarah;Samawah;Al-Rumaitha;Baghdad;Badra;Samarra;Tikrit;Khanaqin;Ana
1150-1170 lu, 1171-1174 zs_: Sinjar""")
# Khorasan: Sanjar até os oguzes o prenderem (primavera de 1153), solto em 1156 e morto em 1157; Mahmud Khan até 1162; Muayyid Ai-Aba em Nishapur e Damghan; Il-Arslan em Gorgan e Nasa desde 1165 e em Quchan desde 1167; Shumla no Cuzistão desde 1153; o Luristão dos khurshídidas só depois
NIS="""1150-1152 sa_, 1153-1161 mh_, 1162-1174 ni_: Mashhad"""
muda('pers',"""1150-1152 sa_, 1153-1161 mh_, 1162-1174 ni_: Mashhad;Nishapur;Sabzevar;Torbat
1150-1156 sa_, 1157-1160 sj, 1161-1174 ni_: Semnan;Damghan;Shahrud
1150-1152 sa_, 1153-1164 ai_, 1165-1174 kw: Gorgan;Gonbad
1150-1152 sa_, 1153-1161 mh_, 1162-1166 ni_, 1167-1174 kw: Quchan;Bojnurd
1150-1152 sj, 1153-1174 sh_: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful
1150-1173 sj, 1174 lk: Khorramabad""")
# Transoxiana, Balkh e Afeganistão: Balkh dos oguzes (1153), de Mahmud Khan (1157), de Khwarazm (1162) e dos Kara Khitai (1165); Herat dos emires turcos até 1175; Ghazni gaznévida até os oguzes (1161-1173); Kandahar ghúrida desde c. 1157; o Tokharistão dos ghúridas de Bamiyan desde 1163
BLK_='1150-1152 sa_, 1153-1156 og_, 1157-1161 mh_, 1162-1164 kw, 1165-1174 bk_: '; TOK='1150-1152 sa_, 1153-1162 og_, 1163-1174 gh: Taloqan;Kunduz;Khost wa Fereng;Baghlan;Hisar;Bokhtar;Kulob'
HER='1150-1152 sa_, 1153-1174 he_: Herat;Qala-i-Naw;Shindand;Obeh;Kushk'; GHZ='1150-1160 gz, 1161-1172 og_, 1173-1174 gh: Kabul;Ghazni;Gardez;Charikar;Sharana;Qalat;Panjshir'; ORI='1150-1172 gz, 1173-1174 gh: Jalalabad;Khost;Mehtar Lam;Asadabad Sul'; KND='1150-1156 gz, 1157-1174 gh: Kandahar;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi'
muda('afeg','\n'.join((HER,GHZ,ORI,KND,'1150-1152 sa_, 1153-1174 og_: Bala Murghab')))
muda('badk',BLK_+'Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy\n'+TOK+'\n1150-1152 sa_, 1153-1174 kk: Termez Leste')
muda('tra',BLK_+'Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy;Kerki\n'+TOK+'\n'+'\n'.join((HER,GHZ,ORI,KND))+"""
1150-1152 sa_, 1153-1174 og_: Bala Murghab;Serhetabad;Murghab;Sarakhs
1150-1152 sa_, 1153-1155 og_, 1156 sa_, 1157-1174 og_: Merv
1150-1152 sa_, 1153-1174 kk: Termez Leste
1150-1152 sa_, 1153-1161 mh_, 1162-1174 ni_: Mashhad
1150-1152 sa_, 1153-1164 mh_, 1165-1174 kw: Ashgabat
1150-1152 sa_, 1153-1161 mh_, 1162-1166 ni_, 1167-1174 kw: Quchan""")
# Índia do norte: Délhi dos tomaras até c. 1152; Bihar oriental dos palas até c. 1162; o Malwa dos solankis até Vindhyavarman (c. 1175), com os paramaras só em Bhopal
muda('india',"""1150-1151 tm, 1152-1174 cm_: Delhi;Gurgaon;Bulandshahr;Palwal;Aligarh;Rewari;Rohtak;Jhajjar;Meerut;Panipat;Karnal;Hansi;Hisar;Sirsa;Fatehabad;Saharanpur;Muzaffarnagar;Patiala;Ambala;Kaithal;Thanesar;Nabha;Jind;Jagadhri;Ludhiana;Ferozepur;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Fazilka
1150-1161 pl_, 1162-1174 gv_: Gaya;Patna
1150-1161 pl_, 1162-1174 sn_: Bhagalpur;Deoghar
1150-1174 sk_: Indore;Ujjain;Dhar;Ratlam;Guna;Mandsaur;Rajgarh;Vidisha""")
# Multan ismaelita e independente dos gaznévidas de 1030 até Muizz al-Din (1175); o Indo médio dos gaznévidas
muda('india','''1150-1174 mu_: Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan
1150-1174 gz: Dera Ismail Khan;Bhakkar''')
# Decão: os Chalukyas de Kalyani até Bijjala tomar a capital (1157); os Kakatiyas vassalos ficam com o nome próprio
tudo('india','kl_','1150-1156 wc_, 1157-1174 kl_')
muda('india','1150-1156 wc_, 1157-1174 kka: Nandyal;Gooty;Anantapur;Kurnool')
# Ceilão: Parakramabahu no sudoeste até tomar Polonnaruwa (1153); Rohana só submetida por volta de 1160
muda('ceilao',"""1150-1152 dk_, 1153-1174 pn_: Kurunegala;Colombo;Gampaha;Negombo;Chilaw;Puttalam;Kalutara;Horana;Kegalle;Ratnapura;Kandy
1150-1159 ro_, 1160-1174 pn_: Badulla;Monaragala;Wellawaya;Bibile;Tissamaharama;Hambantota;Matara;Akuressa;Galle;Balangoda;Pottuvil;Ampara Oeste""")
# Iêmen: hamdânidas em Sanaa, najáhidas em Zabid até 1158, mahdidas até 1174, zuráyidas em Áden: Turan-Shah tomou tudo em 1174
muda('iem',"""1150-1173 hm_, 1174 ay_: Sanaa;Manakhah;Dhamar;Rada
1150-1158 nj_, 1159-1173 md_, 1174 ay_: Zabid;Hodeidah;Bayt al-Faqih;Luhayyah;Mokha
1150-1173 zr_, 1174 ay_: Aden;Lahij;Ad Dali;Taizz;Ibb""")
# Magrebe: hamádidas em Béjaïa até 1152; Annaba dos sicilianos de 1153 a 1159; os banu khurasan em Túnis e os banu al-rand em Gafsa até os almóadas (1159-1160); a costa siciliana de Sousse a Trípoli; Sfax em revolta desde 1156 e Trípoli desde 1158; Qaraqush em Trípoli em 1174
muda('saara',"""1150-1151 hd_, 1152-1174 al_: Algiers;Constantine;Biskra;Tébessa;Boghar;Theniet El Had;Ksar El Boukhari;Skikda;Guelma;El Milia;Batna;Khenchela;M'Sila;Barika;El Kala;Aïn Beïda;Médéa;Miliana;Blida;Boufarik;Sétif;Mila;Collo;Béjaïa;Jijel
1150-1151 hd_, 1152 al_, 1153-1159 si, 1160-1174 al_: Annaba""")
muda('tun',"""1150-1158 kb_, 1159-1174 al_: Tunis;Nabeul;Zaghouan
1150-1158 sr_, 1159-1174 al_: Bizerte;Béja;El Kef
1150-1159 sr_, 1160-1174 al_: Kairouan;Sbeïtla;Kasserine;Sidi Bouzid
1150-1158 si, 1159-1174 al_: Sousse
1150-1155 si, 1156-1158 sr_, 1159-1174 al_: Sfax
1150-1158 rd_, 1159-1174 al_: Gafsa;Tozeur;Kebili
1150-1157 si, 1158-1159 sr_, 1160-1174 al_: Gabès
1150-1159 sr_, 1160-1174 al_: Médenine;Tataouine""")
linha('tun','TN','si 1150-1159, al_ 1160-1174: Mahdia@35.505,11.062')
linha('tun','TN','si 1150-1157, sr_ 1158-1159, al_ 1160-1174: Houmt Souk@33.87,10.86')
muda('fezzan',"""1150-1157 si, 1158-1159 mt_, 1160-1173 al_, 1174 qq_: Tripoli;Misrata
1150-1173 o, 1174 qq_: Gharyan;Bani Walid;Ghadamis""")
o=open('pontos66.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1150-1174 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos66.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos66.txt').read().splitlines(); open('pontos66.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

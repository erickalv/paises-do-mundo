"""Monta pontos60.txt: parte de quem mandava em cada cidade em 1325 (base1325.txt, tirado de ../bloco1325/pontos59.txt), troca a facção
nas que mudaram de mão em 1300-1324 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1300,1324
FORA=set()
base=[]
for l in open('base1325.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1325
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
    """'anos fac, anos fac' para todas as cidades da região que em 1325 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1325
# França: Guiena devolvida em maio de 1303, Agenais e La Réole tomados em 1324; Lille, Douai e Orchies francesas desde 1304
# Polônia: Venceslau II e III até agosto de 1306; os duques de Głogów na Grande Polônia de 1306 a 1313; a Pomerélia de Łokietek até a Ordem a tomar em novembro de 1308
muda('les',"""1300-1307 p: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola
1306-1313 gl: Poznań;Gniezno;Kalisz;Konin;Kościan;Leszno;Międzyrzecz
1300-1306 pk_: Polotsk;Verkhnyadzvinsk;Lepel;Hlybokaye;Haradok
1300-1319 vt: Vitebsk;Orsha;Surazh;Usvyaty
1300-1315 gv: Brest;Kobryn;Pinsk;Biała Podlaska;Bielsk Podlaski;Tykocin;Białystok
1300-1319 tu: Mazyr;Slutsk;Gomel;Olevsk
1300-1319 mk: Minsk;Barysaw;Mogilev;Shklow;Rahachow;Bykhaw;Babruysk;Talachyn
1300-1319 sm: Pustoshka;Nevel;Sebezh""")
# Hungria: Máté Csák no noroeste até março de 1321; Ladislau Kán na Transilvânia até 1315; Dragutin e Vladislau II na Mačva, em Belgrado, Braničevo e na Usora; Šubić na Croácia e na Bósnia; Zadar rebelada contra Veneza em 1311-1312
muda('hung',"""1301-1320 mc: Trnava;Trenčín;Topoľčany;Nitra;Levice;Hlohovec;Nové Zámky;Nitra Sul;Želiezovce;Banská Bystrica;Zvolen;Krupina;Komárno;Visegrád
1300-1321 su: Knin;Drniš;Vrlika;Sinj;Trilj;Klis;Skradin;Šibenik;Trogir;Split;Nin;Benkovac;Obrovac;Karin;Imotski
1311-1312 su: Zadar
1300-1315 dr: Belgrado;Šabac;Smederevo;Lazarevac;Kragujevac;Požarevac;Valjevo;Užice
1300-1315 dr: Tuzla;Doboj;Srebrenica;Zvornik
1300-1321 su: Jajce;Banja Luka;Zenica;Sarajevo;Foča;Livno;Glamoč;Bosansko Grahovo;Duvno;Konjic;Makarska;Omiš Leste;Vrgorac""")
muda('tran',"""1301-1314 kn: Cluj;Dej;Bistrița;Târgu Mureș;Brașov;Sibiu;Făgăraș;Alba Iulia;Deva;Hațeg;Abrud;Miercurea Ciuc;Gheorgheni;Sfântu Gheorghe
1301-1320 mc: Banská Bystrica;Zvolen;Martin;Žilina;Trenčín;Nitra;Levice;Krupina;Prievidza;Brezno Oeste;Ružomberok;Liptovský Mikuláš""")
# Albânia: Durazzo sérvia de 1296 a 1303, dos Anjou depois
muda('alb','1300-1303 se: Durrës')
# Anatólia: seljúcidas de Rum sob os ilcãs até c. 1308; Karaman em Konya depois; Éfeso e Tire de Sasa em 1304 e de Aydın em 1308; Esmirna em 1317; Manisa em 1313; Karesi c. 1304; Candar em Kastamonu em 1309 e em Sinop em 1322; Antália dos Hamid e Teke em 1321
muda('anat',"""1300-1307 ru: Konya;Aksaray;Niğde;Ereğli
1300-1307 bz, 1308-1316 bz: İzmir
1300-1307 bz: Tire;Aydın
1300-1312 bz: Manisa
1300-1303 bz: Balıkesir;Bergama
1300-1308 ru: Kastamonu;Safranbolu;Boyabat;İnebolu;Çankırı
1300-1321 pv: Sinop
1300-1307 ru, 1308-1320 hm: Antalya
1300-1307 ru: Ankara;Kayseri;Sivas;Tokat;Çorum;Yozgat;Amasya
1300-1314 il: Malatya;Darende
1300 ru: Isparta;Akşehir""")
# Índia: Gujarat dos Vaghelas até 1304, Ranthambore dos chauhans até julho de 1301, Chittor em agosto de 1303, Malwa em 1305, Devagiri vassala em 1308 e anexada em 1318, Warangal tomada em novembro de 1323, Bengala de Lakhnauti até 1324, os pandyas até a expedição de 1323
YD="Daulatabad;Beed;Parenda;Paithan;Sangamner;Junnar;Mahad;Kalyan;Trimbak;Jawhar;Bid;Ahmadnagar;Aurangabad;Pune;Baramati;Jalna;Osmanabad;Nashik;Alibag Sul;Latur;Nanded;Parbhani;Akola;Amravati;Ellichpur;Yavatmal;Buldhana;Gulbarga;Solapur Leste;Bijapur;Solapur;Pandharpur;Badami;Bagalkot;Satara;Kolhapur;Karad;Miraj;Ratnagiri;Wai;Mumbai;Thane;Vasai Norte;Belgaum;Kittur;Savantwadi;Dharwad;Hubli;Gadag;Dhule;Jalgaon;Savanur;Haveri;Ranebennur;Harihar"
KK="Warangal;Hyderabad;Mahbubnagar;Karimnagar;Nalgonda;Khammam;Nizamabad;Sironcha;Bidar;Bhadrachalam;Raichur;Lingsugur;Yadgir;Rajahmundry;Masulipatam;Eluru;Vijayawada;Ongole;Guntur;Narasaraopet;Nellore;Kavali;Nandyal;Gooty;Anantapur;Kurnool;Cuddapah;Jammalamadugu;Proddatur;Gurramkonda;Madanapalle"
PD="Madurai;Virudhunagar;Theni;Pudukkottai;Dindigul;Palani;Ramanathapuram;Sivaganga;Vriddhachalam;Tiruchirappalli;Tirunelveli;Tenkasi;Perambalur;Kovilpatti;Tuticorin;Namakkal;Karur;Thanjavur;Kumbakonam;Mayiladuthurai;Mannargudi;Pattukkottai;Thiruvarur;Orathanadu;Cuddalore;Gingee;Tiruvannamalai;Villupuram;Vellore;Chingleput;Arcot;Madras;Chittoor;Tirupati"
muda('india',f"""1300-1307 yd, 1308-1317 yv: {YD}
1300-1309 kka, 1310-1322 kkv: {KK}
1300-1322 pd: {PD}
1300-1324 hy_: Chitradurga;Davangere;Hiriyur;Sira;Penukonda
1300-1312 hy_: Bellary;Koppal;Gajendragad;Adoni
1300-1303 vg: Ahmadabad;Mehsana;Palanpur;Baroda;Bharuch;Surat;Rajpipla;Surendranagar;Rajkot;Jamnagar;Dwarka;Bhavnagar;Dahod;Champaner;Damão;Valsad
1300-1304 pm: Dhar;Ujjain;Indore;Bhopal;Hoshangabad;Ratlam;Mandsaur;Rajgarh;Vidisha;Guna;Khandwa
1300-1323 lk: Malda;Murshidabad;Rajshahi;Dinajpur;Bogra;Birbhum;Bhagalpur;Purnia;Deoghar;Burdwan;Bankura;Krishnanagar;Midnapore;Calcutta;Diamond Harbour;Pabna;Jessore;Khulna;Dhaka;Faridpur;Mymensingh
1300-1301 x, 1302-1323 lk: Sylhet;Comilla;Noakhali;Barisal
1300-1323 mt: Darbhanga;Muzaffarpur;Motihari""")
# Vietnã: Champa cede Ô e Lý (Quảng Trị e Huế) em 1306
muda('vietna','1300-1305 cp: Quảng Trị;Huế')
# Birmânia: Myinsaing até 1312, Pinya depois; Sagaing separada desde maio de 1315
tudo('birm','sg','1300-1312 my_, 1313-1314 pn'); tudo('birm','pn','1300-1312 my_')
# Ceilão: Jaffna dos Aryachakravarti, sob os pandyas até 1323
# Magrebe: os merínidas cercam Tlemcen de maio de 1299 a maio de 1307 e ocupam o resto do reino; Béjaïa e Constantina separadas de Túnis até 1309 e de 1311 a 1318
muda('saara',"""1300-1306 me: Oran;Mostaganem;Arzew;Mascara;Tiaret;Saïda;Relizane;Tissemsilt;Frenda;Sebdou;Médéa;Miliana;Cherchell;Boghar;Theniet El Had;Chlef;Ténès;Ksar El Boukhari;Algiers;Blida;Boufarik
1300-1308 hb, 1311-1317 hb: Constantine;Annaba;Skikda;Guelma;Sétif;Mila;Collo;El Milia;Béjaïa;Jijel;Batna;Khenchela;M'Sila;Barika;Biskra""")
muda('mar','1300-1324 mr: Rissani;Errachidia;Erfoud;Zagora')
# Etiópia: Damot conquistado em 1316-17 e Bale em 1332 por Amda Seyon; Xoa dos Makhzumi anexada por Ifat em 1285 (só o leste, em Ankober)
muda('ch','1300-1324 bal: Goba;Ginir;Dodola;Asasa\n1300-1324 ifi: Ankober\n1300-1315 dmt: Ambo;Welkite')
muda('pers','1300-1305 qk: Kerman;Bam;Sirjan;Rafsanjan;Baft')   # qutlugh-khânidas até 1306
o=open('pontos60.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1300-1324 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos60.txt')   # acertos comuns a vários blocos

"""Monta pontos65.txt: parte de quem mandava em cada cidade em 1200 (base1200.txt, tirado de ../bloco1200/pontos64.txt), troca a facção
nas que mudaram de mão em 1175-1199 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1175,1199
FORA=set()
base=[]
for l in open('base1200.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1200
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
    """'anos fac, anos fac' para todas as cidades da região que em 1200 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1200
# França e Angevinos: Évreux só passa a Filipe II em Le Goulet (maio de 1200); Gisors e o Vexin normando em abril de 1193; Amiens e Montdidier cedidas por Filipe da Alsácia em Boves (1185); Vermandois, Arras e Hesdin até a morte dele (junho de 1191); Berry: Châteauroux e Le Blanc de Henrique II até 1188
muda('cem',"""1175-1199 e: Évreux
1175-1192 e, 1193-1199 v: Gisors
1175-1184 fl, 1185-1199 v: Amiens;Montdidier;Roye;Doullens
1175-1190 fl, 1191-1199 v: Saint-Quentin;Péronne;Arras;Hesdin""")
# Gales: Gwynedd partida entre Dafydd (leste) e Rhodri (oeste, até 1190-1195; depois os filhos de Cynan); Llywelyn no leste desde 1195; Deheubarth do senhor Rhys com Cardigan (até 1200) e Rhayader (castelo dele de 1177 a 1194)
muda('gales',"""1175-1194 gd_, 1195-1199 gw: Rhuddlan;Flint;Denbigh;Conwy
1175-1199 gr_: Caernarfon;Beaumaris;Holyhead;Dolgellau;Harlech;Porthmadog
1175-1199 pf_: Bala;Corwen
1175-1199 dh_: Cardigan
1175-1176 i, 1177-1194 dh_, 1195-1199 i: Rhayader""")
# Galícia de Yaroslav Osmomysl (até outubro de 1187) e do filho Vladimir, com a ocupação húngara de 1188-1189; Romano uniu as duas em 1199. A Volínia dele desde 1170
muda('les','1175-1187 ha_, 1188 ga, 1189-1198 ha_, 1199 gv: Sniatyn;Kolomyia;Berezhany;Lviv;Przemyśl;Chortkiv;Ternopil;Kamianets-Podilskyi;Zhvanets;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Mohyliv;Letychiv;Khmilnyk;Vinnytsia;Bratslav;Haisyn;Tulchyn;Yampil;Kalnyk')
tudo('les','gv','1175-1198 vo_, 1199 gv')
# Polônia: Mieszko, o Velho, até 1177; Casimiro, o Justo, em Sandomierz desde 1173 e em Cracóvia de 1177 a maio de 1194; a Mazóvia de Leszek, filho de Boleslau IV, até 1186; Leszek, o Branco, depois do pai, com Mieszko em Cracóvia em 1198
muda('les',"""1175-1185 mz, 1186-1199 kp: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łęczyca;Łowicz;Rawa;Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Toruń;Brodnica;Grudziądz""")
# Báltico, Rússia: como em 1200
# Hungria e Bálcãs: a Croácia ao sul do Krka, a Bósnia e a Sírmia bizantinas de 1167 até Manuel morrer (setembro de 1180); Zadar veneziana até 1180; Belgrado e Braničevo húngaras em 1182-1184, devolvidas com o casamento de Isaac II (1185); Nemanja no Morava e em Kosovo desde 1183, na Zeta desde 1185-1186, em Niš até a derrota de 1190; o nordeste búlgaro desde 1186
muda('hung',"""1175-1180 bz, 1181-1199 h: Knin;Vrlika;Drniš;Šibenik;Skradin;Klis;Split;Trogir;Sinj;Trilj;Omiš Leste;Makarska;Imotski;Vrgorac;Zemun;Sremska Mitrovica;Novi Sad;Šabac;Doboj;Tuzla;Srebrenica;Zvornik
1175-1181 bz, 1182-1184 h, 1185-1199 bz: Belgrado;Smederevo;Požarevac
1175-1180 vz, 1181-1199 h: Zadar
1175-1179 bz, 1180-1199 bo: Duvno;Konjic;Jajce;Banja Luka;Zenica;Livno;Glamoč;Bosansko Grahovo;Foča;Sarajevo
1175-1182 bz, 1183-1189 se, 1190-1199 bz: Niš;Pirot;Vranje;Prizren
1175-1182 bz, 1183-1199 se: Lazarevac;Kragujevac;Valjevo;Kruševac;Pristina;Kosovska Mitrovica;Peć
1175-1185 du_, 1186-1199 se: Podgorica;Budva;Kotor;Risan;Herceg Novi;Nikšić
1175-1185 bz, 1186-1199 bu: Zaječar;Negotin""")
# Albânia: Arbanon desde c. 1190; Skadar da Dóclea até 1185; Durrës normanda no fim de 1185
muda('alb',"""1175-1189 bz, 1190-1199 arb: Krujë;Laç;Tirana;Elbasan;Librazhd;Burrel;Rrëshen
1175-1185 du_, 1186-1199 se: Shkodër;Lezhë
1175-1184 bz, 1185 si, 1186-1199 bz: Durrës""")
# Anatólia: Malatya dos danismêndidas até 1178; a fronteira do oeste (Dorileia e Cotieu) bizantina até 1182; Dadybra (Safranbolu) até 1196 e Amiso (Samsun) até c. 1192; a costa da Cilícia bizantina até 1180-1183; Amida dos inálidas e nisânidas até maio de 1183; Harput à parte desde 1185; Urfa de Mossul até Saladino (1182); Al-Adil na Jazira desde 1193; Ani dos xadádidas até 1199
muda('anat',"""1175-1177 da_, 1178-1199 ru: Malatya;Darende
1175-1181 bz, 1182-1199 ru: Kütahya;Eskişehir;Uşak;Simav
1175-1195 bz, 1196-1199 ru: Safranbolu;Bolu
1175-1191 bz, 1192-1199 ru: Samsun
1175-1179 bz, 1180-1199 cl: Silifke;Alanya
1175-1182 bz, 1183-1199 cl: Tarsus;Mersin
1175-1182 in_, 1183-1199 aq_: Diyarbakır;Siirt
1175-1184 aq_, 1185-1199 ah: Harput;Tunceli
1175-1179 mo_, 1180-1199 zg_: Cizre;Şırnak
1175-1181 mo_, 1182-1192 sl, 1193-1199 ea: Urfa;Viranşehir;Siverek
1175-1182 zh_, 1183-1192 sl, 1193-1199 ayd: Gaziantep;Kilis;Birecik""")
linha('anat','TR','sd_ 1175-1198, ge 1199: Ani@40.51,43.57;Digor@40.38,43.41')
# Cáucaso: Karabakh e Shamkir dos eldiguzidas até a vitória de Tamar em Shamkir (1195)
muda('cauc',"""1175-1194 ez, 1195-1199 ge: Shusha;Shamkir
1175-1193 sj, 1194-1199 ez: Zanjan""")
# Iraque: como em 1200
# Pérsia: o sultanato seljúcida do Iraque até Tughril III (março de 1194); Tekish em seguida, com o exército do califa no Jibal em 1195; os oguzes de Nishapur até 1187; Sultan Shah em Tus, Merv e Sarakhs de 1181 a setembro de 1193; Bistam e Damghan dos bavandidas até 1191; Kerman seljúcida até 1187; o Cuzistão dos afshares de Shumla até 1195
muda('pers',"""1175-1193 sj, 1194 kw, 1195 ab, 1196-1199 kw: Hamadan;Tehran;Qom;Arak;Saveh;Isfahan;Kashan
1175-1193 sj, 1194-1199 kw: Qazvin;Shahr-e Kord;Yasuj;Behbahan;Yazd
1175-1193 sj, 1194-1199 ez: Zanjan;Kermanshah;Sanandaj
1175-1186 ni_, 1187-1199 kw: Nishapur;Sabzevar;Torbat
1175-1180 ni_, 1181-1192 ss_, 1193-1199 kw: Mashhad
1175-1190 bv_, 1191-1199 kw: Damghan;Shahrud;Semnan
1175-1186 ks_, 1187-1199 ok_: Kerman;Bam;Sirjan;Rafsanjan;Baft
1175-1194 sh_, 1195-1199 ab: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful""")
# Afeganistão: ghúridas em Ghazni desde 1173 e em Herat desde 1175; Balkh vassala dos Kara Khitai até Bamiyan tomá-la (1198)
muda('badk','1175-1197 bk_, 1198-1199 gh: Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy'); muda('badk','1175-1199 kk: Termez Leste')
# Transoxiana e Khorasan: os oguzes de Merv e Sarakhs até Sultan Shah (1181)
muda('tra',"""1175-1180 og_, 1181-1192 ss_, 1193-1199 kw: Merv;Serhetabad;Murghab;Sarakhs
1175-1180 ni_, 1181-1192 ss_, 1193-1199 kw: Mashhad
1175-1197 bk_, 1198-1199 gh: Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy;Kerki
1175-1199 kk: Termez Leste""")
# Índia do norte: gaznévidas em Lahore até 1186 (Peshawar até 1179); Multan e Uch ghúridas desde 1175; Sukkur desde 1182; os chahamanas de Prithviraj até Tarain (1192), Délhi em 1193; os gahadavalas até Chandawar (1194); Badaun até 1197; Bayana dos jadauns até 1195; Gwalior até 1196; Bihar até 1200; os chandelas ao sul do Yamuna até 1203
muda('india',"""1175-1185 gz, 1186-1199 gh: Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Lahore;Gujranwala;Kasur;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Attock;Hasan Abdal;Mianwali;Haripur;Abbottabad;Mansehra
1175-1178 gz, 1179-1199 gh: Peshawar;Kohat;Charsadda;Nowshera;Mardan;Hangu;Bannu
1175-1181 so, 1182-1199 gh: Sukkur
1175-1191 cm_, 1192-1199 gh: Rohtak;Jhajjar;Panipat;Karnal;Hansi;Hisar;Sirsa;Fatehabad;Saharanpur;Muzaffarnagar;Patiala;Ambala;Kaithal;Thanesar;Nabha;Jind;Jagadhri;Ludhiana;Ferozepur;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Fazilka;Meerut;Rewari
1175-1192 cm_, 1193-1199 gh: Delhi;Gurgaon;Palwal;Bulandshahr;Aligarh
1175-1193 gv_, 1194-1199 gh: Etawah;Mainpuri;Etah;Fatehpur;Kanpur;Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Lakhimpur;Unnao;Balrampur;Nighasan;Farrukhabad;Allahabad;Gorakhpur;Azamgarh;Basti;Faizabad;Sultanpur;Pratapgarh;Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur
1175-1196 rk_, 1197-1199 gh: Bareilly;Budaun;Moradabad;Pilibhit;Shahjahanpur;Rampur;Bijnor
1175-1194 jd_, 1195-1199 gh: Agra;Mathura;Bharatpur;Deeg;Bayana
1175-1195 kc_, 1196-1199 gh: Gwalior;Bhind;Morena;Shivpuri
1175-1193 gv_, 1194-1199 bi_: Gaya;Patna;Sasaram;Chapra
1175-1199 bu: Tikamgarh;Jhansi;Datia;Jalaun;Chanderi""")
# Rajastão: Ajmer, Nagaur e Sambhar dos chahamanas até Hariraja (1193-1194), ghúridas depois; o Shekhawati, Jaipur e Tonk chahamanas até Tarain (1192)
linha('india','IN',"""cm_ 1175-1193, gh 1194-1199: Ajmer;Nagaur
cm_ 1175-1191, rj 1192-1199: Jaipur;Sikar;Jhunjhunu@28.13,75.4;Churu;Tonk;Bikaner""")
# Decão: os Kalachuri de Kalyani até 1183; Someshvara IV até 1189; depois os Yadavas ao norte e os Hoysala ao sul. Vengi dos chodas de Velanati até 1201; Nellore e Cuddapah dos telugu chodas, vassalos dos Chola
DEC='1175-1183 kl_, 1184-1188 wc_'
muda('india',DEC+', 1189-1199 yd: Bid;Osmanabad;Latur;Nanded;Parbhani;Gulbarga;Solapur Leste;Bijapur;Solapur;Pandharpur;Beed;Parenda;Belgaum;Kittur;Badami;Bagalkot'+chr(10)+DEC+', 1189-1199 kka: Yadgir;Raichur;Lingsugur;Bidar'+chr(10)+DEC+', 1189-1190 yd, 1191-1199 hy_: Dharwad;Hubli;Gadag;Harihar;Savanur;Haveri;Ranebennur'+chr(10)+DEC+', 1189-1199 hy_: Gajendragad;Adoni;Bellary;Koppal;Chitradurga;Davangere')
muda('india',"""1175-1199 ve_: Rajahmundry;Masulipatam;Eluru;Vijayawada;Ongole;Guntur;Narasaraopet
1175-1199 tc_: Nellore;Kavali;Gurramkonda;Madanapalle;Cuddapah;Jammalamadugu;Proddatur""")
# Champa: província khmer em 1190-1191 (Vijaya tomada em 1190)
tudo('vietna','cp','1175-1189 cp, 1190-1191 kh_, 1192-1199 cp')
# Magrebe: Qaraqush em Trípoli (c. 1174-1190); Ali ibn Ghaniya em Béjaïa e Argel de novembro de 1184 a 1185 e no Djerid até 1187; os almóadas de volta em 1187-1188; Yahya ibn Ghaniya em Trípoli e no sul da Tunísia desde c. 1195
muda('tun',"""1175-1183 al_, 1184-1186 gy_, 1187-1194 al_, 1195-1199 gy_: Gafsa;Tozeur;Kebili
1175-1184 al_, 1185-1186 qq_, 1187-1194 al_, 1195-1199 gy_: Gabès;Médenine;Tataouine
1175-1194 al_, 1195-1199 gy_: Sfax""")
muda('fezzan','1175-1194 qq_, 1195-1199 gy_: Tripoli;Misrata;Gharyan;Bani Walid;Ghadamis')
muda('saara','1175-1183 al_, 1184 gy_, 1185-1199 al_: Béjaïa;Jijel;Algiers;Blida;Boufarik;Miliana;Médéa;Sétif;Mila;Collo')
o=open('pontos65.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1175-1199 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos65.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos65.txt').read().splitlines(); open('pontos65.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

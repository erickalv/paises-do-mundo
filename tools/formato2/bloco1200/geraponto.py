"""Monta pontos64.txt: parte de quem mandava em cada cidade em 1225 (base1225.txt, tirado de ../bloco1225/pontos63.txt), troca a facção
nas que mudaram de mão em 1200-1224 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1200,1224
FORA=set()
base=[]
for l in open('base1225.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1225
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
    """'anos fac, anos fac' para todas as cidades da região que em 1225 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1225
# França: Le Goulet (maio de 1200) deu Évreux e o Vexin a Filipe II; Gournay e Neufchâtel em 1202; Anjou, Maine, Touraine e Alençon em 1203; a Normandia e Poitiers em 1204; o resto do Poitou, a Saintonge e o Limousin só em 1224
muda('cem',"""1200-1201 e, 1202-1224 v: Gournay-en-Bray;Neufchâtel-en-Bray
1200-1202 e, 1203-1224 v: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe;Laval;Angers;Saumur;Tours;Alençon
1200-1203 e, 1204-1224 v: Caen;Bayeux;Lisieux;Argentan;Falaise;Vire;Coutances;Saint-Lô;Louviers;Rouen;Montivilliers;Dieppe;Fécamp;Harfleur;Avranches;Carentan;Valognes;Bernay;Pont-Audemer;Cherbourg;Poitiers;Cholet
1200-1223 e, 1224 v: Thouars;Niort;La Rochelle;Fontenay-le-Comte;Parthenay;Saintes;Cognac;Angoulême;Limoges;Périgueux;Tulle;Brive-la-Gaillarde;Bergerac;La Réole;Auch;Condom
1200-1201 e, 1202-1213 v, 1214-1223 e, 1224 v: Guéret""")
# Gales: Powys de Gwenwynwyn até 1208 e em 1210-1216; Deheubarth dos filhos de Rhys até a partilha de Aberdyfi (1216); a invasão de João em 1211; Cardigan e Carmarthen de Llywelyn de dezembro de 1215 a abril de 1223
muda('gales',"""1200-1207 pw_, 1208-1209 gw, 1210-1215 pw_, 1216-1224 gw: Welshpool;Machynlleth;Llanidloes
1200-1201 pw_, 1202-1224 gw: Bala;Corwen
1200-1207 dh_, 1208-1210 gw, 1211-1214 i, 1215-1224 gw: Aberystwyth
1200-1215 dh_, 1216-1224 gw: Llandovery;Llandeilo;Tregaron
1200-1214 i, 1215-1222 gw, 1223-1224 i: Cardigan;Carmarthen
1200-1214 i, 1215-1224 gw: Rhayader
1200-1210 gw, 1211-1212 i, 1213-1224 gw: Rhuddlan;Flint
1200-1210 gw, 1211 i, 1212-1224 gw: Denbigh""")
# Galícia: Romano, o Grande, até junho de 1205; Daniel, menino, em 1205; os Igorevich em 1206-1209; Bento Bors pela Hungria em 1210; Daniel em 1211; Mstislav, o Mudo, em 1212; o boiardo Volodislav em 1213; Colomano da Hungria de 1214 a agosto de 1221; depois Mstislav, o Audaz
GAL='1200-1205 gv, 1206-1209 ig, 1210 ga, 1211 gd_, 1212-1213 bo_, 1214-1220 ga, 1221-1224 gm_'
muda('les',GAL+': Sniatyn;Kolomyia;Berezhany;Lviv;Przemyśl;Chortkiv;Ternopil;Kamianets-Podilskyi;Zhvanets;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Mohyliv;Letychiv;Khmilnyk;Vinnytsia;Bratslav;Haisyn;Tulchyn;Yampil;Kalnyk')
# Polônia: Cracóvia de Mieszko, o Velho, até março de 1202, de Ladislau III até 1206 e de Leszek; a Mazóvia de Conrado desde a partilha com Leszek (1205-1206); Kalisz de Ladislau Odonic de 1207 a 1217
muda('les',"""1200-1204 kp, 1205-1224 mz: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łęczyca;Łowicz;Rawa;Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Toruń;Brodnica;Grudziądz
1200-1206 gp, 1207-1216 kz_, 1217-1224 gp: Kalisz;Konin""")
# Livônia (Crônica de Henrique): Riga fundada em 1201; os livônios submetidos em 1206; Koknese em 1208; os latgálios de Tālava e Autine em 1208-1214; Jersika tomada em 1209 e feudo de Visvaldis; Ugândia em 1215, Sakala em 1217; o rei da Dinamarca em Tallinn (1219) e na Virônia (1220); a revolta de 1223 e a queda de Tartu em agosto de 1224
muda('liv',"""1200 lv_, 1201-1224 li: Riga;Jūrmala
1200-1205 lv_, 1206-1224 li: Ogre;Sigulda;Saulkrasti;Limbaži;Ainaži
1200-1207 ko_, 1208-1224 li: Koknese
1200-1207 tl_, 1208-1224 li: Cēsis;Ērgļi
1200-1213 tl_, 1214-1224 li: Valmiera;Smiltene;Alūksne;Gulbene
1200-1208 je_, 1209-1224 li: Madona
1200-1224 je_: Balvi;Ludza;Rēzekne;Daugavpils
1200-1214 es_, 1215-1222 li, 1223 es_, 1224 li: Tartu;Räpina;Mustvee;Otepää;Võru;Valga
1200-1216 es_, 1217-1224 li: Viljandi;Põltsamaa;Pärnu
1200-1218 es_, 1219-1224 dk_: Tallinn;Keila;Paldiski;Rapla;Loksa
1200-1219 es_, 1220-1222 dk_, 1223 es_, 1224 dk_: Rakvere;Narva;Jõhvi;Paide
1200-1223 es_, 1224 li: Haapsalu;Lihula""")
# Hungria e Sérvia: Belgrado e Braničevo bizantinos até a campanha de Emerico (1202); Kaloyan tomou Braničevo e Niš em 1203; Niš, Vranje e Prizren sérvias na década de 1210; Zadar tomada pelos cruzados em novembro de 1202
muda('hung',"""1200-1202 bz, 1203-1224 bu: Smederevo;Požarevac
1200-1202 bz, 1203-1213 bu, 1214-1224 se: Niš;Pirot;Vranje;Prizren
1200-1201 h, 1202-1224 vz: Zadar""")
# Moreia: Leão Sgouros em Corinto e na Argólida até 1208 (a Acrocorinto resistiu até 1210); Champlitte e Villehardouin desde 1205
muda('mor',"""1200-1203 bz, 1204 mv, 1205-1224 ac: Kalavryta;Karytaina;Pyrgos;Andravida;Patras;Kyparissia;Kalamata;Chalandritsa
1200-1203 bz, 1204-1208 mv, 1209-1224 ac: Mistra;Trípoli
1200-1202 bz, 1203-1209 sg_, 1210-1224 ac: Corinto
1200-1203 bz, 1204-1224 mv: Monemvasia;Leonidio;Gytheio""")
# Albânia e Macedônia: bizantinas até 1204; Durrës veneziana de 1205 a 1213; Épiro de Miguel e Teodoro; o interior búlgaro de 1203-1204 até a expansão de Teodoro (1216-1217)
muda('alb',"""1200-1204 bz, 1205-1224 te: Berat;Vlorë;Fier;Lushnjë;Gjirokastër
1200-1204 bz, 1205-1212 vz, 1213-1224 te: Durrës
1200-1203 bz, 1204-1215 bg, 1216-1224 te: Korçë;Pogradec;Ohrid;Struga;Debar;Peshkopi;Tetovo
1200-1202 bz, 1203-1213 bg, 1214-1224 se: Kukës""")
# Anatólia: Constantinopla cai em abril de 1204; Trebizonda desde então, Niceia desde 1204-1205; Antália tomada em março de 1207, revoltada de 1212 a janeiro de 1216; Sinop em novembro de 1214; Alanya em 1221; os latinos na Mísia de 1212 a 1224
muda('anat',"""1200-1203 bz, 1204-1224 tz: Ordu;Trabzon;Giresun;Rize
1200-1203 bz, 1204-1213 tz, 1214-1224 ru: Sinop;İnebolu
1200-1203 bz, 1204-1206 al_, 1207-1211 ru, 1212-1215 al_, 1216-1224 ru: Antalya
1200-1220 cl, 1221-1224 ru: Alanya
1200-1203 bz, 1204-1224 la: İzmit;Gebze;Üsküdar;Şile
1200-1203 bz, 1204 la, 1205-1211 bz, 1212-1223 la, 1224 bz: Balıkesir;Bergama
1200-1204 bz, 1205-1224 ru: Denizli
1200-1201 st_, 1202-1224 sl_: Erzurum;İspir;Bayburt;Tercan;Horasan
1200-1205 st_, 1206-1224 ge: Kars
1200-1202 sa_, 1203-1224 ge: Iğdır
1200-1206 sa_, 1207-1224 as_: Başkale;Bitlis;Van;Erciş;Ağrı;Muş
1200-1201 ea, 1202-1224 as_: Urfa;Viranşehir;Siverek""")
# Iraque: Sinjar dos zênguidas até al-Ashraf (1220)
muda('basra','1200-1219 zs_, 1220-1224 as_: Sinjar')
# Pérsia: os eldiguzidas no Azerbaijão até 1225 e os mamelucos deles na Pérsia central até a campanha de Muhammad II (1217); os ghúridas no Khorasan em 1201-1203; o Mazandarão bavandida até 1210; Kerman corásmia desde c. 1210 e de Baraq desde 1222; os mongóis em 1220-1221; Ghiyath al-Din na Pérsia central até a volta de Jalal al-Din (1224)
muda('pers',"""1200-1224 ez: Tabriz;Ardabil;Khoy;Urmia;Ahar;Mahabad
1200-1224 am_: Maragheh
1200-1216 ez, 1217-1220 kw, 1221-1223 kg_, 1224 kw: Hamadan;Zanjan;Qazvin;Tehran;Qom;Arak;Saveh;Kermanshah;Sanandaj;Isfahan;Kashan;Shahr-e Kord;Yasuj;Behbahan;Yazd
1200-1220 kw, 1221-1223 kg_, 1224 kw: Semnan
1200-1220 kw, 1221-1224 il: Gorgan;Damghan;Shahrud;Gonbad
1200 kw, 1201-1202 gh, 1203-1220 kw, 1221-1224 il: Mashhad;Quchan;Bojnurd;Nishapur;Sabzevar;Torbat
1200-1209 bv_, 1210-1219 kw, 1220-1224 gl: Sari;Amol;Babol;Nowshahr;Firuzkuh
1200-1209 ok_, 1210-1221 kw, 1222-1224 qk: Kerman;Bam;Sirjan;Rafsanjan;Baft
1200-1224 ns_: Nehbandan;Zabol""")
# Cáucaso: Ganja, Nakhchivan e o Azerbaijão dos eldiguzidas; Ani e Dvin georgianas em 1199-1203, Syunik em 1211
muda('cauc',"""1200-1224 ez: Tabriz;Marand;Ahar;Sarab;Khoy;Salmas;Urmia;Maku;Mahabad;Nakhchivan;Julfa;Ganja;Barda;Ardabil;Lankaran
1200-1216 ez, 1217-1220 kw, 1221-1223 kg_, 1224 kw: Zanjan
1200-1224 am_: Maragheh
1200-1224 sv: Qabala
1200-1202 ez, 1203-1224 ge: Yerevan;Ejmiatsin;Gavar
1200-1210 ez, 1211-1224 ge: Kapan;Goris""")
# Afeganistão: ghúridas; Tajuddin Yildiz em Ghazni de 1206 a 1215; Herat e o Badghis corásmios desde 1206; o Ghor e Ghazni desde 1215; os mongóis em 1221; os qarlughidas deixados por Jalal al-Din em 1224
muda('afeg',"""1200-1205 gh, 1206-1214 yl, 1215-1220 kw, 1221-1223 cg, 1224 ql: Ghazni;Gardez;Kabul;Charikar;Sharana
1200-1214 gh, 1215-1220 kw, 1221-1223 cg, 1224 ql: Bamiyan;Waras
1200-1205 gh, 1206-1214 yl, 1215-1220 kw, 1221-1224 cg: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi;Jalalabad;Khost;Mehtar Lam;Asadabad Sul;Panjshir
1200-1205 gh, 1206-1220 kw, 1221-1224 cg: Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab
1200-1214 gh, 1215-1220 kw, 1221-1224 cg: Chaghcharan;Tulak
1200-1224 ns_: Farah;Delaram;Zaranj""")
muda('badk',"""1200-1205 gh, 1206-1220 kw, 1221-1224 cg: Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy
1200-1214 gh, 1215-1220 kw, 1221-1224 cg: Taloqan;Kunduz;Khost wa Fereng;Baghlan;Hisar;Bokhtar;Kulob
1200-1205 gh, 1206-1209 kk, 1210-1219 kw, 1220-1224 cg: Termez Leste""")
# Transoxiana: caracânidas vassalos dos Kara Khitai; Bukhara corásmia em 1207, Samarcanda em 1212; o leste de Kuchlug até 1218; os mongóis em 1220; Corásmia tomada em abril de 1221
muda('tra',"""1200-1206 kk, 1207-1219 kw, 1220-1224 cg: Bukhara;Karmana;Olot;Navoi;Uchquduq
1200-1205 gh, 1206-1220 kw, 1221-1224 cg: Kerki
1200-1211 kk, 1212-1219 kw, 1220-1224 cg: Samarkand;Qarshi;Guzar;Shahrisabz;Panjakent;Jizzakh;Nurota;Tashkent;Chirchiq;Shymkent;Sayram;Guliston;Angren;Andijan;Osh;Namangan;Kokand;Khujand;Fergana;Isfara;Batken;Jalal-Abad
1200-1220 kw, 1221-1224 cg: Khiva;Urgench;Nukus;Turtkul
1200 kw, 1201-1202 gh, 1203-1220 kw, 1221-1224 cg: Merv;Serhetabad;Murghab
1200-1217 qi_, 1218-1224 cg: Taraz;Naryn;Talas;Toktogul;Suzak
1200-1211 cu, 1212-1219 kw, 1220-1224 cg: Kyzylorda;Turkistan""")
# Índia: os ghúridas até março de 1206; o sultanato de Aibak e de Iltutmish; Lahore de Qabacha de 1210 a 1217; Multan e Uch de Qabacha; Gwalior perdida em 1210-1211; Bakhtiyar em Lakhnauti desde 1204 e a expansão de Iwaz; os Chola no Kongu e no baixo Kaveri
tudo('india','qb','1200-1205 gh, 1206-1209 tg, 1210-1224 qb'); tudo('india','ct_','1200-1205 gh, 1206-1214 yl, 1215-1220 kw, 1221-1224 ct_'); tudo('india','gw_','1200-1205 gh, 1206-1210 tg, 1211-1224 gw_')
muda('india',"""1200-1205 gh, 1206-1209 tg, 1210-1216 qb, 1217-1224 tg: Lahore;Kasur;Gujranwala;Sheikhupura;Amritsar;Tarn Taran;Sialkot;Gujrat;Chiniot;Sahiwal;Pakpattan;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Attock;Hasan Abdal
1200-1203 sn_, 1204-1224 lk: Malda;Dinajpur;Murshidabad;Rajshahi;Birbhum;Bogra
1200-1212 sn_, 1213-1224 lk: Krishnanagar;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta;Pabna;Khulna;Jessore
1200-1203 mt, 1204-1224 lk: Purnia
1200-1224 cl_: Salem;Attur;Satyamangalam;Erode;Bhavani;Coimbatore;Pollachi;Dharapuram;Dharmapuri;Krishnagiri;Tirupattur""")
tudo('india','tg','1200-1205 gh, 1206-1224 tg')
# Ceilão: o reino de Polonnaruwa inteiro até Magha (1215); Dambadeniya desde 1220
tudo('ceilao','mg','1200-1214 pn_, 1215-1224 mg'); tudo('ceilao','db','1200-1214 pn_, 1215-1219 ro_, 1220-1224 db')
# Champa: província khmer de 1203 a 1220
tudo('vietna','cp','1200-1202 cp, 1203-1219 kh_, 1220-1224 cp')
# Magrebe: Yahya ibn Ghaniya no sul da Tunísia e em Trípoli até 1205, em Túnis de dezembro de 1203 a fevereiro de 1206
muda('tun',"""1200-1202 al_, 1203-1205 gy_, 1206-1224 al_: Tunis;Bizerte;Béja;Nabeul;Zaghouan;El Kef;Sousse;Kairouan;Sbeïtla;Kasserine;Sidi Bouzid
1200-1205 gy_, 1206-1224 al_: Sfax;Gafsa;Tozeur;Kebili;Gabès;Médenine;Tataouine""")
muda('fezzan','1200-1205 gy_, 1206-1224 al_: Tripoli;Misrata;Gharyan;Bani Walid;Ghadamis'); muda('saara','1200-1202 al_, 1203-1205 gy_, 1206-1224 al_: Biskra;Tébessa')
# África ocidental: os mandingas até Sumanguru submetê-los (c. 1224)
muda('ao','1200-1223 x, 1224 sos: Kita;Bamako;Kati;Siguiri;Kouroussa;Kankan')
# Sul da Toscana: Grosseto dos Aldobrandeschi até Siena tomá-la (1224)
muda('siena','1200-1223 al_, 1224 s: Grosseto')
# Cazaquistão e Tien Shan: cumanos ao norte, os Kara Khitai de Balasagun até 1217, os carlucos de Qayaliq e Almaliq (com Gengis Khan desde 1211), os naimanes no Irtysh até 1208, Jochi na estepe desde 1219-1220
linha('tra','KZ,KG,TM',"""cu 1200-1219, cg 1220-1224: Karaganda@49.8,73.1;Aktobe@50.28,57.17;Zhezkazgan@47.78,67.71;Astana;Kostanay;Arkalyk;Kokshetau;Aral;Petropavl@54.87,69.15;Pavlodar;Semey;Ekibastuz
cu 1200-1224: Atyrau;Oral;Shalkar
kw 1200-1220, cg 1221-1224: Aktau;Zhanaozen;Ashgabat;Balkanabat;Turkmenbashi@40.02,52.97;Dashoguz@41.84,59.97
qi_ 1200-1217, cg 1218-1224: Almaty;Shu;Karakol;Balykchy;Bishkek;Tokmok;Balkhash@46.84,74.98
ca_ 1200-1210, cg 1211-1224: Taldykorgan;Zharkent;Ayagoz
na_ 1200-1207, cg 1208-1224: Zaysan;Ust-Kamenogorsk
kw 1200-1200, gh 1201-1202, kw 1203-1220, cg 1221-1224: Mashhad@36.3,59.6;Sarakhs@36.54,61.16;Quchan@37.1,58.5""")
o=open('pontos64.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1200-1224 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos64.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos64.txt').read().splitlines(); open('pontos64.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

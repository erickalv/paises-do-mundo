"""Monta pontos55.txt: parte de quem mandava em cada cidade em 1450 (base1450.txt, tirado de ../bloco1450/pontos54.txt), troca a facção
nas que mudaram de mão em 1425-1449 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1425,1449
FORA=set()
base=[]
for l in open('base1450.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1450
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
    """'anos fac, anos fac' para todas as cidades da região que em 1450 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1450
# França: o norte da monarquia dupla de Henrique VI, cidade por cidade, até a reconquista de 1449-1450 ("v" = Carlos VII)
linha('cem','FR','e 1425-1449: Caen;Bayeux;Falaise;Vire;Avranches;Cherbourg@49.63,-1.62;Bordeaux;Bayonne;Dax;Mont-de-Marsan;Blaye;Libourne')
linha('cem','FR','e 1425-1448, v 1449: Rouen;Lisieux;Vernon;Mantes@48.99,1.72;Gisors;Argentan;Alençon;Coutances;Saint-Lô;Carentan;Valognes;Neufchâtel-en-Bray;Bernay;Pont-Audemer;Gournay-en-Bray;Mortagne-au-Perche')
linha('cem','FR','e 1425-1434 1440-1448, v 1435-1439 1449: Montivilliers')
linha('cem','FR','e 1425-1434, v 1435-1449: Dieppe;Fécamp')
linha('cem','FR','e 1425-1440, v 1441-1449: Évreux;Creil')
linha('cem','FR','e 1425-1428 1431-1439, v 1429-1430 1440-1449: Louviers')
linha('cem','FR','e 1425-1435 1437-1440, v 1436 1441-1449: Pontoise')
linha('cem','FR','e 1425-1447, v 1448-1449: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe')
linha('cem','FR','e 1425-1435, v 1436-1449: Paris;Saint-Denis')
linha('cem','FR','e 1425-1435, v 1436-1449: Versailles')
linha('cem','FR','e 1425-1431, v 1432-1449: Chartres')
linha('cem','FR','e 1425-1437, v 1438-1449: Dreux')
linha('cem','FR','v 1425-1432 1438-1449, e 1433-1437: Montargis')
linha('cem','FR','e 1425-1438, v 1439-1449: Meaux')
linha('cem','FR','e 1425-1429, v 1430-1449: Melun;Sens')
linha('cem','FR','e 1425-1428, v 1429-1449: Troyes;Reims;Châlons-en-Champagne;Laon;Soissons;Senlis;Beauvais;Compiègne;Provins;Château-Thierry;Épernay;Rethel;Sézanne;Nogent-sur-Seine')
linha('cem','FR','v 1425-1427 1429-1449, e 1428: Beaugency;Meung-sur-Loire')
linha('cem','FR','v 1425-1449: Orléans;Blois;Tours;Angers;Laval;Vendôme;Châteaudun;Gien;Bourges;Saumur;Poitiers;Châteauroux;Limoges;Périgueux;Agen;Montauban;Saintes;Angoulême;Bergerac;Auch;Tarbes;Condom')
linha('cem','FR','v 1425-1449: Vaucouleurs')
linha('cem','FR','e 1425-1434, b 1435-1449: Amiens;Abbeville;Saint-Quentin;Doullens')
linha('cem','FR','b 1425-1449: Péronne;Montdidier;Roye;Mâcon;Auxerre;Dijon;Autun;Chalon-sur-Saône;Beaune;Semur-en-Auxois;Avallon;Boulogne-sur-Mer;Arras;Hesdin;Bar-sur-Seine')
linha('cem','FR','e 1425-1432, v 1433-1449: Langres;Chaumont')
linha('cem','FR','v 1425-1449: Rennes;Nantes;Fougères;Moulins;Nevers;Montluçon;Cosne-Cours-sur-Loire')
# Lituânia: Polotsk, Smolensk e Kiev com Švitrigaila na guerra civil de 1432-1437; a Podólia ocidental polonesa desde 1434
muda('les',"""1432-1434 sv: Smolensk;Krasny;Demidov;Roslavl;Yelnya
1432-1436 sv: Polotsk;Vitebsk;Verkhnyadzvinsk;Haradok;Surazh;Orsha;Mstsislaw;Krychaw
1432-1437 sv: Kyiv;Chernihiv;Bryansk;Trubchevsk;Zhytomyr;Lutsk;Rivne;Ostroh;Kovel;Cherkasy;Kaniv;Poltava;Pereiaslav;Bratslav;Vinnytsia
1425-1430 l: Kamianets-Podilskyi;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Letychiv;Zhvanets;Mohyliv""")
# Sérvia: Belgrado e o Mačva ocidental húngaros desde 1427; ocupação otomana de 1439 a 1444. Zeta. Sarajevo bósnia até 1448
muda('hung',"""1425-1426 sr: Belgrado
1439-1443 o: Smederevo;Valjevo;Lazarevac;Kragujevac;Kraljevo;Užice;Šabac;Požarevac;Kruševac
1439-1443 o: Vranje;Pristina;Prizren;Kosovska Mitrovica;Peć;Novi Pazar
1425-1427 sr: Niš
1439-1443 o: Podgorica
1425-1441 sr: Budva
1425-1438 1444-1449 sr: Srebrenica""")
# Albânia: Krujë e o interior otomanos até a revolta de Skanderbeg, em novembro de 1443
muda('alb','1425-1442 o: Krujë;Laç;Burrel;Rrëshen;Tirana;Elbasan;Librazhd')
# Anatólia: Aydın até 1425, Menteşe até 1425, Germiyan até 1428, Canik até 1427; os Dulkadir em Kayseri até 1435; Konya e Akşehir
muda('anat',"""1425-1435 dk: Kayseri
1425-1427 ck: Samsun
1425-1449 mm: Harput""".replace('1425-1449 mm: Harput','1425-1432 dk: Harput\n1425-1431 qq: Mardin'))
linha('anat','TR','gm 1425-1428, ot 1429-1449: Kütahya;Uşak;Simav;Denizli')
linha('anat','TR','ay 1425, ot 1426-1449: İzmir;Tire;Aydın')
linha('anat','TR','ot 1425-1449: Bursa;Manisa;Balıkesir;Eskişehir;Muğla;Bolu;İznik;Bergama')
# Irã, Iraque e Transoxiana: Shah Rukh até março de 1447; os Qara Qoyunlu só no Azerbaijão e no Iraque; os jalaíridas no sul do Iraque até 1431
muda('pers',"""1425-1446 sh: Hamadan;Kermanshah;Qazvin;Zanjan;Sanandaj;Qom;Isfahan;Shiraz;Kazerun;Tehran;Kashan;Arak;Khorramabad;Bushehr;Fasa;Abadeh;Yasuj;Shahr-e Kord;Behbahan;Saveh;Neyriz;Kerman;Yazd;Bam;Sirjan;Rafsanjan;Baft;Semnan;Firuzkuh
1447-1449 ti: Hamadan
1425-1446 sh: Mashhad;Nishapur;Sabzevar;Torbat;Qaen;Birjand;Quchan;Bojnurd;Gorgan;Damghan;Shahrud;Tabas;Gonabad;Kashmar;Nehbandan;Gonbad
1425-1435 sh: Hoveyzeh;Ahvaz;Shushtar;Dezful;Khorramshahr
1436-1446 sh: Shushtar2""".replace('\n1436-1446 sh: Shushtar2',''))
tudo('afeg','tm','1425-1446 sh'); tudo('badk','tm','1425-1446 sh')
tudo('tra','ab','1425-1446 sh, 1447-1449 ub')
muda('basra','1425-1431 jl: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Nasiriyah;Shatrah;Al-Rumaila;Al-Majar;Samawah;Al-Rumaitha;Amarah;Ali al-Gharbi;Kut;Hillah;Ad Diwaniyah;Najaf;Karbala\n1432-1449 qq: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Nasiriyah;Shatrah;Al-Rumaila;Al-Majar')
# Índia: os Sayyid com o Punjab até a década de 1440 e Multan até 1443; a costa de Andhra dos Reddi e dos Ganga
muda('india',"""1425-1449 sy: Panipat;Karnal;Hansi;Hisar;Sirsa;Fatehabad;Saharanpur;Muzaffarnagar;Kaithal;Thanesar;Ambala;Patiala
1425-1440 sy: Ludhiana;Ferozepur;Nabha;Jind;Faridkot;Bathinda;Malerkotla;Moga;Mansa;Rupnagar;Chandigarh;Sangrur;Jagadhri;Fazilka;Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara
1425-1442 sy: Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan
1425-1440 sy: Lahore;Gujranwala;Kasur;Jhelum;Rawalpindi;Chakwal;Gujar Khan;Attock;Hasan Abdal;Bhakkar;Mianwali;Haripur;Abbottabad;Mansehra;Dera Ismail Khan
1425-1447 rd: Rajahmundry;Masulipatam;Eluru;Vijayawada
1425-1433 gg: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh;Berhampur;Rayagada;Phulbani;Vizianagaram;Visakhapatnam;Jeypore""")
tudo('india','ld','1425-1449 sy')   # Doab e Rohilkhand; Bahlul Lodi só com o Punjab desde 1441
# Mali e Songhai: Gao independente por volta de 1430; Tombuctu do Mali até 1433
tudo('ao','son','1425-1429 mal'); muda('ao','1425-1432 mal: Tombouctou;Goundam')
# Moreia: Patras do arcebispo latino até 1429 e a Acaia dos Zaccaria e dos Tocco até 1427-1430
linha('mor','GR','m 1425-1449: Mistra@37.07,22.37;Corinto@37.91,22.88;Kalavryta@38.03,22.11;Trípoli@37.51,22.38;Gytheio@36.76,22.56;Monemvasia@36.69,23.04;Leonidio@37.17,22.86;Karytaina@37.48,22.04')
linha('mor','GR','ac 1425-1427, m 1428-1449: Pyrgos@37.67,21.44;Andravida@37.91,21.27')
linha('mor','GR','ac 1425-1428, m 1429-1449: Patras@38.25,21.73')
linha('mor','GR','ac 1425-1429, m 1430-1449: Kyparissia@37.25,21.67;Kalamata@37.04,22.11;Chalandritsa@38.1,21.79')
# Ceilão: Jaffna independente até 1449
muda('ceilao','1425-1448 jf: Mannar;Jaffna;Kilinochchi;Mullaitivu')
# Marrocos, Egito e Iêmen sem mudança; Vietnã: ocupação Ming até dezembro de 1427
muda('vietna','1425-1426 mi: Hanói;Hải Phòng;Lạng Sơn;Lào Cai;Hà Giang;Móng Cái;Thái Nguyên;Bắc Ninh;Nam Định;Ninh Bình;Cao Bằng;Tuyên Quang')
o=open('pontos55.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1425-1449 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos55.txt')   # acertos comuns a vários blocos

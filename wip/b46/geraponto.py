"""Monta pontos46.txt: parte de quem mandava em cada cidade em 1650 (base1650.txt, tirado de ../bloco1650/pontos45.txt), troca a facção
nas que mudaram de mão em 1635-1649 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1635,1649
FORA={'nholl','esc','irl','dinam','liv','pomo','cabo'}   # sem divisão neste período ou refeitas abaixo
base=[]
for l in open('base1650.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1650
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
    """'anos fac, anos fac' para todas as cidades da região que em 1650 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1650
muda('ao','1635-1649 x: Saint-Louis')
# Polônia-Lituânia: a Ucrânia de Khmelnytsky só a partir de 1648; Trubchevsk passou à Rússia em 1645
tudo('les','h','1635-1647 p')
muda('les','1635-1644 p: Trubchevsk')
# Hungria: os sete condados da Alta Hungria com Jorge Rákóczi em 1644-1647 (paz de Linz, dezembro de 1645); Klis veneziana desde março de 1648
muda('tran','1644-1647 t: Košice;Rožňava;Tokaj;Sárospatak;Szerencs;Ónod;Miskolc;Moldava;Trebišov;Michalovce;Nyíregyháza;Kisvárda;Mukachevo;Svaliava;Berehove;Satu Mare;Carei;Mátészalka')
muda('hung','1635-1647 o: Klis')
# Ceilão: Batticaloa (maio de 1638) e Trincomalee (1639) tomadas pelos holandeses e entregues a Kandy; Galle em março de 1640; Negombo em janeiro de 1644
muda('ceilao',"""1635-1637 p: Batticaloa;Kalmunai
1638-1649 k: Batticaloa;Kalmunai
1635-1638 p: Trincomalee
1639-1649 k: Trincomalee
1635-1649 k: Pottuvil;Vavuniya;Hambantota;Tissamaharama
1635-1639 p: Galle;Matara;Akuressa
1635-1643 p: Negombo;Chilaw
1635-1649 p: Puttalam;Jaffna;Kilinochchi;Mullaitivu""")
# Afeganistão: Kandahar mogol de 1638 a fevereiro de 1649
muda('afeg','1638-1648 mg: Kandahar;Qalat;Spin Boldak;Tarinkot;Musa Qala;Panjwayi;Lashkar Gah')
# Índia: fim de Ahmadnagar (1636), Bijapur e Golconda avançam sobre os restos de Vijayanagara e os naiaques
_ind={x.split('@')[0].split('#')[0] for r,cc,f,x in base if r=='india'}
def mi(an,f,c):
    c=[x for x in c.split(';')]; fal=[x for x in c if x not in _ind]; fal and print('india: fora da base',fal); muda('india',f"{an} {f}: {';'.join(x for x in c if x in _ind)}")
mi('1635-1645','bj','Pune;Baramati'); mi('1635','an','Alibag Sul;Nashik')
mi('1635-1637','vj','Bangalore;Kolar;Savandurga;Hosur;Krishnagiri;Dharmapuri;Tirupattur;Chikballapur;Tumkur;Penukonda;Hiriyur;Sira')
mi('1635-1648','gi','Gingee;Tiruvannamalai;Villupuram;Vriddhachalam;Cuddalore'); mi('1635-1645','vj','Chingleput;Chittoor;Tirupati;Arcot'); mi('1635-1641','vj','Nellore;Kavali')
mi('1635-1649','vj','Gurramkonda;Madanapalle;Cuddapah;Jammalamadugu;Proddatur'); mi('1635-1639','vj','Madras'); mi('1635-1641','na','Satyamangalam;Erode;Bhavani;Coimbatore;Pollachi;Karur;Dharapuram')
linha('india','IN',"""an 1635, bj 1636-1649: Kalyan@19.35,73.2;Mahad@18.08,73.42
an 1635, mg 1636-1649: Junnar@19.21,73.88;Sangamner@19.57,74.21;Trimbak@19.93,73.53;Jawhar@19.91,73.23
bl 1635-1637, mg 1638-1649: Satana@20.6,74.2;Mulher@20.77,74.06;Kalwan@20.49,74.03""")
# Catalunha: revolta em junho de 1640; Tarragona, Tortosa e Roses com o rei da Espanha; Lérida francesa de 1642 a julho de 1644; Tortosa de julho de 1648 a 1650
muda('cat',"""1635-1639 e: Barcelona;Girona;Figueres;Palamós;Hostalric;Vic;Olot;Ripoll;Berga;Puigcerdà;La Seu d'Urgell;Solsona;Granollers;Manresa
1635-1644 e: Roses
1640-1649 f: Vilafranca;Igualada;Cervera;Tàrrega;Tremp Oeste;Castelló d'Empúries
1640-1643 f: Lleida
1640-1643 f: Balaguer
1645-1649 f: Balaguer
1640-1649 f: Flix;Falset
1640-1649 f: Valls
1648-1649 f: Tortosa""")
linha('cat','ES',"""e 1635-1641, f 1642, e 1643-1649: Monzón@41.91,0.19
e 1635-1649: Reus@41.16,1.11;Barbastro@42.04,0.12;Alcanyís@41.05,0.1;Morella@40.62,0.1;Cambrils@41.07,1.06""")
# Fronteira norte da França: praça a praça
muda('belg',"""1635-1643 p: Gravelines
1635-1644 p: Mardyck
1635-1645 p: Dunkerque
1635-1645 p: Bergues
1635-1644 p: Bourbourg;Béthune;Lillers
1645-1649 o: Saint-Venant
1635-1639 p: Arras
1635-1646 p: Lens
1648-1649 o: Lens
1635-1638 p: Hesdin
1635-1640 p: Bapaume
1637-1646 o: Landrecies
1645-1646 o: Armentières
1645-1646 o: Cassel""")
muda('belg','''1635-1639 p: Saint-Pol
1635-1638 p: Frévent;Auxi''')
# Marrocos: Dila só domina o norte depois de vencer al-Ayachi (abril de 1641)
muda('mar',"""1635-1640 y: Salé;Rabat;Ksar el-Kebir;Ouezzane;Tétouan;Chefchaouen;Meknès;Taza;Al Hoceima Sul;Guercif;Nador Sul
1635-1640 fz: Fès;Sefrou""")
# ---- Guerra civil inglesa: quem tinha a cidade em 31 de dezembro (r = rei, p = Parlamento); em 1640 os escoceses ocupavam o norte
linha('ing','GB',"""p 1642-1645: Londres@51.51,-0.13;Cambridge@52.2,0.12;Norwich@52.63,1.3;Ipswich@52.06,1.16;Colchester@51.89,0.9;Hull@53.74,-0.34;Boston@52.98,-0.02;Bedford@52.14,-0.47;Northampton@52.24,-0.9;Coventry@52.41,-1.51;Warwick@52.28,-1.58;Leicester@52.64,-1.13;Derby@52.92,-1.48;Nottingham@52.95,-1.15;Manchester@53.48,-2.24;Gloucester@51.86,-2.24;Portsmouth@50.8,-1.09;Southampton@50.9,-1.4;Chichester@50.84,-0.78;Hastings@50.86,0.57;Dover@51.13,1.31;Canterbury@51.28,1.08;Lyme Regis@50.73,-2.94;Poole@50.72,-1.98;Plymouth@50.38,-4.14;Pembroke@51.67,-4.91;Windsor@51.48,-0.61;Aylesbury@51.82,-0.81;Buckingham@52.0,-0.99;Bolton@53.58,-2.43;King's Lynn@52.75,0.4;Lowestoft@52.47,1.74;Newport IoW@50.7,-1.29;Guildford@51.24,-0.57
r 1642-1645: Oxford@51.75,-1.26;Banbury@52.06,-1.34;Wallingford@51.6,-1.12;Worcester@52.19,-2.22;Newark@53.08,-0.81;Chester@53.19,-2.89;Ludlow@52.37,-2.72;Lichfield@52.68,-1.83;Raglan@51.77,-2.85;Caernarfon@53.14,-4.27;Conwy@53.28,-3.83;Denbigh@53.18,-3.42;Harlech@52.86,-4.11;Holyhead@53.31,-4.63;Truro@50.26,-5.05;Bodmin@50.47,-4.72;Penzance@50.12,-5.54;Launceston@50.64,-4.36;Bude@50.83,-4.54;Dolgellau@52.74,-3.88
r 1642-1644, p 1645: Shrewsbury@52.71,-2.75;Hereford@52.06,-2.72;Monmouth@51.81,-2.72;Cardiff@51.48,-3.18;Swansea@51.62,-3.94;Brecon@51.95,-3.39;Carmarthen@51.86,-4.31;Llandrindod@52.24,-3.38;Builth@52.15,-3.4;Carlisle@54.9,-2.93;Pontefract@53.69,-1.31;Bridgwater@51.13,-3.0
r 1642-1643, p 1644-1645: York@53.96,-1.08;Newcastle@54.97,-1.61;Durham@54.78,-1.57;Alnwick@55.41,-1.71;Hexham@54.97,-2.1;Darlington@54.52,-1.55;Ripon@54.14,-1.52;Thirsk@54.23,-1.34;Kendal@54.33,-2.75;Richmond Yorks@54.4,-1.74;Newtown@52.51,-3.31;Welshpool@52.66,-3.15;Penrith@54.66,-2.75;Whitby@54.49,-0.61;Workington@54.64,-3.54
r 1642-1644, p 1645: Scarborough@54.28,-0.4;Aberystwyth@52.41,-4.08
r 1642, p 1643-1645: Preston@53.76,-2.7;Lancaster@54.05,-2.8;Wigan@53.55,-2.63;Stafford@52.81,-2.12
r 1642-1643, p 1644-1645: Haverfordwest@51.8,-4.97;Liverpool@53.41,-2.98
p 1642, r 1643, p 1644-1645: Leeds@53.8,-1.55;Bradford@53.8,-1.75;Halifax@53.72,-1.86;Doncaster@53.52,-1.13;Sheffield@53.38,-1.47;Dorchester@50.72,-2.44;Weymouth@50.61,-2.45;Taunton@51.02,-3.1
p 1642, r 1643-1644, p 1645: Bristol@51.45,-2.59;Bath@51.38,-2.36;Devizes@51.35,-1.99;Winchester@51.06,-1.31;Yeovil@50.94,-2.63;Sherborne@50.95,-2.51;Tiverton@50.9,-3.49;Cirencester@51.72,-1.97;Minehead@51.2,-3.48
r 1642-1644, p 1645: Marlborough@51.42,-1.73
r 1642-1643, p 1644-1645: Reading@51.45,-0.97;Abingdon@51.67,-1.28
p 1642, r 1643-1645: Exeter@50.72,-3.53;Barnstaple@51.08,-4.06;Bideford@51.02,-4.21;Dartmouth@50.35,-3.58;Okehampton@50.74,-4.0;Donnington@51.42,-1.34
p 1642-1645: Lincoln@53.23,-0.54;Grimsby@53.57,-0.08;Skegness@53.14,0.34;Beverley@53.84,-0.43;Salisbury@51.07,-1.8;Nantwich@53.07,-2.52;Matlock@53.14,-1.55;Stockport@53.41,-2.16
s 1640: Newcastle@54.97,-1.61;Durham@54.78,-1.57;Alnwick@55.41,-1.71;Hexham@54.97,-2.1;Morpeth@55.17,-1.69;Sunderland@54.91,-1.38
p 1640: Darlington@54.52,-1.55;Carlisle@54.9,-2.93;Penrith@54.66,-2.75;Haltwhistle@54.97,-2.46;Berwick@55.77,-2.0;Hartlepool@54.69,-1.21;Alston@54.81,-2.44;York@53.96,-1.08""")
# Irlanda: rebelião do Ulster (outubro de 1641), confederados de Kilkenny (1642-1648) e a chegada de Cromwell (agosto de 1649)
linha('irl','IE,GB',"""d 1641-1648, i 1649: Dublin@53.35,-6.26;Belfast@54.6,-5.93;Carrickfergus@54.71,-5.81;Derry@55.0,-7.32;Coleraine@55.13,-6.67;Cork@51.9,-8.47;Youghal@51.95,-7.85;Kinsale@51.71,-8.53;Bandon@51.75,-8.74;Drogheda@53.72,-6.35;Trim@53.55,-6.79;Larne@54.85,-5.82;Lisburn@54.51,-6.04;Bray@53.2,-6.1;Ballymena@54.86,-6.28;Naas@53.22,-6.66
d 1641-1649: Enniskillen@54.35,-7.64;Letterkenny Oeste@54.95,-7.9
k 1641, d 1642-1648, i 1649: Dundalk@54.0,-6.4;Newry@54.18,-6.34;Downpatrick@54.33,-5.72
k 1641-1649: Dungannon@54.51,-6.77;Armagh@54.35,-6.65;Cavan@53.99,-7.36;Monaghan@54.25,-6.97;Omagh@54.6,-7.3;Longford@53.73,-7.79
d 1641, k 1642-1648, i 1649: Wexford@52.34,-6.46;New Ross@52.4,-6.94;Enniscorthy@52.5,-6.57;Gorey@52.68,-6.29
d 1641, k 1642-1649: Kilkenny@52.65,-7.25;Waterford@52.26,-7.11;Clonmel@52.36,-7.7;Carlow@52.84,-6.93;Limerick@52.66,-8.62;Galway@53.27,-9.05;Athlone@53.42,-7.94;Ennis@52.84,-8.98;Tuam@53.51,-8.85;Clifden@53.49,-10.02;Castlebar@53.85,-9.3;Belmullet@54.22,-9.99;Ballina@54.12,-9.16;Sligo@54.27,-8.48;Roscommon@53.63,-8.19;Killarney@52.06,-9.51;Tralee@52.27,-9.7;Kenmare@51.88,-9.58;Nenagh Oeste@52.86,-8.3;Cahir@52.37,-7.93;Tullamore@53.27,-7.49;Portlaoise@53.03,-7.3;Mullingar@53.53,-7.34;Carrick-on-Shannon@53.95,-8.09;Kilrush@52.64,-9.48;Dungarvan@52.09,-7.62;Thurles@52.68,-7.8;Castletownbere@51.65,-9.91;Bundoran@54.48,-8.28;Dungloe@54.95,-8.36
d 1641-1645, k 1646-1649: Mallow@52.13,-8.64""")
# Dinamarca: Jutlândia ocupada pelos suecos em 1644 (guerra de Torstenson); Escânia, menos Malmö e Kristianstad
linha('dinam','DK',"""s 1644: Aalborg@57.05,9.92;Aarhus@56.16,10.2;Viborg@56.45,9.4;Ribe@55.33,8.76;Kolding@55.49,9.47;Randers@56.46,10.04;Horsens@55.86,9.85;Ringkøbing@56.09,8.24;Thisted@56.96,8.69;Hjørring@57.46,9.98;Esbjerg@55.47,8.45;Skagen@57.72,10.58;Vejle@55.71,9.54;Holstebro@56.36,8.62;Herning@56.14,8.98;Grenaa@56.41,10.88
d 1644: Odense@55.4,10.39;Copenhague@55.68,12.57;Middelfart@55.5,9.72;Kalundborg@55.68,11.09;Samsø@55.85,10.6;Nyborg@55.31,10.79;Slagelse@55.4,11.35;Bogense@55.57,10.09""")
linha('esca','SE',"""s 1644: Helsingborg@56.05,12.7;Landskrona@55.87,12.83;Lund@55.7,13.19;Ystad@55.43,13.82;Simrishamn@55.56,14.35;Hässleholm@56.16,13.77;Trelleborg@55.38,13.16;Ängelholm@56.24,12.86;Karlskrona@56.16,15.59;Ronneby@56.21,15.28;Halmstad@56.67,12.86;Varberg@57.11,12.25;Laholm@56.51,13.04;Sölvesborg@56.05,14.58
d 1644: Malmö@55.6,13.0;Kristianstad@56.03,14.16""")
# Brasil Holandês: do cabo de Santo Agostinho ao Rio Grande em 1635; São Francisco e Ceará em 1637; Sergipe e Maranhão em 1641 (Maranhão e Ceará perdidos em 1644); revolta de junho de 1645
linha('brh','BR',"""d 1635-1644: Recife@-8.05,-34.9;Olinda@-8.01,-34.86;Goiana@-7.56,-35.0;João Pessoa@-7.12,-34.86;Mamanguape@-6.84,-35.12;Natal@-5.79,-35.21;Canguaretama@-6.38,-35.13;Cabo@-8.29,-35.03;Igarassu@-7.83,-34.91;Sirinhaém@-8.59,-35.12;Itabaiana PB@-7.33,-35.33;Vitória PE@-8.13,-35.3;Ceará-Mirim@-5.63,-35.43
p 1635-1636, d 1637-1644: Porto Calvo@-9.05,-35.4;Maceió@-9.67,-35.74;Penedo@-10.29,-36.59;Marechal Deodoro@-9.71,-35.9;Coruripe@-10.13,-36.18;Barreiros@-8.82,-35.19
p 1635-1640, d 1641-1644: São Cristóvão@-11.01,-37.21;Aracaju@-10.91,-37.07;Itabaiana SE@-10.69,-37.43
p 1635-1636, d 1637-1643, p 1644: Fortaleza@-3.72,-38.54
p 1635-1640, d 1641-1643, p 1644: São Luís@-2.53,-44.3;Alcântara@-2.41,-44.41;Rosário@-2.94,-44.24;Itapecuru@-3.4,-44.36
p 1635-1644: Estância@-11.27,-37.44;Salvador@-12.97,-38.5;Caruaru@-8.28,-35.98;Campina Grande@-7.23,-35.88;Garanhuns@-8.89,-36.49;União dos Palmares@-9.16,-36.03;Palmeira dos Índios@-9.41,-36.63;Arapiraca@-9.75,-36.66;Macau@-5.11,-36.63;Assu@-5.58,-36.91;Santa Cruz RN@-6.23,-36.02;Simão Dias@-10.74,-37.81;Propriá@-10.21,-36.84;Lagarto@-10.92,-37.65;Mossoró@-5.19,-37.34;Aracati@-4.56,-37.77;Caucaia Oeste@-3.75,-38.95;Maranguape@-3.89,-38.69;Vargem Grande@-3.54,-43.92;Pinheiro@-2.52,-45.08;Chapadinha@-3.74,-43.36;Barreirinhas@-2.75,-42.83;Viana MA@-3.22,-45.0;Quixadá@-4.97,-39.02;João Câmara@-5.54,-35.82;Guarabira@-6.85,-35.49;Nova Cruz@-6.48,-35.43;Limoeiro@-7.87,-35.45;Palmares PE@-8.68,-35.59;Bezerros@-8.23,-35.75""")
# Costa leste da América do Norte: vilas e fortes; o resto é dos povos indígenas
linha('nholl','US',"""n 1635-1649: New York@40.71,-74.0;Albany@42.65,-73.75
l 1635-1638, n 1639-1649: Yonkers@40.93,-73.9;Flushing@40.76,-73.83;Jersey City@40.72,-74.05
i 1635-1649: Hudson@42.25,-73.79;Kingston@41.93,-74.0
l 1635-1637, v 1638-1649: Wilmington@39.74,-75.55
l 1635-1642, v 1643-1649: Chester@39.85,-75.36
l 1635-1649: New Castle@39.66,-75.56;Lewes@38.77,-75.14;Newark@40.74,-74.17;Elizabeth@40.66,-74.21;Middletown@40.39,-74.1;Burlington@40.07,-74.85;Salem NJ@39.57,-75.47;Trenton@40.22,-74.76;Philadelphia@39.95,-75.17;Allentown@40.6,-75.47;Easton@40.69,-75.21;Reading@40.34,-75.93;Port Jervis@41.38,-74.69;Atlantic City@39.36,-74.42;Stroudsburg@40.99,-75.2;Newton NJ@41.06,-74.75
u 1635-1649: Lancaster@40.04,-76.31;Harrisburg@40.27,-76.88;York@39.96,-76.73;Lewistown@40.6,-77.57;Elkton@39.61,-75.83
h 1635-1649: Schenectady@42.81,-73.94;Sunbury@40.86,-76.79;Williamsport@41.24,-77.0;Binghamton@42.1,-75.92;Utica@43.1,-75.23;Cooperstown@42.7,-74.92;Scranton@41.41,-75.66
e 1635-1649: Boston@42.36,-71.06;Salem@42.52,-70.9;Plymouth@41.96,-70.67;Ipswich@42.68,-70.84;Newbury@42.81,-70.88;Concord@42.46,-71.35;Portsmouth NH@43.07,-70.76;Dover NH@43.2,-70.87;York ME@43.16,-70.65;Biddeford@43.49,-70.45;Portland@43.66,-70.25;Bristol ME@43.89,-69.51;Jamestown@37.21,-76.78;Hampton@37.03,-76.35;Newport News@36.98,-76.43;Hopewell@37.3,-77.29;Cape Charles@37.27,-76.01;St Marys City@38.19,-76.43;Smithfield@36.98,-76.63;Exmore@37.53,-75.82
i 1635, e 1636-1649: Hartford@41.76,-72.67;Springfield@42.1,-72.59;Providence@41.82,-71.41;Norfolk@36.85,-76.29;Dedham@42.25,-71.17;Saybrook@41.29,-72.38
i 1635-1637, e 1638-1649: New Haven@41.31,-72.92;Sandwich@41.76,-70.49;Taunton@41.9,-71.09;Exeter@42.98,-70.95;Newport@41.49,-71.31;Williamsburg@37.27,-76.71
i 1635-1638, e 1639-1649: Barnstable@41.7,-70.3;Fairfield@41.14,-73.26
i 1635-1639, e 1640-1649: Southampton@40.88,-72.39;Haverhill@42.78,-71.08;Stamford@41.05,-73.54;Suffolk@36.73,-76.58
i 1635-1645, e 1646-1649: New London@41.36,-72.1
i 1635-1648, e 1649: Annapolis@38.98,-76.49
i 1635-1649: Danbury@41.4,-73.45;Pittsfield@42.45,-73.25;Baltimore@39.29,-76.61;Easton MD@38.77,-76.08;Salisbury@38.37,-75.6;Bennington@42.88,-73.2;Riverhead@40.92,-72.66;Worcester@42.26,-71.8;Fitchburg@42.58,-71.8;Willimantic@41.71,-72.21;Westerly@41.38,-71.83;Greenfield@42.59,-72.6;Keene@42.93,-72.28;Concord NH@43.21,-71.54;Rochester NH@43.3,-70.98;Lewiston@44.1,-70.21;Augusta@44.31,-69.78;Conway@43.98,-71.12;Rutland@43.61,-72.97;Burlington VT@44.48,-73.21;Bangor@44.8,-68.77;Farmington@44.67,-70.15;Nantucket@41.28,-70.1;New Bedford@41.64,-70.93;Cambridge MD@38.56,-76.08;Washington@38.91,-77.04;Frederick@39.41,-77.41;Fredericksburg@38.3,-77.46;Tappahannock@37.93,-76.86;Gloucester VA@37.41,-76.53;West Point@37.53,-76.8;Richmond@37.54,-77.44;Petersburg@37.23,-77.4;Charlottesville@38.03,-78.48;Farmville@37.3,-78.39;Emporia@36.69,-77.54;Lynchburg@37.41,-79.14;Staunton@38.15,-79.07;Warsaw VA@37.96,-76.76;Reedville@37.84,-76.28;Pocomoke@38.08,-75.57;Elizabeth City@36.29,-76.25;Edenton@36.06,-76.61;Greenville NC@35.61,-77.37;Raleigh@35.78,-78.64;Waldorf@38.62,-76.94;Hagerstown@39.64,-77.72;Winchester VA@39.18,-78.16;Roanoke@37.27,-79.94;Danville@36.59,-79.4;Rocky Mount@35.94,-77.79;Claremont@43.37,-72.35;Laconia@43.53,-71.47;Machias@44.71,-67.46;Ellsworth@44.54,-68.42;Skowhegan@44.76,-69.72""")
# Sibéria: cada forte russo no ano em que foi fundado
linha('sib','RU',"""r 1635-1649: Yeniseysk@58.45,92.17;Krasnoyarsk@56.01,92.87;Bratsk@56.15,101.63;Ust-Kut@56.79,105.77;Kirensk@57.78,108.11;Ilimsk@56.77,103.84;Yakutsk@62.03,129.73;Olyokminsk@60.37,120.42;Vilyuysk@63.75,121.63;Zhigansk@66.77,123.37;Turukhansk@65.8,87.96;Norilsk@69.35,88.2;Khatanga@71.98,102.47;Vanavara@60.34,102.28;Tura@64.28,100.22;Mirny@62.54,113.96;Vitim@59.45,112.56;Boguchany@58.38,97.45;Dudinka@69.4,86.18;Lensk@60.72,114.93;Pokrovsk@61.48,129.15;Amga@60.9,131.97
n 1635, r 1636-1649: Kansk@56.2,95.71;Taseyevo@57.21,94.9;Olenyok@68.5,112.45;Taymyr@74.5,100.0
n 1635-1637, r 1638-1649: Verkhoyansk@67.55,133.39;Kazachye@70.75,136.22;Aldan@58.61,125.39;Khandyga@62.65,135.57;Ust-Maya@60.42,134.54;Tiksi@71.64,128.87;Batagay@67.65,134.64
n 1635-1639, r 1640-1649: Zashiversk@67.45,142.6;Khonuu@66.45,143.22;Chokurdakh@70.62,147.9;Neryungri@56.66,124.72;Bodaybo@57.85,114.19;Belaya Gora@68.54,146.19
n 1635-1640, r 1641-1649: Verkholensk@54.11,105.58;Kachug@53.96,105.88;Zhigalovo@54.81,105.16;Oymyakon@63.46,142.79
n 1635-1642, r 1643-1649: Srednekolymsk@67.46,153.7;Zyryanka@65.74,150.89;Seymchan@62.93,152.39
n 1635-1643, r 1644-1649: Nizhnekolymsk@68.53,160.93;Chersky@68.75,161.33;Omolon@65.25,160.5
n 1635-1646, r 1647-1649: Verkhneangarsk@55.85,110.15;Nizhneangarsk@55.78,109.56;Okhotsk@59.36,143.2;Arka@60.1,142.3
n 1635-1647, r 1648-1649: Barguzin@53.62,109.63;Ust-Barguzin@53.41,109.03
n 1635-1648, r 1649: Anadyrsk@64.75,167.9;Markovo@64.68,170.41
n 1635-1649: Irkutsk@52.29,104.28;Tulun@54.56,100.58;Zima@53.92,102.05;Magadan@59.56,150.8;Ola@59.58,151.3;Ayan@56.46,138.17;Chumikan@54.71,135.31;Nelkan@57.66,136.15;Susuman@62.78,148.15;Omsukchan@62.52,155.8;Evensk@61.92,159.24;Nizhneudinsk@54.9,99.03;Tynda@55.15,124.72;Chara@56.91,118.26;Taksimo@56.33,114.89;Mama@58.31,112.9;Tommot@58.96,126.29;Bagdarin@54.44,113.6;Severobaikalsk Sul@54.6,108.3""")
o=open('pontos46.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1635-1649 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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

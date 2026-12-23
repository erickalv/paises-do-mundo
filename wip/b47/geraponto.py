"""Monta pontos47.txt: parte de quem mandava em cada cidade em 1635 (base1635.txt, tirado de ../bloco1635/pontos46.txt), troca a facção
nas que mudaram de mão em 1618-1634 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1618,1634
FORA={'cat','brh'}   # refeitas abaixo ou sem divisão neste período
base=[]
for l in open('base1635.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1635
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
    """'anos fac, anos fac' para todas as cidades da região que em 1635 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1635
# Rússia e Polônia-Lituânia: trégua de Deulino (11/12/1618) e a guerra de Smolensk (outubro de 1632 a fevereiro de 1634)
muda('les',"""1632 c: Dorogobuzh
1632-1633 c: Starodub;Pochep;Trubchevsk;Novhorod-Siverskyi;Roslavl;Nevel;Sebezh""")
linha('les','RU',"""p 1618-1631, c 1632-1634: Serpeisk@54.33,34.96
c 1618-1634: Mosalsk@54.49,34.98;Meshchovsk@54.32,35.28""")
# Livônia: Pärnu sueca desde agosto de 1617; Riga em setembro de 1621 e Valmiera em janeiro de 1622; o resto em 1625
linha('liv','EE,LV',"""s 1618-1624: Tallinn@59.44,24.75;Narva@59.38,28.19;Rakvere@59.35,26.36;Paide@58.89,25.56;Lihula@58.69,23.83;Haapsalu@58.94,23.54;Pärnu@58.39,24.5;Rapla@59.0,24.79;Jõhvi@59.36,27.42;Põltsamaa Norte@58.95,26.1
p 1618-1620, s 1621-1624: Riga@56.95,24.11;Jūrmala@56.97,23.77;Saulkrasti@57.26,24.41
p 1618-1621, s 1622-1624: Valmiera@57.54,25.42;Limbaži@57.51,24.71;Cēsis@57.31,25.27;Sigulda@57.15,24.85;Viljandi@58.36,25.6;Ainaži@57.86,24.36;Mustla@58.23,25.86
p 1618-1624: Tartu@58.38,26.72;Põltsamaa@58.65,25.97;Võru@57.84,27.02;Valga@57.78,26.05;Koknese@56.65,25.44;Madona@56.85,26.22;Gulbene@57.18,26.75;Alūksne@57.42,27.05;Balvi@57.13,27.27;Ogre@56.82,24.6;Räpina@58.1,27.46;Mustvee@58.85,26.94;Ērgļi@56.9,25.64;Smiltene@57.42,25.9;Otepää@58.06,26.5""")
# Prússia: a guerra de 1626-1629 e a trégua de Altmark (setembro de 1629)
linha('prus','PL,RU,LT',"""s 1626-1634: Elbląg@54.15,19.4;Braniewo@54.38,19.82;Tolkmicko@54.32,19.53;Baltiysk@54.65,19.9
d 1626-1628, s 1629-1634: Klaipėda@55.71,21.13
s 1626-1628, b 1629-1634: Malbork@54.04,19.03;Sztum@53.92,19.03;Nowy Dwór Gdański@54.21,19.12
s 1626-1628, p 1629-1634: Frombork@54.36,19.68;Tczew@54.09,18.79;Orneta@54.11,20.13
p 1626-1627, s 1628, p 1629-1634: Brodnica@53.26,19.4
d 1626-1627, s 1628, d 1629-1634: Kwidzyn@53.73,18.93
s 1626, p 1627-1634: Puck@54.72,18.41
p 1626-1634: Gdańsk@54.35,18.65;Gniew@53.83,18.82;Starogard@53.97,18.53;Grudziądz@53.48,18.75;Toruń@53.01,18.6;Chełmno@53.35,18.42;Lidzbark Warmiński@54.13,20.58;Olsztyn@53.78,20.48;Kościerzyna@54.12,17.98;Kartuzy@54.33,18.2;Wejherowo@54.6,18.23;Wąbrzeźno@53.28,18.95;Lipno@52.85,19.18;Rypin@53.07,19.41;Działdowo Sul@53.12,20.25;Dobre Miasto@53.99,20.4;Pieniężno@54.24,20.13;Kretinga@55.89,21.24;Żarnowiec@54.79,18.09;Lubawa@53.5,19.75;Nowe Miasto@53.42,19.59
d 1626-1634: Königsberg@54.71,20.51;Morąg@53.92,19.93;Ostróda@53.7,19.97;Pasłęk@54.06,19.66;Bartoszyce@54.25,20.81;Sovetsk@55.08,21.89;Mamonovo@54.46,19.94;Zelenogradsk@54.96,20.48;Šilutė@55.35,21.48;Iława@53.6,19.57;Prabuty@53.76,19.2;Svetlogorsk@54.94,20.15;Susz@53.72,19.34;Górowo Iławeckie@54.29,20.49;Priekulė@55.55,21.32;Nida@55.3,21.0;Svetly@54.68,20.13""")
# Hungria: Gabriel Bethlen em quase toda a Hungria Real em 1619 e 1620; sete condados da Alta Hungria de 1622 à sua morte (paz de Nikolsburg, 31/12/1621)
muda('hung','1618-1619 a: Vác')
_sete='Satu Mare;Carei;Mátészalka;Mukachevo;Svaliava;Berehove;Košice;Rožňava;Tokaj;Sárospatak;Szerencs;Ónod;Miskolc;Michalovce;Trebišov;Nyíregyháza;Kisvárda;Moldava'
muda('tran',f"""1619-1620 b: {_sete}
1621-1628 t: {_sete}
1619-1620 b: Fiľakovo;Salgótarján
1618-1634 t: Oradea;Marghita;Salonta;Beiuș;Ineu;Berettyóújfalu;Lugoj
1619-1620 b: Baia Mare;Banská Bystrica;Zvolen;Martin;Žilina;Trenčín;Bratislava;Nitra;Levice;Krupina;Prievidza;Brezno Oeste;Ružomberok;Levoča;Kežmarok;Poprad;Liptovský Mikuláš;Prešov;Uzhhorod;Humenné;Bardejov;Stropkov""")
linha('tran','SK,HU,AT,CZ',"""b 1619-1620: Trnava@48.38,17.59;Senica@48.68,17.37;Hlohovec@48.43,17.8;Nové Zámky@47.99,16.16#x""".replace(';Nové Zámky@47.99,16.16#x','')+"""
a 1619-1620: Komárno@47.76,18.13;Győr@47.68,17.63;Sopron@47.68,16.6;Mosonmagyaróvár@47.87,17.27;Tata@47.65,18.32;Šamorín Sul@47.93,17.35;Veszprém@47.09,17.91;Pápa@47.33,17.47""")
# Iraque: Kirkuk e Mossul também persas em 1624 (retomadas em 1625)
muda('basra','1624 pe: Kirkuk;Mosul')
# Afeganistão: Kandahar mogol de 1595 a junho de 1622
muda('afeg','1618-1621 mg: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')
# Ceilão: reino de Jaffna até junho de 1619; Trincomalee portuguesa desde 1624 e Batticaloa desde 1628
muda('ceilao',"""1618 jf: Jaffna;Kilinochchi;Mullaitivu
1618-1623 k: Trincomalee
1618-1627 k: Batticaloa;Kalmunai""")
# Índia: Ahmadnagar de Malik Ambar (os mogóis só tinham a cidade de Ahmadnagar, Khandesh e Berar), Bidar até 1619
_ind={x.split('@')[0].split('#')[0] for r,cc,f,x in base if r=='india'}
def mi(an,f,c):
    c=[x for x in c.split(';')]; fal=[x for x in c if x not in _ind]; fal and print('india: fora da base',fal); muda('india',f"{an} {f}: {';'.join(x for x in c if x in _ind)}")
muda('india','1618 bd: Bidar')
mi('1618-1623','vj','Kurnool')
mi('1618-1631','an','Aurangabad'); mi('1618-1630','an','Jalna;Osmanabad')
linha('india','IN','''an 1618-1631, mg 1632-1634: Paithan@19.48,75.38
an 1618-1632, mg 1633-1634: Daulatabad@19.94,75.21
an 1618-1630, mg 1631-1634: Beed@18.99,75.76;Parenda@18.27,75.46''')
muda('india','1618-1631 an: Pune;Baramati')
# Java: Surabaya e os aliados contra Mataram; Tuban cai em 1619, Madura em 1624, Surabaya em 1625; Batávia fundada em maio de 1619
muda('java',"""1618-1624 sb: Surabaya
1618-1623 sb: Sampang;Bangkalan;Sumenep
1618 sb: Tuban
1618 b: Jakarta
1618-1634 b: Bogor""")
linha('java','ID',"""sb 1618-1624, m 1625-1634: Gresik@-7.16,112.65;Sidoarjo@-7.45,112.72;Lamongan@-7.12,112.42""")
# Marrocos: Tafilete só é dos alauitas desde 1631
muda('mar','1618-1630 x: Rissani;Errachidia;Erfoud;Figuig;Bouarfa;Zagora;Oujda')
# Brasil Holandês: Olinda e Recife em fevereiro de 1630, Itamaracá em 1633, Rio Grande em dezembro de 1633, Paraíba em dezembro de 1634
linha('brh','BR',"""d 1630-1634: Recife@-8.05,-34.9;Olinda@-8.01,-34.86
p 1630-1632, d 1633-1634: Itamaracá@-7.75,-34.84;Igarassu@-7.83,-34.91
p 1630-1632, d 1633-1634: Natal@-5.79,-35.21;Ceará-Mirim@-5.63,-35.43;Canguaretama@-6.38,-35.13
p 1630-1633, d 1634: João Pessoa@-7.12,-34.86;Mamanguape@-6.84,-35.12
p 1630-1634: Goiana@-7.56,-35.0;Cabo@-8.29,-35.03;Sirinhaém@-8.59,-35.12;Itabaiana PB@-7.33,-35.33;Vitória PE@-8.13,-35.3;Jaboatão@-8.11,-35.02;São Lourenço@-8.0,-35.04;Paudalho@-7.9,-35.18;Itapissuma Oeste@-7.77,-35.0;Pedras de Fogo@-7.4,-35.12;Porto Calvo@-9.05,-35.4;Santa Cruz RN@-6.23,-36.02;Macau@-5.11,-36.63;Assu@-5.58,-36.91;Guarabira@-6.85,-35.49;Nova Cruz@-6.48,-35.43;João Câmara@-5.54,-35.82;Campina Grande@-7.23,-35.88;Caruaru@-8.28,-35.98""")
# América do Norte: Plymouth (1620), New Hampshire (1623), Salem (1626), Boston (1630), Maryland (1634); Fort Orange (1624) e Nova Amsterdã (1626)
_nh=[x.split('@')[0].split('#')[0] for r,cc,f,x in base if r=='nholl' and f=='e']; print('nholl e:',_nh)
muda('nholl',"""1618-1623 i: Albany
1618-1625 l: New York
1618-1619 i: Plymouth
1618-1622 i: Portsmouth NH;Dover NH
1618-1625 i: Salem
1618-1629 i: Boston
1618-1632 i: Ipswich
1618-1634 i: Newbury;Concord
1618-1630 i: York ME;Biddeford;Bristol ME
1618-1632 i: Portland
1618-1633 i: St Marys City
1618-1628 i: Smithfield
1618-1620 i: Exmore""")
# Sibéria: cada forte russo no ano em que foi fundado
muda('sib',"""1618 n: Yeniseysk
1618-1627 n: Krasnoyarsk;Boguchany
1618-1629 n: Ilimsk;Kirensk;Vanavara
1618-1630 n: Bratsk;Ust-Kut
1618-1631 n: Yakutsk;Pokrovsk;Amga;Zhigansk;Vitim;Lensk
1618-1633 n: Vilyuysk;Mirny
1618-1634 n: Olyokminsk
1618-1625 n: Khatanga
1618-1623 n: Tura""")
o=open('pontos47.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1618-1634 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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

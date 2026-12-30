"""Monta pontos72.txt: parte de quem mandava em cada cidade em 1025 (base1025.txt, tirado de ../bloco1025/pontos71.txt), troca a facção
nas que mudaram de mão em 1000-1024 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1000,1024
FORA=set()
base=[]
for l in open('base1025.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1025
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
    """'anos fac, anos fac' para todas as cidades da região que em 1025 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1025
# Gales: antes de Rhydderch ab Iestyn (1023) as mesmas cidades, com outros nomes (zonas72.py)
# Rus: Mstislav só toma Chernigov em 1024 (batalha de Listven); as cidades de Cherven da Rus até Boleslau I as tomar (1018); a Pomerélia polonesa até a revolta dos pomerânios (1005)
tudo('les','cg','1000-1023 kv, 1024 cg')
muda('les',"""1000-1017 kv, 1018-1024 b3: Chełm;Belz;Sokal;Przemyśl
1000-1004 b3, 1005-1024 pmr: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola""")
# Bálcãs: o Império Búlgaro de Samuel e dos sucessores até fevereiro de 1018; Vidin tomada em 1003, Skopje em 1004, Dirráquio em 1005; a Dóclea de Jovan Vladimir até 1016
muda('hung',"""1000-1017 bg_, 1018-1024 bz: Niš;Pirot;Vranje;Prizren;Kragujevac;Kruševac;Pristina;Kosovska Mitrovica;Zaječar;Belgrado;Zemun;Smederevo;Požarevac;Šabac;Lazarevac;Valjevo;Peć;Užice;Kraljevo;Novi Pazar;Prijepolje;Sremska Mitrovica
1000-1002 bg_, 1003-1024 bz: Negotin
1000-1015 du_, 1016-1017 bg_, 1018-1024 bz: Bileća;Metković;Nevesinje;Mostar;Trebinje;Nikšić;Podgorica;Kotor;Risan;Herceg Novi;Budva""")
muda('alb',"""1000-1017 bg_, 1018-1024 bz: Tirana;Librazhd;Elbasan;Burrel;Rrëshen;Berat;Gjirokastër;Korçë;Pogradec;Ohrid;Struga;Tetovo;Debar;Peshkopi;Kukës
1000-1004 bg_, 1005-1024 bz: Durrës;Krujë;Laç;Lushnjë;Fier;Vlorë
1000-1015 du_, 1016-1017 bg_, 1018-1024 bz: Shkodër;Lezhë""")
muda('bulg',"""1000-1003 bg_, 1004-1024 bz: Skopje;Kumanovo
1000-1017 bg_, 1018-1024 bz: Štip;Veles;Prilep;Bitola;Strumica;Gevgelija;Berovo;Pristina;Gjilan;Prizren;Kosovska Mitrovica;Sofia;Pernik;Kyustendil;Blagoevgrad;Dupnitsa;Botevgrad;Vratsa;Montana;Razlog;Kastoria;Florina;Konitsa;Ioannina;Metsovo
1000-1002 bg_, 1003-1024 bz: Vidin;Belogradchik;Lom;Kozloduy
1000-1013 bg_, 1014-1024 bz: Sandanski;Melnik;Petrich
1000-1014 bg_, 1015-1024 bz: Aridaia
1000 bg_, 1001-1024 bz: Pleven;Lovech;Veliko Tarnovo;Ruse;Pliska;Preslav;Varna;Silistra;Dobrich;Gabrovo;Edessa;Veria;Servia;Kozani Leste;Grevena;Katerini;Larissa;Trikala;Elassona;Karditsa;Farsala;Volos;Domokos""")
# Transilvânia de Gyula até Estêvão I a tomar (1003)
muda('tran','1000-1002 gy_, 1003-1024 h: Cluj;Dej;Bistrița;Târgu Mureș;Brașov;Sibiu;Făgăraș;Alba Iulia;Deva;Hațeg;Abrud;Miercurea Ciuc;Gheorgheni;Sfântu Gheorghe')
muda('hung','1000-1002 gy_, 1003-1024 h: Hațeg;Deva;Brad')
# Anatólia e Cáucaso: Vaspurakan até o rei a entregar a Bizâncio (1021); Dvin dos bagrátidas até 1022
muda('anat','1000-1020 vp_, 1021-1024 bz: Van;Başkale')
muda('cauc','1000-1021 arm_, 1022-1024 xg_: Yerevan;Ejmiatsin')
# Pérsia: Isfahan dos kakuyidas desde 1008; Hamadan de Shams al-Dawla e do filho até 1023; o Jibal curdo dos hasanuídas até 1014; o Sistão saffárida até 1002
muda('pers',"""1000-1007 ry_, 1008-1024 kk_: Isfahan;Kashan;Shahr-e Kord;Yazd
1000-1022 hm_, 1023-1024 kk_: Hamadan
1000-1013 hw_, 1014-1022 hm_, 1023-1024 kk_: Khorramabad
1000-1013 hw_, 1014-1024 an_: Kermanshah;Sanandaj
1000-1001 sf_, 1002-1024 gz: Nehbandan;Zabol""")
# Transoxiana: um só canato até Ali-Tigin tomar Bukhara (c. 1020)
tudo('tra','kk','1000-1019 kc_, 1020-1024 kk')
muda('tra','1000-1001 sf_, 1002-1024 gz: Farah;Delaram;Zaranj')
# Índia: os Hindu Xahis perdem Peshawar (novembro de 1001), Waihind (dezembro de 1008), Nandana (1014) e Lahore (1021) para Mahmud de Gázni; Multan ismaelita até 1010; os Ganga ocidentais em Talakad até 1004
muda('india',"""1000 hs_, 1001-1024 gz: Peshawar;Charsadda;Nowshera;Mardan;Hangu;Kohat;Bannu
1000-1007 hs_, 1008-1024 gz: Attock;Hasan Abdal;Haripur;Mianwali
1000-1013 hs_, 1014-1024 gz: Rawalpindi;Chakwal;Gujar Khan;Jhelum;Abbottabad;Mansehra
1000-1020 hs_, 1021-1024 gz: Lahore;Amritsar;Tarn Taran;Chiniot;Sialkot;Pathankot;Sheikhupura;Gujrat;Sahiwal;Pakpattan;Jalandhar;Hoshiarpur;Batala;Gurdaspur;Kapurthala;Phagwara;Gujranwala;Kasur
1000-1009 mu_, 1010-1024 gz: Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan;Bhakkar;Dera Ismail Khan
1000-1003 wg_, 1004-1024 cl_: Kolar;Chikballapur;Bangalore;Hosur;Savandurga;Seringapatam;Mysore;Kollegal;Gundlupet""")
# Ceilão: Mahinda V refugiado em Rohana até os Chola o prenderem (1017)
muda('ceilao','1000-1016 ro_, 1017-1024 co_: Kandy;Ratnapura;Kegalle;Kalutara;Horana;Gampaha;Negombo;Colombo;Badulla;Monaragala;Wellawaya;Bibile;Ampara Oeste;Tissamaharama;Pottuvil;Balangoda;Hambantota;Matara;Akuressa;Galle;Nuwara Eliya;Mahiyangana;Kalmunai')
# Magrebe: o centro com os ziridas até Hammad se declarar independente (1014); Ceuta e Tânger do califado até os hamúdidas (1013)
tudo('saara','hd_','1000-1013 zi_, 1014-1024 hd_')
tudo('mar','ce_','1000-1012 cc_, 1013-1024 ce_')
# Áden dos ziyádidas de Zabid até a queda (1018)
tudo('iem','mn_','1000-1017 nj_, 1018-1024 mn_')
o=open('pontos72.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1000-1024 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos72.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos72.txt').read().splitlines(); open('pontos72.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

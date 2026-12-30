"""Monta pontos68.txt: parte de quem mandava em cada cidade em 1125 (base1125.txt, tirado de ../bloco1125/pontos67.txt), troca a facção
nas que mudaram de mão em 1100-1124 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1100,1124
FORA=set()
base=[]
for l in open('base1125.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1125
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
    """'anos fac, anos fac' para todas as cidades da região que em 1125 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1125
# França: a Normandia de Roberto Curthose até Tinchebray (setembro de 1106), Bayeux e Caen de Henrique I desde 1105; o Maine de Elias de La Flèche até julho de 1110
muda('cem',"""1100-1104 rb_: Caen;Bayeux
1100-1105 rb_: Lisieux;Falaise;Bernay;Argentan;Alençon;Vire;Coutances;Avranches;Saint-Lô;Carentan;Valognes;Cherbourg;Louviers;Rouen;Montivilliers;Fécamp;Harfleur;Pont-Audemer;Neufchâtel-en-Bray;Gournay-en-Bray;Évreux;Gisors;Dieppe
1100-1109 me_: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe""")
# Gales: Ceredigion de Cadwgan ap Bleddyn até Henrique I a dar aos Clare (1110); Llandeilo só com a volta de Gruffydd ap Rhys (1116)
muda('gales',"""1100-1109 pm_: Cardigan;Tregaron;Aberystwyth
1100-1115 i: Llandeilo""")
# Rus: Sviatopolk II em Kiev, Turov e Volínia até abril de 1113; Pereiaslavl e Smolensk de Monômaco já antes; Minsk com Polotsk em 1100, de Gleb de 1101 a 1119 e de Monômaco depois; Polotsk indivisa até abril de 1101
# Polônia de Ladislau Herman até junho de 1102, partida entre Zbigniew e Boleslau III até 1106; a Pomerélia tomada de 1113 a 1119
muda('les',"""1100-1112 mo_: Poltava;Lubny;Myrhorod;Hadiach;Pereiaslav;Toropets;Zapadnaya Dvina;Nelidovo;Bely;Velizh;Krychaw;Mstsislaw;Safonovo;Dorogobuzh;Spas-Demensk;Vyazma;Roslavl;Yelnya;Smolensk;Krasny;Demidov
1100 pk_: Usvyaty;Vitebsk;Orsha;Surazh
1100 pk_, 1101-1118 mk, 1119-1124 kv: Babruysk;Mogilev;Shklow;Rahachow;Minsk;Barysaw;Talachyn;Bykhaw
1100-1115 pmr: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola
1100-1101 b3, 1102-1106 zb_, 1107-1124 b3: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łęczyca;Łowicz;Rawa;Warszawa;Ciechanów;Ostrołęka;Łomża;Płock;Toruń;Brodnica;Grudziądz;Sieradz;Piotrków;Wieluń;Kościan;Leszno;Międzyrzecz;Gniezno;Poznań;Kalisz;Konin""")
# Dalmácia: as cidades com os bizantinos só de nome até Colomano (1105); venezianas desde 1116; Split, Trogir e Šibenik com Estêvão II no fim de 1124
muda('hung',"""1100-1104 dl_, 1105-1115 h, 1116-1123 vz, 1124 h: Split;Trogir;Šibenik
1100-1104 dl_, 1105-1115 h, 1116-1124 vz: Zadar""")
# Anatólia: Malatya de Gabriel até 1101, danismêndida até 1105, de Rum até dezembro de 1124; Elbistan dos cruzados até 1104; Maraş de Tatul (bizantina) até 1104; Kaysun e Gargar armênias até 1116-1117; a planície da Cilícia ora de Antioquia, ora bizantina; Denizli bizantina desde 1119; Ani georgiana em 1124
muda('anat',"""1100 gm_, 1101-1105 dm_, 1106-1123 ru, 1124 dm_: Malatya;Darende
1100-1104 atq, 1105-1123 ru, 1124 dm_: Elbistan;Afşin;Göksun
1100-1103 bz, 1104-1124 ed_: Maraş
1100-1116 kg_, 1117-1124 ed_: Adıyaman;Kahta
1100 bz, 1101-1103 atq, 1104-1108 bz, 1109-1124 atq: Tarsus;Mersin;Adana
1100-1101 sj: Hasankeyf;Mardin;Viranşehir;Bingöl
1100-1112 cb_: Harput;Tunceli
1100-1118 ru, 1119-1124 bz: Denizli
1100-1123 sd_, 1124 ge: Ani;Digor""")
# Cáucaso: Caquétia e Herécia até 1104; Tashir-Dzoraget até 1118; o oeste do Xirvan de Davi IV em 1124
muda('cauc',"""1100-1102 siu: Kapan
1100-1103 ht_: Shaki;Zaqatala
1100-1117 td_: Ijevan
1124 ge: Shamakhi;Qabala""")
linha('cauc','AZ,AM,IR,RU,GE','td_ 1100-1117, ge 1118-1124: Vanadzor@40.81,44.49;Stepanavan@41.01,44.38')
# Índia: Vengi com vice-reis cholas até 1118; Gangavadi chola até Vishnuvardhana (1116); a Utkala dos somavamshis até 1114; Bengala ocidental dos palas; Kerala dos cheras até c. 1122
muda('india',"""1100-1115 cl_: Kolar;Seringapatam;Mysore;Kollegal;Gundlupet;Hosur;Bangalore;Savandurga;Chikballapur
1100-1113 sv_: Cuttack;Puri;Balasore;Baripada;Kendrapara;Keonjhar;Dhenkanal;Bhadrak;Angul;Nayagarh;Phulbani
1100-1124 pl_: Murshidabad;Birbhum;Krishnanagar;Midnapore;Burdwan;Bankura;Diamond Harbour;Calcutta;Khulna;Jessore""")
tudo('india','vw_','1100-1117 cl_, 1118-1124 vw_'); tudo('india','tc_','1100-1117 cl_, 1118-1124 tc_')
for f_ in ('co','zm','vn','kk'): tudo('india',f_,'1100-1121 ch_')
# Ceilão: Vijayabahu I com a ilha toda até 1110
for f_ in ('dk_','ro_'): tudo('ceilao',f_,'1100-1110 pn_, 1111-1124 '+f_)
# Alto Atlas: os almóadas em Tinmel desde c. 1123
muda('mar','1100-1122 av_, 1123-1124 al_: Tinmel')
o=open('pontos68.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1100-1124 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos68.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos68.txt').read().splitlines(); open('pontos68.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

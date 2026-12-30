"""Monta pontos73.txt: parte de quem mandava em cada cidade em 1000 (base1000.txt, tirado de ../bloco1000/pontos72.txt), troca a facção
nas que mudaram de mão em 975-999 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=975,999
FORA=set()
base=[]
for l in open('base1000.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1000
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
    """'anos fac, anos fac' para todas as cidades da região que em 1000 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1000
# Gales: o Powys com os reis de Gwynedd até Maredudd ab Owain juntar os três reinos (986)
muda('gales','975-985 go_, 986-999 dh_: Rhayader;Welshpool;Machynlleth;Llanidloes;Montgomery')
# França: Arras e o Artois do rei desde 966 até Hugo Capeto os devolver ao conde (c. 988)
muda('cem','975-987 v, 988-999 fl: Arras;Hesdin')
# Polônia e Rus: a Pequena Polônia da Boêmia até c. 990; as cidades de Cherven e Peremyshl tomadas por Vladimir aos lendianos em 981; os croatas brancos até a campanha de 992; Polotsk de Rogvolod até 978, dos filhos de Vladimir desde c. 989; os drevlianos de Oleg até 977
muda('les',"""975-989 be_, 990-999 b3: Kraków;Wieliczka;Bochnia;Oświęcim;Nowy Sącz
975-980 ln_, 981-999 kv: Chełm;Belz;Sokal;Przemyśl
975-991 hr_, 992-999 kv: Lviv;Berezhany;Ternopil;Chortkiv;Kolomyia;Sniatyn
975-976 ol_, 977-999 kv: Korosten;Ovruch;Olevsk;Zhytomyr;Zviahel""")
tudo('les','pk_','975-977 pr_, 978-988 kv, 989-999 pk_')
# Bálcãs: bizantinas a Ráscia (catepanato de Ras, 971-976) e a Bulgária oriental (até 976); Lárissa cai em 985, Véria, Sérvia, o Épiro e Dirráquio até 989
muda('hung','975 bz, 976-999 bg_: Kraljevo;Novi Pazar;Užice;Peć;Prijepolje')
muda('alb','975-988 bz, 989-999 bg_: Durrës;Krujë;Laç;Lushnjë;Fier;Vlorë;Gjirokastër')
muda('bulg',"""975 bz, 976-999 bg_: Pleven;Lovech;Veliko Tarnovo;Ruse;Pliska;Preslav;Varna;Silistra;Dobrich;Gabrovo
975-984 bz, 985-999 bg_: Larissa;Trikala;Elassona;Karditsa;Farsala;Volos;Domokos
975-988 bz, 989-999 bg_: Edessa;Veria;Servia;Kozani Leste;Grevena;Katerini;Konitsa;Ioannina;Metsovo""")
# Anatólia: Erzurum e o Basean emprestados a David III de Tao (979-1000), Manzikert e o norte do lago Van desde 993; Diyar Bakr dos hamdânidas de Mosul até 978, dos búyidas até 983, dos maruânidas depois; Harã e Edessa de Alepo até 990;
# as revoltas de Bardas Esclero (976-979) e de Bardas Focas (987-989), que tiveram quase toda a Anatólia
muda('anat',"""975-976 bz, 977-978 bs_, 979-999 tao_: Erzurum;Horasan;İspir
975-982 em_, 983-992 mw_, 993-999 tao_: Erciş;Ağrı
975-982 em_, 983-999 mw_: Bitlis
975-977 hm_, 978-982 by_, 983-999 mw_: Hasankeyf;Viranşehir;Mardin;Diyarbakır;Siirt;Cizre;Şırnak
975-977 hm_, 978-989 al_, 990-999 nu_: Urfa
975 bz, 976-978 bs_, 979-986 bz, 987-988 bp_, 989-999 bz: Malatya;Harput;Darende;Elbistan;Afşin;Göksun;Kayseri;Tunceli;Bingöl;Divriği;Kemah
975-999 bz: Üsküdar;Gebze;Şile""")
tudo('anat','bz','975-976 bz, 977-978 bs_, 979-986 bz, 987-988 bp_, 989-999 bz')
linha('anat','TR','tao_ 975-999: Oltu@40.55,41.99;Yusufeli@40.82,41.54;Tortum@40.30,41.55')
# Cáucaso e Azerbaijão: salaridas até os rauádidas os suplantarem (c. 981); Tashir dos reis de Ani até c. 979
A_='Tabriz;Ardabil;Khoy;Urmia;Ahar;Mahabad;Maragheh'
muda('pers','975-980 tr_, 981-999 rw_: '+A_)
muda('cauc',"""975-980 tr_, 981-999 rw_: Tabriz;Sarab;Marand;Ahar;Khoy;Salmas;Urmia;Maku;Mahabad;Ardabil;Maragheh;Nakhchivan;Julfa;Lankaran
975-978 arm_, 979-999 td_: Ijevan;Vanadzor;Stepanavan""")
# Mosul: hamdânidas até 978 e em 989, búyidas entre os dois, uqáilidas desde 990; Baçorá e o Cuzistão de Taj al-Dawla de 983 a 985
muda('basra',"""975-977 hm_, 978-988 bu_, 989 hm_, 990-999 uq_: Mosul;Zakho;Sinjar
975-977 hm_, 978-988 bu_, 989 hm_, 990-999 er_: Kirkuk;Erbil;Sulaymaniyah
975-982 bu_, 983-985 kz_, 986-999 bu_: Basra;Az Zubayr;Al-Qurnah;Al-Faw""")
# Pérsia: o Cuzistão com quem tinha Bagdá, salvo 983-988; Gorgan e o Tabaristão dos ziáridas até 981 e desde 998; Hamadan de Fakhr al-Dawla até 980; o Khorasan samânida até 999
muda('pers',"""975-982 bu_, 983-985 kz_, 986-988 fk_, 989-999 bu_: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful
975-980 zy_, 981-997 ry_, 998-999 zy_: Shahrud;Gorgan;Gonbad;Sari;Amol;Babol;Nowshahr""")
tudo('pers','gz','975-998 sm_, 999 gz')
# Transoxiana e Khorasan samânidas até 999; o Sir Dária dos caracânidas desde 996 e Isfijab desde 990; Kath dos afríguidas até 995; Balkh, o Tocaristão e Herat de Sabuktigin desde 994; Bust e Kandahar desde 978; Laghman dos Xahis até 988
muda('tra',"""975-998 sm_, 999 kc_: Bukhara;Karmana;Navoi;Olot;Uchquduq;Qarshi;Guzar;Samarkand;Shahrisabz;Panjakent;Jizzakh;Nurota
975-995 sm_, 996-999 kc_: Guliston;Tashkent;Chirchiq;Angren;Andijan;Osh;Namangan;Kokand;Khujand;Fergana;Isfara;Batken;Jalal-Abad;Suzak
975-989 sm_, 990-999 kc_: Shymkent;Sayram
975-994 af_, 995-999 kw: Khiva;Turtkul;Urgench
975-998 sm_, 999 gz: Merv;Serhetabad;Murghab;Ashgabat;Sarakhs;Quchan;Mashhad;Hisar;Bokhtar;Kulob
975-993 sm_, 994-999 gz: Kerki;Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Taloqan;Kunduz;Khost wa Fereng;Baghlan;Balkh;Mazar-i-Sharif;Khulm;Aybak;Maymana;Sheberghan;Andkhoy;Termez Leste
975-977 bt_, 978-999 gz: Kandahar;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi
975-987 hs_, 988-999 gz: Jalalabad;Mehtar Lam;Asadabad Sul;Khost""")
# Índia: Gwalior dos Pratiharas até Vajradaman (c. 977); a Bengala do norte e do oeste dos Camboja-Palas até Mahipala I (c. 988)
muda('india',"""975-976 gp_, 977-999 kc_: Gwalior;Bhind;Morena;Shivpuri
975-987 kj_, 988-999 pl_: Birbhum;Burdwan;Bankura;Midnapore;Murshidabad;Rajshahi;Dinajpur;Malda;Bogra;Pabna""")
# Ceilão: a ilha inteira de Anuradhapura até a invasão de Rajaraja I (993)
tudo('ceilao','co_','975-992 an_, 993-999 co_'); tudo('ceilao','ro_','975-992 an_, 993-999 ro_')
# Magrebe: Fez de Córdoba (974-979 e desde 984), tomada por Buluggin entre as duas, capital de Ziri ibn Atiyya desde 987; Sijilmassa dos midráridas até 976; Tlemcen com os ziridas até 991; Trípoli dos fatímidas até 977, dos ziridas até 1001
tudo('mar','mf_','975-978 cc_, 979-983 zi_, 984-986 cc_, 987-999 mf_'); tudo('mar','sj_','975 mi_, 976-999 sj_'); tudo('mar','mz_','975-978 cc_, 979-983 zi_, 984-990 cc_, 991-999 mz_')
tudo('saara','mz_','975-990 zi_, 991-999 mz_'); tudo('fezzan','mt_','975-976 ft_, 977-999 zi_')
# China: os Tang do Sul até a queda de Nanquim (1º de janeiro de 976); Wuyue e Qingyuan entregues aos Song em 978, os Han do Norte conquistados em 979
muda('china',"""975 st_, 976-999 yu: Nanjing;Xuancheng;Huangshan;Jiujiang;Nanchang;Jingdezhen;Shangrao;Fuzhou JX;Ji'an;Ganzhou;Yichun;Nanping
975-977 wy_, 978-999 yu: Hangzhou;Shaoxing;Jiaxing;Huzhou-leste;Suzhou;Shanghai;Ningbo;Taizhou ZJ;Wenzhou;Jinhua;Jiande;Quzhou;Lishui;Zhuji;Changxing;Fuzhou
975-977 qy_, 978-999 yu: Quanzhou;Zhangzhou
975-978 nh_, 979-999 yu: Taiyuan""")
linha('china','CN','nh_ 975-978, yu 979-999: Xinzhou@38.41,112.73;Lishi@37.52,111.14;Fenyang@37.26,111.78;Yuci@37.68,112.75')
o=open('pontos73.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 975-999 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos73.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos73.txt').read().splitlines(); open('pontos73.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

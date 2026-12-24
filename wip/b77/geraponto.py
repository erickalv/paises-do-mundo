"""Monta pontos77.txt: parte de quem mandava em cada cidade em 900 (base900.txt, tirado de ../bloco900/pontos76.txt), troca a facção
nas que mudaram de mão em 875-899 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point,Polygon
Y0,Y1=875,899
FORA=set()
base=[]
for l in open('base900.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 900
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
    """'anos fac, anos fac' para todas as cidades da região que em 900 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
def junta(reg,cc,txt):
    """como linha(), mas a cidade que já está na base só muda de facção"""
    B={x.split('@')[0].split('#')[0] for r,_,_,x in base if r==reg}
    for l in txt.strip().splitlines():
        h,c=l.strip().split(': ',1); v=c.split(';'); a=[x.split('@')[0] for x in v if x.split('@')[0] in B]; n=[x for x in v if x.split('@')[0] not in B]
        if n: linha(reg,cc,h+': '+';'.join(n))
        if a: muda(reg,', '.join(' '.join(t.split()[1:]+t.split()[:1]) for t in h.split(', '))+': '+';'.join(a))
# ---- o que era diferente de 900
# França: o Maine, Angers e a Borgonha de Ricardo (conde de Autun desde 880) ainda no reino, sem conde próprio de peso, até as datas de cada um
muda('cem',"""875-891 v, 892-899 me_: Le Mans;Mayenne;Mamers;Sablé-sur-Sarthe
875-897 v, 898-899 aj_: Cholet;Angers;Laval
875-879 v, 880-899 bg: Dijon;Autun;Chalon-sur-Saône;Beaune;Semur-en-Auxois;Avallon""")
# Bacia dos Cárpatos: os magiares só desde 895 (Etelköz antes); a Panônia franca de Kocel, de Arnulfo e de Braslav a oeste do Danúbio; a Grande Morávia ao norte; a planície do Tisza sem governo conhecido
PANO=Polygon([(15.9,46.2),(16.0,48.0),(17.1,48.0),(17.6,47.77),(18.7,47.83),(18.97,47.8),(19.06,47.4),(18.95,46.9),(18.85,46.3),(18.9,45.95),(18.3,45.75),(17.6,45.85),(16.9,46.25),(16.4,46.5)])
MORA=Polygon([(16.8,47.85),(17.6,47.78),(18.75,47.83),(19.0,47.95),(20.3,48.15),(21.4,48.3),(22.6,48.4),(22.6,49.6),(16.8,49.6)])
for r_ in ('hung','tran'):
    mudapol(r_,PANO,'875-899 pn_',{'h'}); mudapol(r_,MORA,'875-899 mv_',{'h'}); tudo(r_,'h','875-894 ti_, 895-899 h')
muda('hung',"875-899 pb_: Koprivnica;Križevci;Bjelovar;Sisak;Petrinja;Virovitica;Kostajnica;Pakrac;Daruvar")
# Rus: Oleg em Kiev desde 882; antes, Askold e Dir em Kiev, Rurik e Oleg no norte, drevlianos (até 883), severianos (até 884) e radimiches (até 885) à parte
muda('les',"""875-881 kr_, 882-899 kv: Toropets;Zapadnaya Dvina;Nelidovo;Bely;Velizh;Safonovo;Dorogobuzh;Spas-Demensk;Vyazma;Roslavl;Yelnya;Smolensk;Krasny;Demidov
875-881 kr_, 882-899 sm: Pustoshka;Nevel;Sebezh
875-884 rd_, 885-899 kv: Krychaw;Mstsislaw;Starodub;Mglin;Pochep;Zhizdra;Kirov
875-883 sv_, 884-899 kv: Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Sevsk;Kursk;Rylsk;Putyvl;Chernihiv;Trubchevsk;Karachev;Bryansk;Sumy;Poltava;Lubny;Myrhorod;Hadiach
875-881 ka_, 882-899 kv: Pereiaslav
875-884 dl_, 885-899 kv: Mohyliv;Letychiv;Starokostiantyniv;Brest;Kobryn;Biała Podlaska;Sarny;Zbarazh;Ostroh;Rivne;Lutsk;Kovel;Volodymyr;Tulchyn;Yampil;Kalnyk;Vinnytsia;Bratslav;Haisyn;Khmilnyk;Kamianets-Podilskyi;Zhvanets;Khmelnytskyi;Medzhybizh;Bar;Sataniv
875-894 ek_, 895-899 cu: Uman;Chyhyryn;Kremenchuk
875-899 vs_: Oświęcim;Nowy Sącz;Kraków;Bochnia;Wieliczka""")
junta('les','PL,LT,LV,BY,UA,RU',"""ka_ 875-881, kv 882-899: Kyiv@50.45,30.52;Bila Tserkva@49.8,30.11;Lyubech@51.7,30.66;Vyshhorod@50.58,30.49;Kaniv@49.75,31.46
ka_ 875-881, kv 882-899: Korsun;Lysianka;Bohuslav;Zvenyhorodka;Stavyshche;Fastiv;Cherkasy
dr_ 875-882, kv 883-899: Berdychiv;Chudniv;Olevsk;Mazyr
dg_ 875-884, kv 885-899: Babruysk
rd_ 875-884, kv 885-899: Mogilev;Shklow;Rahachow;Bykhaw
kr_ 875-881, kv 882-899: Barysaw;Talachyn;Usvyaty;Surazh;Lepel;Hlybokaye;Haradok;Verkhnyadzvinsk;Serpeisk;Mosalsk;Meshchovsk
dl_ 875-884, kv 885-899: Białystok;Bielsk Podlaski;Tykocin
dr_ 875-882, kv 883-899: Korosten@50.95,28.64;Ovruch@51.32,28.8;Zhytomyr@50.25,28.66;Malyn@50.77,29.24;Zviahel@50.58,27.62;Chornobyl@51.27,30.22
rn_ 875-881, kv 882-899: Novgorod@58.52,31.28;Staraya Russa@57.99,31.36;Pskov@57.82,28.33;Kholm@57.15,31.18;Izborsk@57.71,27.86
kr_ 875-881, kv 882-899: Polotsk@55.49,28.78;Vitebsk@55.19,30.2;Orsha@54.51,30.43
rd_ 875-884, kv 885-899: Gomel@52.43,31.0
dg_ 875-884, kv 885-899: Minsk@53.9,27.56;Slutsk@53.03,27.55;Pinsk@52.11,26.1;Turau@52.07,27.74""")
# Cáucaso: os sajidas no Azerbaijão desde 889; Hereti reino desde 893
muda('cauc',"""875-888 ab_, 889-899 sj_: Tabriz;Sarab;Marand;Ahar;Khoy;Salmas;Urmia;Maku;Mahabad;Ardabil;Maragheh;Nakhchivan;Julfa;Lankaran;Ganja;Barda;Shamkir
875-892 sh0_, 893-899 ht_: Shaki;Zaqatala""")
# Anatólia: os paulicianos de Tefrique até 878; Diyar Bakr dos xaibânidas até 899; Antioquia e a fronteira síria dos tulúnidas de 878 a 898
muda('anat',"""875-877 pa_, 878-899 bz: Divriği;Kemah;Çemişgezek
875-898 sh_, 899 ab_: Diyarbakır;Silvan;Hasankeyf;Çermik;Siverek;Siirt
875-890 ab_, 891-894 hd_, 895-899 ab_: Mardin
875-877 ab_, 878-898 tu_, 899 ab_: Antakya;İskenderun;Kilis;Gaziantep""")
# Iraque e Pérsia: a revolta dos zanj até agosto de 883; os safáridas no Cuzistão até a morte de Ya'qub e em Fars até 887 e desde 889; os duláfidas de Isfahan e Karaj até janeiro de 898; os zaidas do Tabaristão
muda('basra',"""875-882 zj_, 883-899 ab_: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Al-Majar;Amarah
875-879 zj_, 880-899 ab_: Nasiriyah;Shatrah;Ali al-Gharbi""")
muda('pers',"""875-888 ab_, 889-899 sj_: Tabriz;Ardabil;Khoy;Urmia;Ahar;Mahabad;Maragheh
875-882 zj_, 883-899 ab_: Khorramshahr;Hoveyzeh
875 ab_, 876-878 sf_, 879-899 ab_: Ahvaz;Shushtar;Dezful
875-896 du_, 897-899 ab_: Isfahan;Kashan;Shahr-e Kord;Arak
875-886 sf_, 887-888 ab_, 889-899 sf_: Yasuj;Lar;Shiraz;Kazerun;Bushehr;Fasa;Abadeh;Neyriz;Behbahan
875-888 ab_, 889-891 rf_, 892-899 ab_: Tehran;Semnan;Damghan
875-881 sf_, 882-891 rf_, 892-899 sf_: Quchan;Bojnurd;Mashhad;Nishapur;Sabzevar;Torbat;Kashmar
875-899 sf_: Qaen;Birjand;Tabas;Gonabad
875-887 zd_, 888-890 rf_, 891-899 zd_: Sari;Amol;Babol;Nowshahr;Gorgan;Gonbad;Shahrud""")
muda('tra',"""875-885 sf_, 886-891 rf_, 892-899 sf_: Merv;Serhetabad;Murghab
875-881 sf_, 882-891 rf_, 892-899 sf_: Ashgabat;Sarakhs;Quchan;Mashhad
875-899 sf_: Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab
875-879 sf_, 880-899 gz: Panjshir;Kabul;Charikar
875-899 bj_: Taloqan;Kunduz;Khost wa Fereng;Baghlan;Balkh;Mazar-i-Sharif;Khulm;Aybak;Termez Leste;Maymana;Sheberghan;Andkhoy""")
# Índia: os Pallava até 897; os Chola em Thanjavur, no vale do Kaveri desde 885; Madurai já dos Pandya
muda('india',"""875-896 pa_, 897-899 cl_: Nellore;Kavali;Chittoor;Tirupati;Vellore;Chingleput;Arcot;Madras;Gingee;Tiruvannamalai;Villupuram;Tirupattur;Krishnagiri;Dharmapuri
875-879 pd, 880-884 pa_, 885-899 cl_: Tiruchirappalli;Pudukkottai;Perambalur;Karur;Namakkal""")
# Iêmen: o imame al-Hadi em Saada só desde 897
muda('iem',"""875-896 x, 897-899 z: Saada
875-896 sn_, 897-899 z: Amran;Hajjah;Thula;Kawkaban;Khamir""")
# China: o império Tang inteiro até a tomada de Chang'an (janeiro de 881), menos os três governos de Hebei, que já eram de pai para filho; depois os governadores. 'yu' = o fundo, a dinastia Tang
# as cidades de Shijiazhuang (Chengde, clã Wang desde 821) mudam só de nome
muda('china',"""875-882 yu, 883-899 ji_: Taiyuan;Xinzhou;Lishi;Fenyang;Yuci
875-877 yu, 878-879 dt_, 880-890 he_, 891-899 ji_: Datong
875-882 yu, 883-899 ji_: Changzhi
875-880 yu, 881-899 hz_: Linfen;Yuncheng
875-880 yu, 881-889 mf_, 890-897 ji_, 898-899 bi_: Handan;Xingtai
875-882 wh_, 883-887 wl_, 888-899 wb_: Liaocheng;Daming;Anyang
875-894 lu_, 895-899 ya_: Beijing;Tianjin;Tangshan;Hejian;Renqiu;Xiongxian;Bazhou
875-884 yu, 885-897 yc_, 898-899 ya_: Cangzhou;Dezhou
875-878 yu, 879-899 yw_: Baoding;Dingzhou
875-881 yu, 882-899 pq_: Weifang;Qingzhou;Yantai-oeste;Jiaozhou
875-880 yu, 881-882 hc_, 883-899 tc_: Xi'an
875-880 yu, 881 hc_, 882-899 tc_: Weinan
875-880 yu, 881-899 tc_: Shangluo
875-886 yu, 887-899 qi_: Baoji
875-898 yu, 899 qi_: Pingliang
875-889 yu, 890-899 qi_: Tianshui;Longnan;Fengxian
875-886 yu, 887-894 wx_, 895-898 yu, 899 qi_: Binxian;Qingyang
875-896 yu, 897-899 qi_: Yan'an;Fuxian
875-886 yu, 887-891 ys_, 892-899 qi_: Hanzhong;Guangyuan
875-884 yu, 885-890 cj_, 891-899 sh_: Chengdu;Leshan;Ya'an;Yibin
875-886 yu, 887-896 gy_, 897-899 sh_: Mianyang;Nanchong;Chongqing;Luzhou
875-896 yu, 897-899 sh_: Dazhou
875-883 yu, 884-887 qz_, 888-891 zd_, 892-899 zk_: Xiangyang;Suizhou;Jingmen
875-887 yu, 888-899 jn_: Jingzhou;Yichang;Shashi;Wanzhou;Fengjie;Fuling;Zigui
875-885 yu, 886-899 dh_: Wuhan Leste;Xianning;Wuhan;Hanyang
875-885 yu, 886-899 dn_: Yueyang
875-880 yu, 881-899 wp_: Changde;Jishou;Huaihua
875-880 yu, 881-895 hl_, 896-899 hn_: Changsha;Xiangtan;Zhuzhou;Yiyang;Loudi
875-880 yu, 881-897 hl_, 898-899 hn_: Hengyang;Yongzhou;Shaoyang;Chenzhou
875-899 yu: Guilin;Liuzhou;Hechi;Hezhou
875-881 yu, 882-899 jx_: Jiujiang;Nanchang;Yichun;Jingdezhen;Shangrao;Fuzhou JX;Ji'an
875-884 yu, 885-899 gz_: Ganzhou
875-885 yu, 886-899 mn_: Quanzhou;Zhangzhou
875-892 yu, 893-899 mn_: Fuzhou;Nanping
875-895 yu, 896-899 lg_: Shantou;Shaoguan;Zhanjiang;Nanning;Baise;Qinzhou;Maoming;Chaozhou;Meizhou;Yulin GX
875-895 yu, 896-899 sh2_: Guangzhou;Haikou;Sanya;Wuzhou;Zhaoqing;Huizhou;Danzhou
875-879 yu, 880-886 gp_, 887 yu, 888-891 sr_, 892-899 st_: Yangzhou;Gaoyou;Taizhou JS;Yancheng;Huai'an;Chuzhou
875-879 yu, 880-886 gp_, 887-899 st_: Hefei;Lu'an;Shouxian;Bengbu;Hexian;Anqing
875-879 yu, 880-885 gp_, 886-893 yu, 894-899 st_: Qichun;Huanggang
875-888 yu, 889-899 st_: Xuancheng;Huangshan;Ma'anshan;Chizhou
875-886 yu, 887-890 wy_, 891 sr_, 892-899 st_: Zhenjiang;Changzhou;Wuxi;Nanjing
875-886 yu, 887-889 wy_, 890-891 sr_, 892-895 wy_, 896-897 st_, 898-899 wy_: Suzhou
875-886 yu, 887-899 wy_: Huzhou-leste;Shanghai;Changxing;Hangzhou;Jiaxing;Jiande
875-879 yu, 880-885 lh_, 886-895 dg_, 896-899 wy_: Shaoxing;Ningbo;Taizhou ZJ;Zhuji;Jinhua;Quzhou
875-881 yu, 882-899 wz_: Wenzhou;Lishui
875-882 yu, 883-899 bi_: Kaifeng;Shangqiu;Bozhou
875-883 yu, 884-888 qz_, 889-899 bi_: Fuyang;Xinyang
875-884 yu, 885-886 qz_, 887-899 bi_: Zhengzhou;Luoyang;Nanyang;Jiaozuo
875-886 yu, 887-899 bi_: Jincheng
875-880 yu, 881-892 sp_, 893-899 bi_: Xuzhou;Suqian;Suzhou AH
875-881 yu, 882-896 zx_, 897-899 bi_: Heze;Puyang;Jinan
875-885 yu, 886-896 zx_, 897-899 bi_: Jining;Linyi""")
linha('china','CN',"""yu 875-883, qz_ 884-888, bi_ 889-899: Runan@33.0,114.36;Xuchang@34.03,113.85;Zhumadian@32.98,114.02""")
o=open('pontos77.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 875-899 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos77.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos77.txt').read().splitlines(); open('pontos77.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

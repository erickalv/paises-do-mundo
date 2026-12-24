"""Monta pontos58.txt: parte de quem mandava em cada cidade em 1375 (base1375.txt, tirado de ../bloco1375/pontos57.txt), troca a facção
nas que mudaram de mão em 1350-1374 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1350,1374
FORA=set()
base=[]
for l in open('base1375.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1375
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
    """'anos fac, anos fac' para todas as cidades da região que em 1375 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1375
# França: o Cotentin e Pont-Audemer de Navarra desde fevereiro de 1354 e Mantes até abril de 1364; a Aquitânia do tratado de Brétigny (1360), entregue em 1361 e perdida entre 1368 e 1374; Borgonha de Filipe de Rouvres até novembro de 1361 e de Filipe, o Ousado, desde setembro de 1363
muda('cem',"""1350-1353 v, 1354-1374 nv: Cherbourg;Valognes;Carentan;Avranches;Bernay;Pont-Audemer
1350-1363 nv: Mantes
1350-1360 fr: Arras;Hesdin
1350-1360 fr, 1361-1362 v, 1363-1374 b: Dijon;Autun;Chalon-sur-Saône;Beaune;Semur-en-Auxois;Avallon
1360-1368 e: Abbeville
1361-1371 e: Poitiers;Saintes;Angoulême
1361-1370 e: Limoges
1361-1368 e: Périgueux;Montauban;Auch
1361-1369 e: Agen;Condom;Tarbes""")
linha('cem','FR',"""v 1350-1360, e 1361-1371, v 1372-1374: Niort;Thouars;La Rochelle;Fontenay-le-Comte;Parthenay
v 1350-1360, e 1361-1374: Cognac
v 1350-1374: Nîmes@43.84,4.36;Alès@44.12,4.08;Montpellier@43.61,3.88;Béziers@43.34,3.22;Narbonne@43.18,3.0;Carcassonne@43.21,2.35;Le Puy-en-Velay@45.04,3.89;Uzès@44.01,4.42;Lodève@43.73,3.32;Saint-Affrique@43.96,2.89
v 1350-1360, e 1361-1368, v 1369-1374: Cahors;Figeac;Millau;Tulle;Brive-la-Gaillarde
v 1350-1360, e 1361-1367, v 1368-1374: Rodez
e 1350-1373, v 1374: La Réole
v 1350-1374: Toulouse;Albi;Castres;Aurillac;Guéret;Mende;Le Blanc;Saint-Flour;Cholet;Muret""")
# Rutênia de Casimiro III até 1370 (o governo de Vladislau de Opole começa em 1372); Belz, Chełm e Volodymyr dos lituanos até 1366 e desde 1370; Podólia, Kiev e Chernigov sob a Horda até a batalha das Águas Azuis (outono de 1362); Briansk até 1357; Płock de Casimiro III de 1351 a 1370
muda('les',"""1350-1371 p, 1372-1374 hg: Lviv;Przemyśl;Sniatyn;Kolomyia;Berezhany;Ternopil
1350-1365 l, 1366-1369 p: Belz;Sokal;Chełm
1350-1369 p: Wieluń
1351-1369 p: Płock
1350-1361 hd, 1362-1374 po: Kamianets-Podilskyi;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Letychiv;Zhvanets;Mohyliv;Khmilnyk;Haisyn
1350-1361 hd: Uman;Chyhyryn;Yampil;Tulchyn;Kharkiv;Sumy;Okhtyrka;Izium;Bohodukhiv;Kremenchuk;Poltava
1350-1361 kv: Kyiv;Bila Tserkva;Fastiv;Bohuslav;Korsun;Stavyshche;Lysianka;Zvenyhorodka;Ovruch;Korosten;Berdychiv;Zhytomyr;Pereiaslav;Lubny;Myrhorod;Hadiach
1350-1361 cg: Chernihiv;Hlukhiv;Nizhyn;Baturyn;Novhorod-Siverskyi;Sevsk;Kursk;Rylsk;Putyvl;Starodub
1350-1356 bk: Bryansk;Karachev;Mglin;Pochep""")
linha('les','PL,LT,LV,BY,UA,RU','l 1350-1365, p 1366-1369, l 1370-1374: Volodymyr@50.85,24.32')
# Bálcãs: o Império Sérvio de Estêvão Dušan e Uroš V até 1371; Zeta dos Balšić desde cerca de 1360; Altomanović em Užice e no interior da costa até 1373; Dalmácia de Veneza até 1357; Vidin da Bulgária até 1356 e da Hungria de 1365 a 1369
muda('hung',"""1350-1370 se: Smederevo;Lazarevac;Kragujevac;Kraljevo;Požarevac;Kruševac;Niš;Pirot;Novi Pazar;Pristina;Kosovska Mitrovica;Vranje;Kotor
1350-1366 se, 1367-1372 at: Valjevo;Užice;Prijepolje
1350-1370 se, 1371 mk: Prizren;Peć
1350-1359 se: Podgorica;Budva
1350-1366 se, 1367-1372 at: Bileća;Nikšić;Trebinje;Risan;Herceg Novi
1350-1355 bu, 1365-1368 h: Zaječar;Negotin
1350-1356 vz: Split;Trogir;Šibenik;Zadar;Nin""")
# Albânia: sérvia até a morte de Dušan (dezembro de 1355); Karl Thopia desde 1358 e em Durrës desde 1368 (antes dos Anjou); Valona de João Comneno e Alexandre até 1372; os Gropa e os Muzaka depois de 1371
muda('alb',"""1350-1357 se: Krujë;Laç;Tirana;Elbasan;Librazhd
1350-1367 an: Durrës
1350-1355 se, 1356-1371 va_: Berat;Vlorë;Fier;Lushnjë
1350-1359 se: Shkodër
1350-1357 se: Lezhë;Debar;Peshkopi;Kukës;Burrel;Rrëshen
1350-1370 se: Ohrid;Struga;Pogradec;Korçë;Tetovo
1350-1355 se, 1356-1366 ep: Gjirokastër""")
# Moreia: Corinto de Niccolò Acciaiuoli desde 1358
muda('mor','1350-1357 ac: Corinto')
# Anatólia: Ancara de Eretna até 1356; Antália do rei de Chipre de 1361 a maio de 1373; a Armênia da Cilícia sem Adana e Tarso desde 1359-1360 e só em Sis até abril de 1375; o leste dos chobânidas (até 1357) e dos jalaíridas
muda('anat',"""1350-1355 et: Ankara
1361-1372 cy: Antalya
1350-1358 cl, 1359-1374 mm: Adana;Tarsus;Mersin
1350-1374 cl: Kozan;Kadirli
1350-1358 cl: Pozantı
1350-1356 cb, 1357 hd, 1358-1373 jl: Erzurum;İspir;Van;Erciş;Kars;Ağrı;Iğdır;Horasan;Muş
1350-1360 et: Amasya""")
# Irã: os chobânidas em Tabriz até 1357, a Horda de Ouro por um ano e os jalaíridas desde 1358; Shiraz de Abu Ishaq Inju até 1353 e Isfahan até 1357; Togha Temür em Gorgan até dezembro de 1353
muda('pers',"""1350-1356 cb, 1357 hd: Tabriz;Ardabil;Maragheh;Khoy;Urmia;Ahar;Mahabad
1350-1356 cb: Hamadan;Zanjan;Qazvin;Tehran;Saveh;Qom;Arak
1350-1352 ij: Shiraz;Kazerun;Fasa;Neyriz;Abadeh;Yasuj;Behbahan;Bushehr
1350-1356 ij: Isfahan;Kashan;Shahr-e Kord
1350-1352 tt, 1353-1355 sb: Gorgan;Gonbad;Damghan;Shahrud;Semnan
1350-1374 gl: Firuzkuh""")
muda('cauc','1350-1356 cb: Zanjan'); tudo('cauc','jl','1350-1356 cb, 1357 hd')
muda('khor','1350-1352 tt, 1353-1355 sb: Damghan;Shahrud;Gorgan')
tudo('basra','qq','1350-1373 jl')
# Transoxiana e Afeganistão: os emires do ulus Chagatai até abril de 1370; Tughlugh Timur e Ilyas Khoja em Samarcanda de 1361 a 1363
tudo('afeg','sh','1350-1369 cg'); tudo('badk','sh','1350-1369 cg'); tudo('tra','sh','1350-1360 cg, 1361-1363 mo, 1364-1369 cg')
# Índia: Bengala reunida em 1352; Mithila dos Oiniwar desde 1353; os Soomra no Sind até 1351; Warangal de Kapaya Nayaka até 1368 e Hyderabad (Golconda) até 1364; os sambuvarayas até 1363; Tiruchirappalli e Thanjavur de Madurai até 1370; o delta do Godavari dos Reddi de Kondavidu
muda('india',"""1350-1351 sg: Dhaka;Comilla;Sylhet;Mymensingh;Noakhali;Chittagong;Barisal;Faridpur;Cox's Bazar
1350-1367 kn: Warangal;Khammam;Karimnagar;Nalgonda
1350-1363 kn: Hyderabad;Mahbubnagar
1350-1362 sb: Vellore;Arcot;Chingleput;Tiruvannamalai;Gingee;Villupuram;Madras;Cuddalore
1350-1370 md: Tiruchirappalli;Karur;Perambalur;Namakkal;Tirunelveli;Tenkasi;Kovilpatti;Tuticorin;Vriddhachalam""")
tudo('india','oi','1350-1352 tg'); tudo('india','sm','1350 so'); tudo('india','th','1350-1370 md'); tudo('india','rd','1350-1374 rk')
# Birmânia: Pinya e Sagaing até setembro de 1364
muda('birm','1350-1363 sg: Shwebo;Monywa;Gangaw'); tudo('birm','ra','1350-1363 pn')
# Magrebe: Tlemcen e Argel dos merínidas de 1352 a 1358 e em 1370-1371; Béjaïa de 1353 a 1358, Constantina em 1357-1358 e Túnis em 1357; Marraquexe só à parte desde 1374; Trípoli dos Banu Makki de 1355 a 1368
tudo('saara','zy','1352-1358 me, 1370-1371 me'); muda('saara','1353-1358 me: Béjaïa;Jijel;Akbou'); muda('saara','1357-1358 me: Constantine;Skikda;Annaba;Mila;Collo;El Milia;Sétif;Guelma')
muda('tun','1357 me: Tunis;Bizerte;Béja;Nabeul;Zaghouan;El Kef')
tudo('mar','mq','1350-1373 mr'); tudo('fezzan','bt','1355-1368 mk')
# China: o ano a ano das rebeliões (Transition from Yuan to Ming; artigos de cada chefe). so = Song dos Turbantes Vermelhos, tw = Tianwan, hn = Chen Han, xi = Xia, zs = Zhang Shicheng, fg = Fang Guozhen, zy = Zhu Yuanzhang (Ming desde 1368), yu = Yuan
linha('china','CN',"""yu 1350-1374: Kunming@25.04,102.71;Qujing@25.5,103.8;Zhaotong@27.34,103.72;Chuxiong@25.04,101.55;Xingyi@25.09,104.9;Bijie-oeste@27.1,104.7
yu 1350-1370, zy 1371-1374: Guiyang@26.65,106.63;Anshun@26.25,105.93;Kaili@26.57,107.98
yu 1350-1355, zy 1356-1374: Nanjing@32.06,118.8;Zhenjiang@32.2,119.45;Ma'anshan@31.67,118.5
yu 1350-1354, zy 1355-1374: Chuzhou@32.3,118.31;Hexian@31.72,118.36
yu 1350-1356, zy 1357-1374: Changzhou@31.78,119.96;Xuancheng@30.95,118.76;Huangshan@29.72,118.33;Yangzhou@32.39,119.42;Changxing@31.02,119.9;Chizhou@30.66,117.49
yu 1350-1357, zy 1358-1374: Jinhua@29.08,119.65;Jiande@29.48,119.28
yu 1350-1358, zy 1359-1374: Quzhou@28.94,118.87;Lishui@28.45,119.92;Zhuji@29.71,120.24
yu 1350-1355, zs 1356-1366, zy 1367-1374: Suzhou@31.3,120.6;Huzhou-leste@30.88,120.42;Shanghai@31.2,121.4;Wuxi@31.55,120.4
yu 1350-1352, zs 1353-1365, zy 1366-1374: Gaoyou@32.78,119.45;Taizhou JS@32.46,119.92;Yancheng@33.35,120.15
yu 1350-1357, zs 1358-1365, zy 1366-1374: Hangzhou@30.27,120.16;Shaoxing@30.0,120.58;Jiaxing@30.75,120.75;Huai'an@33.6,119.02;Xuzhou@34.26,117.2
yu 1350-1355, fg 1356-1366, zy 1367-1374: Ningbo@29.87,121.55;Taizhou ZJ@28.85,121.12;Wenzhou@28.0,120.67
yu 1350, tw 1351-1352, yu 1353-1354, tw 1355-1359, hn 1360-1363, zy 1364-1374: Qichun@30.23,115.43;Huanggang@30.45,114.87
yu 1350-1351, tw 1352, yu 1353-1354, tw 1355-1359, hn 1360-1363, zy 1364-1374: Wuhan@30.58,114.27;Xiantao@30.37,113.45;Jingzhou@30.33,112.24;Yueyang@29.36,113.12
yu 1350-1356, tw 1357-1359, hn 1360-1363, zy 1364-1374: Changsha@28.2,112.97;Changde@29.03,111.69;Xiangtan@27.83,112.93;Hengyang@26.9,112.6;Jishou@28.3,109.7
yu 1350-1357, tw 1358-1359, hn 1360, zy 1361-1374: Jiujiang@29.7,115.98;Anqing@30.53,117.05
yu 1350-1357, tw 1358-1359, hn 1360-1361, zy 1362-1374: Nanchang@28.68,115.88;Jingdezhen@29.29,117.2;Shangrao@28.45,117.94;Fuzhou JX@27.95,116.35
yu 1350-1357, tw 1358-1359, hn 1360-1363, zy 1364-1374: Ji'an@27.11,114.98;Ganzhou@25.85,114.93;Yichun@27.8,114.38
yu 1350-1356, tw 1357-1359, xi 1360-1370, zy 1371-1374: Chongqing@29.56,106.55;Luzhou@28.87,105.44;Wanzhou@30.81,108.4
yu 1350-1359, xi 1360-1370, zy 1371-1374: Chengdu@30.66,104.07;Nanchong@30.8,106.08;Leshan@29.56,103.76;Guangyuan@32.44,105.83;Mianyang@31.47,104.73;Zunyi@27.7,106.92;Kangding-leste@30.0,102.8
yu 1350-1354, so 1355-1362, zy 1363-1374: Fuyang@32.9,115.82;Shouxian@32.58,116.78
yu 1350-1354, so 1355-1358, yu 1359-1367, zy 1368-1374: Bozhou@33.85,115.78
yu 1350-1357, so 1358, yu 1359-1367, zy 1368-1374: Kaifeng@34.8,114.31;Shangqiu@34.42,115.65
yu 1350-1357, so 1358-1360, yu 1361-1366, zy 1367-1374: Jinan@36.65,117.0;Weifang@36.7,119.1;Linyi@35.05,118.35;Qingzhou@36.68,118.48;Yantai-oeste@37.45,120.8;Jiaozhou@36.28,120.0
yu 1350-1365, zy 1366-1374: Hefei@31.86,117.27;Suzhou AH@33.64,116.97
yu 1350-1367, zy 1368-1374: Zhengzhou@34.75,113.62;Luoyang@34.66,112.44;Nanyang@33.0,112.53;Xinyang@32.13,114.07;Beijing@39.9,116.4;Baoding@38.87,115.47;Shijiazhuang@38.04,114.5;Handan@36.62,114.49;Tianjin@39.13,117.2;Cangzhou@38.31,116.84;Dezhou@37.45,116.3;Liaocheng@36.45,115.98;Jining@35.41,116.58;Tangshan@39.63,118.18
yu 1350-1367, zy 1368-1374: Fuzhou@26.07,119.3;Quanzhou@24.9,118.6;Zhangzhou@24.51,117.65;Nanping@26.64,118.17;Shantou@23.4,116.6;Guangzhou@23.13,113.26;Shaoguan@24.8,113.6;Zhanjiang@21.27,110.36;Haikou@19.9,110.3;Sanya@18.35,109.3;Guilin@25.27,110.29;Liuzhou@24.33,109.41;Nanning@22.82,108.32;Wuzhou@23.48,111.28;Baise@23.9,106.62;Hechi@24.69,108.08
yu 1350-1368, zy 1369-1374: Taiyuan@37.87,112.55;Datong@40.09,113.3;Changzhi@36.19,113.11;Linfen@36.09,111.52;Yuncheng@35.03,111.0;Xi'an@34.27,108.95;Baoji@34.36,107.14;Yan'an@36.6,109.49;Hanzhong@33.07,107.02;Pingliang@35.54,106.66;Yulin SN@38.28,109.73
yu 1350-1369, zy 1370-1374: Lanzhou@36.06,103.8;Tianshui@34.58,105.72;Dingxi@35.58,104.62;Linxia@35.6,103.21""")
# África: Jolof separado do Mali desde cerca de 1360; Dongola da Makúria até cerca de 1365
tudo('ao','jol','1350-1359 mal'); muda('sud','1350-1364 dg: Dongola;Merowe')
# Fronteira da Lituânia antes de Algirdas avançar: Mstislavl, Krichev, Toropets e Bely de Smolensk até cerca de 1358; o alto Oka e Trubchevsk de Chernigov, a Podólia oriental da Horda e a margem do Dnieper de Kiev até 1362
muda('les','''1350-1358 sm: Mstsislaw;Krychaw;Toropets;Bely;Nelidovo;Zapadnaya Dvina;Velizh
1350-1361 cg: Serpeisk;Mosalsk;Meshchovsk;Zhizdra;Kirov;Trubchevsk
1350-1361 hd: Vinnytsia;Bratslav;Kalnyk;Starokostiantyniv
1350-1361 kv: Cherkasy;Kaniv;Chudniv''')
o=open('pontos58.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1350-1374 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos58.txt')   # acertos comuns a vários blocos

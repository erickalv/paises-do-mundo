"""Monta pontos59.txt: parte de quem mandava em cada cidade em 1350 (base1350.txt, tirado de ../bloco1350/pontos58.txt), troca a facção
nas que mudaram de mão em 1325-1349 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1325,1349
FORA=set()
base=[]
for l in open('base1350.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1350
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
    """'anos fac, anos fac' para todas as cidades da região que em 1350 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1350
# França: Évreux da rainha Joana II de Navarra vale como francês até 1349; Bergerac tomada por Derby em agosto de 1345 e La Réole em janeiro de 1346; Ponthieu do rei da Inglaterra até o confisco de 1337; Borgonha de Eudes IV até abril de 1349, com Artois desde janeiro de 1330
muda('cem',"""1325-1348 v: Mantes;Évreux
1325-1344 v: Bergerac
1325-1345 v: La Réole
1325-1336 pt: Abbeville
1325-1329 bg, 1330-1348 be: Dijon;Autun;Chalon-sur-Saône;Beaune;Semur-en-Auxois;Avallon
1325-1328 am, 1329 aj, 1330-1348 be: Arras;Hesdin""")
# Galícia e Volínia de Yuri II (Boleslau) até abril de 1340, de Dedko na Galícia até a tomada polonesa de 1349; Dobrzyń e Cujávia da Ordem de 1329 e 1332 até a paz de Kalisz (julho de 1343)
muda('les',"""1325-1328 p, 1329-1342 k: Rypin;Lipno;Dobrzyń
1325-1331 p, 1332-1342 k: Włocławek;Inowrocław;Gniewkowo;Bydgoszcz
1325-1339 gv, 1340-1348 dk: Lviv;Przemyśl;Sniatyn;Kolomyia;Berezhany;Ternopil;Chortkiv
1325-1339 gv: Belz;Sokal;Chełm;Volodymyr;Lutsk;Kovel;Rivne;Ostroh;Zbarazh;Zviahel;Sarny""")
# Croácia: Nelipić em Knin de 1322 até a rendição de 1345; Split veneziana desde 1327 e Nin desde 1329; Zadar rebelada contra Veneza em 1345-1346 (rendeu-se em dezembro de 1346); Hum sérvio até 1326; Belgrado e Mačva húngaras
muda('hung',"""1325-1344 ne: Knin;Drniš;Vrlika;Sinj;Trilj
1325-1326 h: Split
1325-1328 h: Nin
1345 h: Zadar
1325 se: Mostar;Nevesinje;Konjic;Metković;Duvno;Makarska;Omiš Leste;Vrgorac""")
# Albânia: o centro dos nobres vassalos dos Anjou até a conquista sérvia de 1343; Berat e Valona bizantinas até cerca de 1345; Ohrid e Pogradec até 1334; Gjirokastër até 1347
muda('alb',"""1325-1342 ab: Krujë;Laç;Tirana;Elbasan;Librazhd;Burrel;Rrëshen
1325-1344 bz: Berat;Vlorë;Fier;Lushnjë
1325-1333 bz: Ohrid;Struga;Pogradec;Korçë
1325-1347 bz: Gjirokastër""")
# Toscana: Massa Marittima livre até Siena a tomar em 1335
muda('siena','1325-1334 mm: Massa Marittima')
# Anatólia: Bursa otomana em 1326, Niceia em 1331, Nicomédia em 1337, Karesi anexado por volta de 1345; o resto sob os ilcãs até 1335; Eretna, os jalaíridas e os chobânidas depois; Dulkadir desde 1337
muda('anat',"""1325 bz: Bursa
1325-1330 bz: İznik
1325-1344 kr: Balıkesir;Bergama
1325-1335 il: Kayseri;Sivas;Tokat;Suşehri;Yozgat;Çorum;Şebinkarahisar;Amasya;Ankara
1325-1335 il, 1336-1337 jl: Erzurum;İspir;Van;Erciş;Kars;Ağrı;Iğdır;Horasan;Muş
1325-1335 il, 1336-1347 et: Erzincan;Kemah;Bayburt;Tercan
1325-1335 il: Cizre;Şırnak;Hakkari;Başkale;Bitlis
1325-1335 il, 1336-1339 et: Tunceli
1325-1335 il, 1336 et: Harput;Elbistan;Göksun;Afşin
1325-1336 mm: Maraş""")
linha('anat','TR',"""bz 1325-1336, ot 1337-1349: İzmit@40.77,29.92;Gebze@40.8,29.43
bz 1325-1349: Üsküdar@41.02,29.03;Şile@41.17,29.61""")
# Irã e Iraque: os ilcãs até a morte de Abu Said (novembro de 1335); os jalaíridas em Tabriz em 1336-1337 e só no Iraque desde 1338, os chobânidas no Azerbaijão desde julho de 1338; Injuídas em Shiraz desde 1336 e em Isfahan desde cerca de 1343; Muzafáridas em Yazd, com Kerman desde 1341; sarbadares desde 1337
muda('pers',"""1325-1335 il, 1336-1337 jl: Tabriz;Ardabil;Maragheh;Khoy;Urmia;Ahar;Mahabad;Hamadan;Zanjan;Qazvin;Tehran;Qom;Arak;Saveh
1325-1335 il: Kermanshah;Sanandaj;Hoveyzeh;Khorramshahr;Shiraz;Kazerun;Bushehr;Fasa;Abadeh;Yasuj;Behbahan;Neyriz;Semnan;Gorgan;Damghan;Shahrud;Gonbad;Mashhad;Quchan;Bojnurd;Yazd
1325-1335 il, 1336-1337 jl, 1338-1342 cb: Isfahan;Kashan;Shahr-e Kord
1325-1335 il, 1336-1340 kq: Kerman;Bam;Sirjan;Rafsanjan;Baft
1325-1335 il, 1336-1340 jl: Ahvaz;Shushtar;Dezful
1325-1335 il, 1336 tt: Nishapur;Sabzevar""")
tudo('cauc','cb','1325-1335 il, 1336-1337 jl'); tudo('cauc','sk','1325-1335 il'); tudo('basra','jl','1325-1335 il')
tudo('khor','jq','1325-1335 il'); tudo('khor','tt','1325-1335 il'); tudo('khor','sb','1325-1335 il, 1336 tt')
# Índia: Muhammad bin Tughluq no auge; os reinos que se separam: Madurai 1335, Vijayanagara e Warangal 1336, Bengala oriental 1338 e ocidental 1339, Bahmânidas em agosto de 1347; os Hoysalas até a morte de Ballala III (1342-1343); Kampili até 1327
tudo('india','hs','1325-1338 tg, 1339-1341 aa'); muda('india','1325-1339 x: Chittagong;Cox\'s Bazar'); tudo('india','sg','1325-1337 tg')
tudo('india','rk','1325-1329 tg'); tudo('india','kn','1325-1335 tg'); tudo('india','sb','1325-1336 tg'); tudo('india','md','1325-1334 tg'); tudo('india','bh_','1325-1346 tg'); tudo('india','kx','1325-1338 kr_')
muda('india',"""1325-1326 kp, 1327-1335 tg: Bellary;Koppal;Gajendragad;Adoni
1325-1342 hy_: Seringapatam;Kolar;Tumkur;Bangalore;Hosur;Savandurga;Chikballapur;Dharmapuri;Krishnagiri;Tirupattur""")
for f_ in ('my','kl','pk','na'): tudo('india',f_,'1325-1342 hy_')
tudo('india','sn','1325-1345 x')
for f_ in ('vj','sv','cd'): tudo('india',f_,'1325-1335 tg')
# Birmânia: Tavoy de Martaban; Mergui e Tenasserim de Suphannaphum, antes de Ayutthaya
muda('birm','1325-1349 hw: Dawei'); muda('birm','1325-1349 sp: Myeik;Tanintharyi')
# Ceilão: a corte em Kurunegala até 1341
tudo('ceilao','gp','1325-1340 kg')
# Magrebe: Abu al-Hasan toma Tlemcen e Argel em 1337 e Túnis em setembro de 1347; em 1348 perde quase tudo e em dezembro de 1349 sai de Túnis; Sijilmassa do irmão Abu Ali até 1333
tudo('saara','zy','1337-1347 me'); tudo('saara','h','1347 me'); tudo('tun','h','1347 me')
TR.update({k:[(1347,1348,'me')] for k in list(TR) if k[0]=='tun' and k[1] in ('Tunis','Bizerte','Nabeul','Zaghouan','Béja')})
muda('mar','1325-1332 sj: Rissani;Errachidia;Erfoud'); muda('mar','1325-1332 sj: Zagora')
# Etiópia: Ifat independente até a derrota de Sabr ad-Din em 1332
tudo('ch','if','1325-1331 ifi')
# Etiópia: Damot conquistado em 1316-17 e Bale em 1332 por Amda Seyon; Xoa dos Makhzumi anexada por Ifat em 1285 (só o leste, em Ankober)
muda('ch','1325-1331 bal: Goba;Ginir;Dodola;Asasa\n1325-1331 ifi: Ankober')
o=open('pontos59.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1325-1349 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos59.txt')   # acertos comuns a vários blocos

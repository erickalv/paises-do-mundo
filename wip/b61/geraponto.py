"""Monta pontos61.txt: parte de quem mandava em cada cidade em 1300 (base1300.txt, tirado de ../bloco1300/pontos60.txt), troca a facção
nas que mudaram de mão em 1275-1299 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1275,1299
FORA=set()
base=[]
for l in open('base1300.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1300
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
    """'anos fac, anos fac' para todas as cidades da região que em 1300 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1300
# França: Ponthieu inglesa só desde maio de 1279 (Leonor de Castela); a Guiena, ocupada de 1294 a 1303, tem nomes por ano em zonas61.py
muda('cem','1275-1278 v: Abbeville')
# Polônia partilhada: Cracóvia e Sandomierz (Boleslau V até dez/1279, Leszek, o Negro, até set/1288, Henrique IV até jun/1290, Venceslau II desde 1291); Grande Polônia de Przemysl II até fev/1296 e de Lokietek até 1299; Pomerélia de Mestwin II até dez/1294; Cujávia, Sieradz e Leczyca dos filhos de Casimiro
muda('les',"""1275-1294 pmr, 1295-1299 gp: Gdańsk;Puck;Kartuzy;Tczew;Chojnice;Starogard;Tuchola
1275-1299 gp: Poznań;Gniezno;Kalisz;Konin;Kościan;Leszno;Międzyrzecz;Wieluń
1275-1290 kp, 1291-1299 kv_: Kraków;Bochnia;Wieliczka;Nowy Sącz;Tarnów;Sandomierz;Kielce;Radom;Lublin;Rzeszów;Zamość;Łuków;Siedlce;Krosno
1275-1299 kj: Włocławek;Inowrocław;Gniewkowo;Bydgoszcz;Sieradz;Piotrków;Łęczyca;Dobrzyń;Lipno;Rypin
1275-1282 sud: Suwałki;Augustów;Ełk;Giżycko
1275-1277 pk1: Chernyakhovsk;Gusev;Sovetsk""")
linha('liv','LV','li 1275-1278 1290-1299, sg 1279-1289: Jelgava@56.65,23.72;Dobele@56.62,23.28;Bauska@56.41,24.19;Tērvete@56.48,23.39')
# Hungria: Mačva, Belgrado, Usora e Soli dadas a Dragutin em 1284; Braničevo de Drman e Kudelin até c. 1291; a Sérvia do norte com Dragutin desde a abdicação de 1282; Šubić donos da Croácia de fato desde 1293 e senhores da Bósnia em 1299
muda('hung',"""1275-1292 h, 1293-1299 su: Knin;Drniš;Vrlika;Sinj;Trilj;Klis;Skradin;Šibenik;Trogir;Split;Nin;Benkovac;Obrovac;Karin;Imotski
1275-1283 h, 1284-1299 dr: Belgrado;Šabac;Tuzla;Doboj;Srebrenica;Zvornik
1275-1291 dk, 1292-1299 dr: Smederevo;Požarevac
1275-1281 se, 1282-1299 dr: Lazarevac;Kragujevac;Valjevo;Užice
1275-1298 bo, 1299 su: Jajce;Banja Luka;Zenica;Sarajevo;Foča;Livno;Glamoč;Bosansko Grahovo;Duvno;Konjic""")
# Albânia: reino dos Anjou em Durazzo e no litoral desde fevereiro de 1272; o interior perdido em 1281, Durazzo bizantina c. 1288 e sérvia em 1296; Skopje, Tetovo e Debar sérvias desde 1282
muda('alb',"""1275-1287 an, 1288-1295 bz, 1296-1299 se: Durrës
1275-1283 an, 1284-1299 bz: Vlorë;Fier;Lushnjë
1275-1280 an, 1281-1295 bz, 1296-1299 ab: Krujë;Laç;Tirana
1275-1280 ab, 1281-1295 bz, 1296-1299 ab: Elbasan;Librazhd;Burrel;Rrëshen
1275-1281 bz, 1282-1299 se: Tetovo;Debar;Peshkopi""")
# Anatólia: Rum inteiro sob tutela ilcânida; Germiyan em Kütahya desde c. 1283; Menteşe na Cária desde c. 1282; os otomanos em Söğüt só no fim do século (Osman, c. 1299); o vale do Meandro bizantino até 1284
muda('anat',"""1275-1282 ru, 1283-1299 gm: Kütahya;Simav;Uşak;Denizli
1275-1281 bz, 1282-1299 mn: Muğla
1275-1298 ru, 1299 ot: Eskişehir
1275-1298 ru, 1299 ot: Bolu
1275-1298 ru, 1299 ck: Samsun
1275-1298 tz, 1299 tz: Ordu
1275-1292 ru, 1293-1299 al: Alanya""")
# Cruzados: Trípoli até abril de 1289; Latakia até abril de 1287; Acre, Tiro, Sídon, Beirute, Haifa, Tortosa e Athlit até maio-agosto de 1291 (formas em nomes61.py)
# Birmânia: Pagan até dezembro de 1297; Martaban de Wareru desde janeiro de 1287 e o Pegu de Tarabya até c. 1296; Prome e Toungoo sob Pagan
tudo('birm','my_','1275-1296 pg_, 1297-1299 my_')
muda('birm','1275-1286 pg_, 1287-1299 hw: Mottama;Mawlamyine;Ye;Thaton;Hpa-An\n1275-1286 pg_, 1287-1295 tb, 1296-1299 hw: Bago;Pathein;Maubin;Thanlyin;Yangon;Hinthada\n1275-1286 pg_, 1287-1299 hw: Dawei')
muda('birm','1275-1286 pg_: Myeik;Tanintharyi') if 0 else None
# Índia: Ramanatha, hoysala do sul, em Kannanur até c. 1279; Chola até 1279 em Thanjavur; Bengala dos governadores de Délhi até 1281 e independente de 1287 em diante; Vaghela, Paramara, Ranthambore e Yadavas sem mudança
muda('india',"""1275-1278 cl_, 1279-1299 pd: Thanjavur;Kumbakonam;Mayiladuthurai;Mannargudi;Pattukkottai;Thiruvarur;Orathanadu
1275-1278 hy_, 1279-1299 pd: Tiruchirappalli;Karur;Namakkal;Perambalur
1275-1286 dh_, 1287-1299 lk: Malda;Murshidabad;Rajshahi;Dinajpur;Bogra;Birbhum;Bhagalpur;Purnia;Deoghar;Burdwan;Krishnanagar;Pabna""")
# Magrebe: Tlemcen independente até o cerco merínida de maio de 1299 (as cidades do Chélif caem entre 1299 e 1302); Béjaïa separada de Túnis desde 1285
muda('saara',"""1275-1299 zy: Oran;Mostaganem;Arzew;Mascara;Tiaret;Saïda;Relizane;Tissemsilt;Frenda;Sebdou;Médéa;Miliana;Cherchell;Boghar;Theniet El Had;Chlef;Ténès;Ksar El Boukhari;Algiers;Blida;Boufarik
1275-1284 h, 1285-1299 hb: Constantine;Annaba;Skikda;Guelma;Sétif;Mila;Collo;El Milia;Béjaïa;Jijel;Batna;Khenchela;M'Sila;Barika;Biskra""")
# Gales: Llywelyn até dezembro de 1282; o oeste de Gwynedd só, depois de Aberconwy (novembro de 1277); Dafydd até o verão de 1283
muda('gales',"""1275-1282 gw, 1283-1299 i: Caernarfon;Conwy;Beaumaris;Holyhead;Dolgellau;Bala
1275-1276 gw, 1277-1281 i, 1282 gw, 1283-1299 i: Denbigh;Rhuddlan;Flint
1275-1276 gw, 1277-1299 i: Welshpool;Montgomery;Machynlleth;Llanidloes;Brecon""")
muda('gales',"""1275-1282 gw, 1283-1299 i: Harlech;Porthmadog
1275-1276 gw, 1277-1299 i: Corwen;Aberystwyth;Tregaron;Llandovery;Llandeilo;Rhayader""")
muda('afeg','1275-1279 cg, 1280-1299 kt: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')   # os Kart só tomam Kandahar por volta de 1280
# Etiópia: Damot conquistado em 1316-17 e Bale em 1332 por Amda Seyon; Xoa dos Makhzumi anexada por Ifat em 1285 (só o leste, em Ankober)
muda('ch','1275-1299 bal: Goba;Ginir;Dodola;Asasa\n1275-1284 sw, 1285-1299 ifi: Ankober\n1275-1299 dmt: Ambo;Welkite')
# Artigos lidos depois: Marash e Adıyaman armênias até 1293; Rum até a derrota do Pervane (1277) no leste da Anatólia; Omiš dos Kačić até 1287; Karytaina e Trípoli francas
muda('anat','1275-1292 cl, 1293-1299 mm: Maraş;Adıyaman\n1275-1276 ru, 1277-1299 il: Erzurum;İspir;Erzincan;Kemah;Bayburt;Tercan;Malatya;Darende;Harput;Elbistan;Göksun;Afşin;Tunceli;Suşehri;Şebinkarahisar')
muda('hung','1275-1286 h, 1287-1299 su: Makarska;Omiš Leste;Vrgorac')
muda('mor','1275-1299 ac: Karytaina\n1275-1295 ac, 1296-1299 m: Trípoli')
muda('cem','1275-1289 v: Rethel')
# Fars dos salgúridas até 1282 e Kerman dos qutlugh-khânidas até 1306, vassalos com dinastia própria
muda('pers','1275-1281 sg_, 1282-1299 il: Shiraz;Kazerun;Fasa;Abadeh;Neyriz;Bushehr\n1275-1299 qk: Kerman;Bam;Sirjan;Rafsanjan;Baft')
# Bengala oriental dos Deva até c. 1294; Kadavas de Kopperunjinga II até 1279
muda('india','1275-1293 dv, 1294-1299 lk: Dhaka;Faridpur;Mymensingh\n1275-1286 dh_, 1287-1299 lk: Midnapore;Bankura;Diamond Harbour;Calcutta;Khulna;Jessore\n1275-1278 kd, 1279-1299 pd: Villupuram;Vriddhachalam;Cuddalore;Tiruvannamalai')
o=open('pontos61.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1275-1299 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos61.txt')   # acertos comuns a vários blocos

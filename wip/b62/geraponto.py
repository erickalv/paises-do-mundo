"""Monta pontos62.txt: parte de quem mandava em cada cidade em 1275 (base1275.txt, tirado de ../bloco1275/pontos61.txt), troca a facção
nas que mudaram de mão em 1250-1274 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1250,1274
FORA=set()
base=[]
for l in open('base1275.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1275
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
    """'anos fac, anos fac' para todas as cidades da região que em 1275 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1275
# França: Artois de Roberto II desde fevereiro de 1250; Toulouse, Poitou e o resto têm forma em nomes62.py
# Gales: Woodstock (1247) deixou a Llywelyn só o oeste do Conwy; as Quatro Cantrefs desde novembro de 1256, Deheubarth no mesmo inverno, Powys em 1257, Brecon em 1262
muda('gales',"""1250-1255 i, 1256-1274 gw: Denbigh;Rhuddlan;Flint;Corwen;Aberystwyth;Tregaron;Llandovery;Llandeilo
1250-1256 i, 1257-1274 gw: Welshpool;Machynlleth;Llanidloes
1250-1274 i: Montgomery
1250-1274 gw: Harlech;Porthmadog
1250-1261 i, 1262-1274 gw: Brecon;Rhayader""")
# Prússia: a Sâmbia livre até a campanha de Otacar II (janeiro de 1255); a grande revolta de setembro de 1260 a 1274; Gdańsk nas mãos de Brandemburgo no fim de 1271
muda('les',"""1250-1254 pr, 1255-1274 k: Kaliningrad
1250-1259 k, 1260-1273 pr, 1274 k: Kętrzyn;Bartoszyce;Lidzbark Warmiński;Braniewo;Orneta;Olsztyn;Biskupiec
1250-1270 pmr, 1271 bd, 1272-1274 pmr: Gdańsk
1250-1253 l, 1254-1257 gv, 1258-1274 l: Navahrudak;Slonim;Volkovysk""")
muda('liv','1250-1253 sg, 1254-1258 li, 1259-1271 sg, 1272-1274 li: Jelgava;Dobele;Bauska;Tērvete')
# Hungria: Estêvão, rei júnior, a leste do Danúbio de novembro de 1262 até a morte de Béla IV (maio de 1270); Braničevo húngaro até c. 1273
from shapely.geometry import Polygon
LESTE=Polygon([(19.3,47.95),(19.9,48.2),(19.6,49.6),(22.6,49.6),(27.2,48.2),(27.2,45),(20.4,44.85),(20.0,45.2),(19.0,45.6),(18.95,46.2),(19.05,47.0),(19.2,47.55)])
for r_ in ('hung','tran'): mudapol(r_,LESTE,'1250-1261 h, 1262-1269 rj, 1270-1274 h',{'h'})
muda('hung','1250-1272 h, 1273-1274 dk: Smederevo;Požarevac')
# Moreia: Mistra, Monemvasia e Mani entregues ao imperador em 1262; Kalavryta perdida depois
muda('mor','1250-1261 ac, 1262-1274 m: Mistra;Monemvasia;Gytheio;Leonidio\n1250-1269 ac, 1270-1274 m: Kalavryta')
# Albânia: litoral do Épiro, cedido a Niceia em 1256, de Manfredo da Sicília de 1258 a fevereiro de 1266, de novo do Épiro e dos Anjou desde fevereiro de 1272; Arbanon até c. 1256
muda('alb',"""1250-1255 ep, 1256-1257 bz, 1258-1265 si, 1266-1271 ep, 1272-1274 an: Durrës
1250-1257 ep, 1258-1265 si, 1266-1271 ep, 1272-1274 an: Vlorë;Fier;Lushnjë
1250-1257 ep, 1258-1265 si, 1266-1271 ep, 1272-1273 an, 1274 bz: Berat
1250-1271 ep, 1272-1274 bz: Gjirokastër
1250-1255 arb, 1256-1271 ab, 1272-1274 an: Krujë;Laç;Tirana
1250-1255 arb, 1256-1274 ab: Elbasan;Librazhd;Burrel;Rrëshen
1250-1251 ep, 1252-1256 bz, 1257-1258 ep, 1259-1274 bz: Korçë;Pogradec;Ohrid;Struga""")
# Anatólia: Sinop de Trebizonda de c. 1254 a 1265; Karaman desde c. 1256; Marash e Behesni armênias desde 1258-1259; Antioquia até maio de 1268; o norte da Síria dos aiúbidas até a chegada de Hulagu
muda('anat',"""1250-1253 ru, 1254-1264 tz, 1265-1274 pv: Sinop
1250-1255 ru, 1256-1274 km: Karaman;Mut
1250-1274 cl: Silifke
1250-1257 ru, 1258-1274 cl: Maraş
1250-1258 ru, 1259-1274 cl: Adıyaman
1250-1259 ayd, 1260-1274 mm: Gaziantep;Kilis;Birecik
1250-1267 atq, 1268-1274 mm: Antakya;İskenderun
1250-1259 ayd, 1260-1274 il: Urfa;Viranşehir;Siverek
1250-1259 ayd, 1260-1274 il: Diyarbakır
1250-1274 ru: Kahta
1250-1251 dv_, 1252-1274 ru: Divriği""")
# Iraque: o califado abássida até fevereiro de 1258; Mosul de Badr al-Din Lu'lu' e do filho até 1262
muda('basra',"""1250-1257 ab, 1258-1274 il: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Nasiriyah;Shatrah;Al-Rumaila;Al-Majar;Kut;Ad Diwaniyah;Najaf;Karbala;Hillah;Ali al-Gharbi;Amarah;Samawah;Al-Rumaitha;Baghdad;Badra;Samarra;Tikrit;Khanaqin;Ana;Kirkuk;Erbil
1250-1261 lu, 1262-1274 il: Mosul;Sinjar;Zakho""")
# Pérsia: Khuzistão do califa até 1258; os nizaris no Quhistão e em Alamut até dezembro de 1256
muda('pers','1250-1257 ab, 1258-1274 il: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful\n1250-1255 nz, 1256-1274 kt: Qaen;Birjand;Tabas;Gonabad;Kashmar')
linha('pers','IR','nz 1250-1255, il 1256-1274: Alamut@36.44,50.59;Lambsar@36.55,50.23;Maymun-Diz@36.45,50.42')
# Afeganistão: o sul só passa aos Kart por volta de 1280
muda('afeg','1250-1274 cg: Kandahar;Qalat;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi')
# Índia: Lakhnauti de Yuzbak, independente em 1255-1257; Kanchi dos kakatiyas até a campanha dos pândias (c. 1258); Kamarupa até c. 1257
tudo('india','dh_','1250-1254 dh_, 1255-1256 lk, 1257-1274 dh_')
muda('india','1250-1257 kka, 1258-1274 pd: Chittoor;Tirupati;Vellore;Chingleput;Arcot;Madras\n1250-1274 kd: Gingee\n1250-1256 kmr, 1257-1274 khe: Rangpur;Cooch Behar;Dinhata;Tufanganj')
# Ceilão: Magha de Kalinga em Jaffna até 1255 (fora de Polonnaruwa desde 1236); Dambadeniya capital até 1271-1272, depois Yapahuwa; Jaffna de Chandrabhanu e do filho
muda('ceilao','1250-1254 mg, 1255-1274 jf: Mannar;Jaffna;Kilinochchi;Mullaitivu')
tudo('ceilao','kg','1250-1271 db, 1272-1274 kg')
# Birmânia: o Tenasserim de Pagan
muda('birm','1250-1274 pg_: Myeik;Tanintharyi')
# Marrocos: almóadas em Marraquexe até setembro de 1269; Sijilmassa almóada até 1255, merínida, de Tlemcen de 1264 a 1274
muda('mar',"""1250-1268 al_, 1269-1274 mr: Marrakech;Essaouira;Safi;El Kelaa;Azilal;Settat;Casablanca
1250-1254 al_, 1255-1263 mr, 1264-1273 zy, 1274 mr: Rissani;Errachidia;Erfoud;Zagora""")
# Etiópia: reis Zagwe até c. 1270; Xoa dos Makhzumi e Damot em volta
muda('ch',"""1250-1269 zg, 1270-1274 eth: Adigrat;Adwa;Mekele;Aksum;Sokota;Shire;Gondar;Debre Tabor;Debark;Dessie;Lalibela;Weldiya;Keren;Asmara;Mendefera;Adi Keyh;Barentu
1250-1269 sw, 1270-1274 eth: Adis Abeba;Bishoftu;Adama;Debre Berhan;Fiche
1250-1269 dmt, 1270-1274 eth: Bahir Dar;Debre Markos;Finote Selam;Chagni""")
# Kamata só depois de Sandhya, por volta de 1257 (Kamata Kingdom). Suakin tomada pelos mamelucos em 1264 (Suakin); o Uádi Halfa da Macúria até 1276
muda('assam','1250-1256 kmr, 1257-1274 khe: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste;Goalpara;Dhubri')
muda('sud','1250-1263 bej, 1264-1274 mam: Suakin;Port Sudan\n1250-1274 dg: Wadi Halfa')
o=open('pontos62.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1250-1274 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos62.txt')   # acertos comuns a vários blocos

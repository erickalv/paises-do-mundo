"""Monta pontos53.txt: parte de quem mandava em cada cidade em 1500 (base1500.txt, tirado de ../bloco1500/pontos52.txt), troca a facção
nas que mudaram de mão em 1475-1499 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1475,1499
FORA=set()
base=[]
for l in open('base1500.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1500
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
    """'anos fac, anos fac' para todas as cidades da região que em 1500 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1500
# Lituânia e Moscóvia: a Severia, Toropets e Dorogobuzh até a guerra de 1500; Vyazma e os principados do alto Oka até a paz de 1494; o ducado de Płock dos masóvios até 1495
muda('les',"""1475-1499 l: Hlukhiv;Chernihiv;Nizhyn;Baturyn;Mglin;Pochep;Novhorod-Siverskyi;Roslavl;Kharkiv;Sumy;Okhtyrka;Izium;Sevsk;Bryansk;Kursk;Rylsk;Putyvl;Bohodukhiv;Karachev;Starodub;Trubchevsk;Gomel;Dorogobuzh;Yelnya;Toropets;Zapadnaya Dvina;Nelidovo;Bely;Safonovo;Nevel;Pustoshka
1475-1493 l: Vyazma;Serpeisk;Mosalsk;Meshchovsk;Zhizdra;Kirov;Spas-Demensk
1475-1494 mz: Płock""")
# Hungria e Herzegovina: Šabac otomana até fevereiro de 1476; Herceg Novi e Risan dos Kosača até janeiro de 1482; Imotski até 1492
muda('hung',"""1475 o: Šabac
1475-1481 sav: Herceg Novi;Risan
1475-1491 h: Imotski""")
# Afeganistão: Kandahar dos Arghun, que governavam em nome de Herat e deixaram de obedecer por volta de 1488
tudo('afeg','ar','1475-1487 tm')
# Hisar, Kunduz e Badakhshan: Mahmud Mirza e os filhos até agosto de 1499, quando Khusrau Shah mata Baysunghur
tudo('badk','ks','1475-1498 hm')
# Transoxiana: Samarcanda e Bukhara dos filhos de Abu Said; Tasquente de Umar Shaikh até passar a Yunus Khan em 1484-1485
tudo('tra','uz','1475-1499 sm'); tudo('tra','bb','1475-1499 sm'); tudo('tra','mo','1475-1483 fe')
# Anatólia: Adana e Tarsus com guarnição otomana de 1485 até a derrota de fevereiro de 1486
muda('anat','1485 ot: Adana;Tarsus;Mersin')
# Índia: Jaunpur até 1479 e, no Bihar, até a derrota de 1494-1495; o sultanato Bahmânida inteiro até 1490; a costa de Rajahmundry e Kondapalli tomada aos Gajapati de 1478 a 1481; o reino de Kamata até 1498
muda('india',"""1475-1478 sq: Lucknow;Gonda;Bahraich;Sitapur;Hardoi;Rae Bareli;Unnao;Balrampur;Nighasan;Lakhimpur;Allahabad;Gorakhpur;Azamgarh;Basti;Faizabad;Sultanpur;Pratapgarh;Benares;Mirzapur;Robertsganj;Jaunpur;Ghazipur;Fatehpur;Kanpur;Farrukhabad
1475-1493 sq: Gaya;Patna;Sasaram;Chapra
1478-1481 bh_: Rajahmundry;Masulipatam;Eluru;Vijayawada;Guntur;Narasaraopet
1475-1497 khe: Cooch Behar;Dinhata;Tufanganj;Rangpur
1498-1499 hs: Cooch Behar;Dinhata;Tufanganj""")
for f in ('an','be','bj'): tudo('india',f,'1475-1489 bh_')
linha('india','IN','chp 1475-1483, gu 1484-1499: Champaner@22.49,73.53')
muda('assam','1475-1497 khe: Guwahati;Nalbari;Barpeta;Rangiya;Mangaldoi Oeste;Goalpara;Dhubri\n1498-1499 hs: Goalpara;Dhubri;Guwahati;Nalbari;Barpeta;Rangiya')
# Birmânia: Prome deixa Ava em 1482
tudo('birm','pr','1475-1481 ra')
# Zimbábue: Butua (Torwa) deixa Mutapa por volta de 1490
tudo('az','bt','1475-1489 mup')
# Japão: Hōjō Sōun toma Izu em 1493 e Odawara em 1495; a liga Ikkō-ikki governa Kaga desde 1488
muda('jap','1475-1492 x: Mishima;Shimoda\n1475-1494 x: Odawara\n1475-1487 x: Kanazawa;Komatsu')
# Costa do Ouro: São Jorge da Mina é de janeiro de 1482
tudo('ao','gc','1475-1481 x')
# Java: Demak deixa Majapahit em 1478; Cirebon deixa a Sunda por volta de 1482
tudo('java','dm','1475-1477 mj'); tudo('java','cb','1475-1481 sn')
o=open('pontos53.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1475-1499 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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

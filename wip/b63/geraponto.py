"""Monta pontos63.txt: parte de quem mandava em cada cidade em 1250 (base1250.txt, tirado de ../bloco1250/pontos62.txt), troca a facção
nas que mudaram de mão em 1225-1249 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=1225,1249
FORA=set()
base=[]
for l in open('base1250.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1250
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
    """'anos fac, anos fac' para todas as cidades da região que em 1250 eram da facção"""
    for r,cc,f,x in base:
        n=x.split('@')[0].split('#')[0]
        if r==reg and f==fac and (reg,n) not in TR:
            for p in txt.split(', '): an,g=p.split(); a,_,b=an.partition('-'); TR[reg,n].append((int(a),int(b or a),g))
# ---- o que era diferente de 1250
# França: Artois do rei até o apanágio de Roberto, em junho de 1237
tudo('cem','am','1225-1236 v, 1237-1249 am')
# Gales: Llywelyn, o Grande, senhor de quase todo o país até morrer (abril de 1240); Dafydd só com Gwynedd (tratado de Gloucester); o Tegeingl perdido em agosto de 1241; o leste do Conwy, com Woodstock (abril de 1247)
muda('gales',"""1225-1239 gw, 1240-1249 i: Welshpool;Machynlleth;Llanidloes;Llandovery;Llandeilo;Tregaron;Aberystwyth;Rhayader
1231-1239 gw: Cardigan
1225-1240 gw, 1241-1249 i: Rhuddlan;Flint
1225-1246 gw, 1247-1249 i: Denbigh;Corwen""")
# Rus: cumanos na estepe até 1238; Pereiaslavl destruída em março de 1239; Kiev tomada em dezembro de 1240; Briansk separada de Chernigov por volta de 1246
muda('les',"""1225-1238 cu, 1239-1249 hd: Kharkiv;Izium;Bohodukhiv;Okhtyrka;Chyhyryn;Kremenchuk;Uman
1225-1238 cg, 1239-1249 hd: Sumy
1225-1238 pe_, 1239-1249 hd: Poltava
1225-1238 pe_, 1239-1249 kv: Lubny;Myrhorod;Hadiach;Pereiaslav
1225-1245 cg, 1246-1249 bk: Mglin;Pochep;Karachev;Bryansk
1225-1239 tu, 1240-1249 gv: Pinsk
1225-1239 br_, 1240-1249 l: Navahrudak;Slonim;Volkovysk;Grodno;Lyakhavichy
1225-1239 gv, 1240-1249 hd: Starokostiantyniv""")
# Galícia: Mstislav, o Audaz, até 1227; André da Hungria até 1229 e em 1231-1233; Daniel em 1230 e 1234; os príncipes de Chernigov em 1235-1237; Daniel desde 1238. A Podólia perdida para a Horda em 1240-1241
GAL='1225-1226 gm_, 1227-1229 ga, 1230 gv, 1231-1233 ga, 1234 gv, 1235-1237 gc, 1238-1249 gv'; POD='1225-1226 gm_, 1227-1229 ga, 1230 gv, 1231-1233 ga, 1234 gv, 1235-1237 gc, 1238-1239 gv, 1240-1249 hd'
muda('les',GAL+': Sniatyn;Kolomyia;Berezhany;Lviv;Przemyśl;Chortkiv;Ternopil\n'+POD+': Kamianets-Podilskyi;Zhvanets;Khmelnytskyi;Medzhybizh;Bar;Sataniv;Mohyliv;Letychiv;Khmilnyk;Vinnytsia;Bratslav;Haisyn;Tulchyn;Yampil;Kalnyk')
# Prússia: a terra de Chełmno da Mazóvia até a chegada da Ordem (1231); Pomesânia desde 1233-1234; Elbląg em 1237; Vármia, Natângia e Bártia submetidas em 1239-1241, em revolta de 1242 ao tratado de Christburg (fevereiro de 1249)
muda('les',"""1225-1230 mz, 1231-1249 k: Toruń;Brodnica;Grudziądz
1225-1233 pr, 1234-1249 k: Malbork;Sztum;Nowy Staw;Iława Norte
1225-1236 pr, 1237-1249 k: Elbląg
1225-1240 pr, 1241 k, 1242-1248 pr, 1249 k: Lidzbark Warmiński;Braniewo;Orneta;Olsztyn;Biskupiec;Kętrzyn;Bartoszyce
1225-1249 sb_: Kaliningrad""")
# Polônia: Leszek, o Branco, morto em novembro de 1227; Cracóvia de Ladislau III, de Conrado da Mazóvia, de Henrique, o Barbudo (1232-1238), e do filho (até abril de 1241), de Conrado até 1243, de Boleslau V; Cujávia, Łęczyca e Sieradz de Conrado até morrer (agosto de 1247)
muda('les',"""1225-1249 kr: Kraków;Bochnia;Wieliczka;Nowy Sącz;Częstochowa;Oświęcim
1225-1249 kp: Lublin;Zamość;Rzeszów;Krosno;Tarnów;Siedlce;Radom;Sandomierz;Kielce;Łuków
1225-1249 mz: Łowicz
1225-1246 mz, 1247-1249 kj: Rypin;Lipno;Dobrzyń;Bydgoszcz;Inowrocław;Gniewkowo;Włocławek;Łęczyca
1225-1228 kp, 1229-1246 mz, 1247-1249 kj: Sieradz;Piotrków
1225-1233 gp, 1234-1243 si_, 1244-1249 gp: Kalisz;Konin;Wieluń;Kościan;Leszno;Międzyrzecz
1225-1238 gp, 1239-1240 si_, 1241-1249 gp: Gniezno;Poznań""")
# Hungria: os mongóis a leste do Danúbio no fim de 1241; Braničevo e Belgrado búlgaros até 1232; Zadar com o rei em 1242-1243; Vrhbosna tomada pelos cruzados de Colomano de 1238 a 1241
from shapely.geometry import Polygon
LESTE=Polygon([(19.3,47.95),(19.9,48.2),(19.6,49.6),(22.6,49.6),(27.2,48.2),(27.2,45),(20.4,44.85),(20.0,45.2),(19.0,45.6),(18.95,46.2),(19.05,47.0),(19.2,47.55)])
muda('hung',"""1225-1231 bu, 1232-1249 h: Smederevo;Požarevac
1225-1241 vz, 1242-1243 h, 1244-1249 vz: Zadar
1225-1237 bo, 1238-1240 h, 1241-1249 bo: Sarajevo""")
for r_ in ('hung','tran'): mudapol(r_,LESTE,'1225-1240 h, 1241 mo, 1242-1249 h',{'h'})
# Moreia: Monemvasia e os tzacônios só se renderam em 1248
muda('mor','1225-1247 mv, 1248-1249 ac: Monemvasia;Leonidio;Gytheio')
# Albânia e Macedônia: Teodoro de Tessalônica até Klokotnitsa (março de 1230); o interior búlgaro até a morte de Colomano e a guerra de 1246
muda('alb',"""1225-1229 te, 1230-1249 ep: Berat;Vlorë;Fier;Lushnjë;Gjirokastër;Durrës
1225-1229 te, 1230-1245 bg, 1246-1249 ep: Korçë;Pogradec;Ohrid;Struga
1225-1229 te, 1230-1245 bg, 1246-1249 bz: Tetovo;Debar;Peshkopi""")
# Anatólia: Erzincan tomada em 1228, Erzurum em 1230, Ahlat e Van em 1232, Harput em 1234; os mongóis depois de Köse Dağ (junho de 1243); a costa da Bitínia latina até 1235 e 1240
muda('anat',"""1225-1227 mk_, 1228-1249 ru: Erzincan;Kemah
1225-1229 sl_, 1230-1249 ru: Erzurum;İspir;Tercan;Bayburt
1225-1229 sl_, 1230-1242 ru, 1243-1249 il: Horasan
1225-1233 ah, 1234-1249 ru: Harput;Tunceli
1225-1231 as_, 1232-1242 ru, 1243-1249 il: Bitlis;Van;Erciş;Muş;Ağrı;Başkale
1225-1235 ge, 1236-1249 il: Kars;Iğdır
1225-1249 zg_: Cizre;Şırnak
1225-1249 x: Hakkari
1225-1231 aq_, 1232-1239 ea, 1240-1249 ayd: Diyarbakır
1225-1231 aq_, 1232-1249 ayb: Hasankeyf;Siirt
1225-1228 as_, 1229-1239 ea, 1240-1249 ayd: Urfa;Viranşehir;Siverek
1225 aq_, 1226-1249 ru: Adıyaman
1225-1234 la, 1235-1249 bz: İzmit
1225-1239 la, 1240-1249 bz: Gebze;Üsküdar;Şile""")
# Iraque: Erbil de Gökböri até junho de 1233, depois do califa; Sinjar de al-Ashraf até 1237; Mosul sem os zênguidas desde 1234
muda('basra',"""1225-1232 er_, 1233-1249 ab: Erbil;Kirkuk
1225-1232 er_, 1233-1249 il: Sulaymaniyah
1225-1237 as_, 1238-1249 lu: Sinjar""")
# Pérsia: Jalal al-Din de 1225 a 1231; o Sistão de Inaltigin até 1235-1236; Torbat dos Kart desde 1245
muda('pers',"""1225-1230 kw, 1231-1249 il: Tabriz;Ardabil;Maragheh;Khoy;Urmia;Ahar;Mahabad;Hamadan;Zanjan;Qazvin;Tehran;Qom;Arak;Saveh;Kermanshah;Sanandaj;Kashan;Shahr-e Kord;Yasuj;Behbahan;Yazd;Semnan
1225-1230 kw, 1231-1236 isf, 1237-1249 il: Isfahan
1225-1235 in_, 1236-1249 mi: Nehbandan;Zabol
1225-1244 il, 1245-1249 kt: Torbat""")
# Cáucaso: a Geórgia perde a Armênia em 1236; Ganja, Barda e Nakhchivan de Jalal al-Din
muda('cauc',"""1225-1230 kw, 1231-1249 il: Tabriz;Marand;Maragheh;Ahar;Sarab;Khoy;Salmas;Urmia;Maku;Mahabad;Ardabil;Lankaran;Zanjan;Nakhchivan;Julfa;Ganja;Barda
1225-1235 ge, 1236-1249 il: Yerevan;Ejmiatsin;Gavar;Shusha;Kapan;Goris;Shamkir;Ijevan;Zaqatala;Shaki""")
# Afeganistão: qarlughidas em Ghazni e Bamiyan até 1239; os Kart em Herat desde 1245; o Sistão
muda('afeg',"""1225-1238 ql, 1239-1249 cg: Ghazni;Bamiyan;Kabul;Gardez;Waras;Charikar;Sharana
1225-1244 cg, 1245-1249 kt: Herat;Chaghcharan;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab;Tulak
1225-1235 in_, 1236-1249 mi: Farah;Delaram;Zaranj""")
# Índia: Qabacha em Multan e Uch até 1228; Iwaz em Lakhnauti até 1227 e a revolta de Balka em 1229; os Sena em Vikrampur; Gwalior até 1232; Kanchi chola; Kopperunjinga desde 1229; os Solanki até 1244
muda('india',"""1225-1227 qb, 1228-1249 tg: Multan;Khanewal;Muzaffargarh;Shujabad;Leiah;Dera Ghazi Khan;Bhakkar
1225-1227 qb, 1228-1249 so: Sukkur
1225-1231 gw_, 1232-1249 tg: Gwalior;Bhind;Morena;Shivpuri
1225-1244 sn_, 1245-1249 dv: Dhaka;Faridpur;Mymensingh
1225-1245 cl_, 1246-1249 kka: Chittoor;Tirupati;Vellore;Chingleput;Arcot;Madras
1225-1228 cl_, 1229-1249 kd: Gingee;Cuddalore;Tiruvannamalai;Villupuram;Vriddhachalam""")
tudo('india','dh_','1225-1226 lk, 1227-1228 dh_, 1229 lk, 1230-1249 dh_'); tudo('india','vg','1225-1243 sk_, 1244-1249 vg')
# Ceilão: Magha em Polonnaruwa até 1236 (Rajarata)
muda('ceilao','1225-1235 mg, 1236-1249 db: Anuradhapura;Polonnaruwa;Medawachchiya;Vavuniya;Trincomalee;Dambulla;Batticaloa')
# Assam: os ahoms só chegam em 1228
tudo('assam','a','1225-1227 mb, 1228-1249 a')
# Đại Việt: os Lý até a virada de 1225 para 1226
tudo('vietna','tn','1225 ly, 1226-1249 tn'); tudo('vietna','n','1225 ly, 1226-1249 tn')
# Magrebe: tudo almóada até a independência de Túnis (1229), de Tlemcen (1236) e as conquistas merínidas (Mequinez 1245, Fez e Taza 1248, Salé e Rabat 1249)
muda('mar',"""1225-1244 al_, 1245-1249 mr: Meknès;Guercif;Nador Sul
1225-1247 al_, 1248-1249 mr: Fès;Sefrou;Taza
1225-1248 al_, 1249 mr: Salé;Rabat""")
tudo('mar','mr','1225-1249 al_'); tudo('mar','su','1225-1249 al_')
tudo('saara','zy','1225-1235 al_, 1236-1249 zy'); tudo('saara','h','1225-1229 al_, 1230-1249 h'); tudo('tun','h','1225-1228 al_, 1229-1249 h'); tudo('fezzan','h','1225-1228 al_, 1229-1249 h')
# Iêmen: aiúbida até 1229; Sanaa rassúlida até 1248
tudo('iem','rs','1225-1228 ay_, 1229-1249 rs'); muda('iem','1225-1228 ay_, 1229-1248 rs, 1249 z: Sanaa;Manakhah')
# África ocidental: os sossos até a batalha de Kirina (c. 1235); o Senegal só depois de Tiramakhan (c. 1240)
muda('ao',"""1225-1234 sos, 1235-1249 mal: Kita;Bamako;Kati;Siguiri;Kouroussa;Kankan;Niafunké;Ténenkou
1225-1234 x, 1235-1249 mal: Mopti;Bandiagara;Bissandougou
1225-1239 x, 1240-1249 mal: Koundara;Dakar;Rufisque;Thiès;Tivaouane;Kébémer;Louga;Mékhé;Dagana;Richard Toll""")
o=open('pontos63.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1225-1249 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos63.txt')   # acertos comuns a vários blocos

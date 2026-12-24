"""Monta pontos76.txt: parte de quem mandava em cada cidade em 925 (base925.txt, tirado de ../bloco925/pontos75.txt), troca a facção
nas que mudaram de mão em 900-924 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=900,924
FORA=set()
base=[]
for l in open('base925.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 925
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
    """'anos fac, anos fac' para todas as cidades da região que em 925 eram da facção"""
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
# ---- o que era diferente de 925
# França: a Normandia de Rollo só desde 911 (Rouen e Évreux) e o Bessin desde 924; o Cotentin bretão até a morte de Alano I (907), depois dos colonos nórdicos
muda('cem',"""900-910 v, 911-924 nb_: Lisieux;Bernay;Louviers;Rouen;Montivilliers;Fécamp;Harfleur;Pont-Audemer;Neufchâtel-en-Bray;Gournay-en-Bray;Évreux;Gisors;Dieppe
900-923 v, 924 nb_: Caen;Bayeux;Falaise;Argentan;Alençon;Vire
900-906 bn_, 907-924 co_: Coutances;Avranches;Saint-Lô;Carentan;Valognes;Cherbourg""")
# Bálcãs: a Sérvia de Petar, Pavle e Zaharija até a Bulgária a anexar (924); a Zaclúmia de Miguel Višević desde c. 910, antes entre as terras sérvias do litoral
muda('hung',"""900-923 se_, 924 bg_: Peć;Užice;Kraljevo;Novi Pazar;Prijepolje;Foča
900-923 se_, 924 bs_: Konjic;Zenica;Sarajevo;Srebrenica;Zvornik
900-909 du_, 910-924 zh_: Mostar;Nevesinje;Metković""")
# Gales: Seisyllwg de Cadell e de Hywel, Dyfed até c. 904; Deheubarth só desde 920
muda('gales',"""900-904 df_, 905-924 dh_: Pembroke;Tenby;Haverfordwest;Carmarthen;Cardigan""")
# Azerbaijão e Pérsia: Zanjan e Rayy dos samânidas de 901 a 916, de Yusuf ibn Abi'l-Saj em 917-918 e 924; Tabaristão e Gorgan samânidas de 900 a 913; Fars e Kerman dos safáridas até 910; o Sistão samânida de 911 a 913 e de governadores locais até 922
for r_ in ('cauc','pers'): muda(r_,"900 ab_, 901-916 sm_, 917-918 sj_, 919-924 tr_: Zanjan")
muda('pers',"""900 ab_, 901-916 sm_, 917-918 sj_, 919-923 sm_, 924 sj_: Tehran;Qom;Saveh;Qazvin;Arak
900 ab_, 901-924 sm_: Semnan;Damghan
900-913 sm_, 914-924 ad_: Sari;Amol;Babol;Nowshahr;Shahrud;Gorgan;Gonbad
900-909 sf_, 910-924 ab_: Yasuj;Lar;Shiraz;Kazerun;Bushehr;Fasa;Abadeh;Neyriz;Behbahan;Jiroft;Kahnuj;Kerman;Bam;Sirjan;Rafsanjan;Baft
900-910 sf_, 911-913 sm_, 914-922 si_, 923-924 sf_: Nehbandan;Zabol""")
muda('tra',"""900-910 sf_, 911-913 sm_, 914-922 si_, 923-924 sf_: Farah;Delaram;Zaranj
900-910 sf_, 911-913 sm_, 914-924 bt_: Kandahar;Spin Boldak;Lashkar Gah;Tarinkot;Musa Qala;Panjwayi""")
# Índia: Madurai e o sul dos Pandya até a derrota em Vellur (c. 915); o norte e o oeste de Bengala dos Pala antes dos Kamboja
muda('india','900-914 pd, 915-924 cl_: Tirunelveli;Tenkasi;Kovilpatti;Tuticorin;Madurai;Virudhunagar;Theni;Dindigul;Palani;Ramanathapuram;Sivaganga')
tudo('india','kj_','900-924 pl_')
# Magrebe: a Ifríquia aglábida até março de 909; os cutamas de Abu Abdallah em Mila (902), Sétif (904), Tubna (906), Baghaya (907) e Constantina; os rustâmidas de Tiaret até 909; Fez dos idríssidas até 921 e de Musa ibn Abi al-Afiya depois
tudo('tun','ft_','900-908 gl_, 909-924 ft_'); tudo('fezzan','ft_','900-908 gl_, 909-924 ft_')
muda('saara',"""900-901 gl_, 902-908 ku_, 909-924 ft_: Mila;Jijel;El Milia;Collo
900-903 gl_, 904-908 ku_, 909-924 ft_: Sétif
900-905 gl_, 906-908 ku_, 909-924 ft_: Barika;M'Sila;Batna
900-906 gl_, 907-908 ku_, 909-924 ft_: Khenchela;Aïn Beïda
900-907 gl_, 908 ku_, 909-924 ft_: Constantine;Tébessa;Biskra
900-908 gl_, 909-924 ft_: Annaba;Skikda;Guelma;El Kala
900-908 rs_, 909-924 ft_: Tiaret;Relizane;Frenda;Tissemsilt;Theniet El Had;Ksar El Boukhari;Boghar
900-908 rs_, 909-924 tri: Laghouat;Ksar Chellala;Aflou;El Bayadh
900-908 kab, 909-924 ft_: Béjaïa;Algiers;Blida;Boufarik;Médéa
900-908 sl_, 909-924 ft_: Cherchell;Chlef;Ténès;Miliana""")
tudo('mar','ha_','900-904 i3_, 905-920 i4_, 921-924 ms_'); tudo('mar','id_','900-904 i3_, 905-920 i4_, 921-924 id_')
# Iêmen: Sanaa disputada, dos ismaelitas de Ali ibn al-Fadl e Ibn Hawshab de 905 a 915, dos iufíridas depois
muda('iem',"""900-904 sn_, 905-914 iq_, 915-924 sn_: Sanaa;Dhamar;Rada
900-904 x, 905-914 iq_, 915-924 x: Manakhah;Taizz;Ibb""")
# China: os governadores que repartiram o império Tang e os Estados que saíram deles (até 907 'yu' é o domínio de Zhu Wen, depois o Liang Posterior e, desde 923, o Tang Posterior)
muda('china',"""900-922 ji_, 923-924 yu: Taiyuan;Xinzhou;Lishi;Fenyang;Yuci;Datong
900 ji_, 901-906 yu, 907-922 ji_, 923-924 yu: Changzhi
900 ji_, 901-924 yu: Linfen
900 ji_, 901-919 yu, 920-922 ji_, 923-924 yu: Yuncheng
900-915 yu, 916-922 ji_, 923-924 yu: Handan;Xingtai
900-911 wb_, 912-914 yu, 915-922 ji_, 923-924 yu: Liaocheng
900-912 ya_, 913-915 yu, 916-922 ji_, 923-924 yu: Cangzhou;Dezhou
900-912 ya_, 913-922 ji_, 923-924 yu: Beijing;Tangshan;Tianjin;Hejian;Renqiu;Xiongxian;Bazhou
900-920 yw_, 921-922 ji_, 923-924 yu: Baoding;Dingzhou
900-921 zh_, 922 ji_, 923-924 yu: Shijiazhuang
900-904 pq_, 905-924 yu: Weifang;Qingzhou;Yantai-oeste;Jiaozhou
900-902 tc_, 903-924 yu: Xi'an
900 tc_, 901-924 yu: Shangluo
900-922 qi_, 923-924 yu: Baoji;Pingliang
900-908 qi_, 909-924 yu: Yan'an
900-914 qi_, 915-924 sh_: Tianshui;Longnan;Fengxian
900-901 qi_, 902-924 sh_: Hanzhong;Guangyuan
900-924 sh_: Dazhou;Nanchong;Mianyang;Chengdu;Leshan;Yibin;Luzhou;Ya'an;Chongqing
900-902 jn_, 903-924 sh_: Wanzhou;Fengjie;Fuling;Zigui
900-904 zk_, 905-924 yu: Xiangyang;Suizhou
900-904 jn_, 905-912 yu, 913-924 jn_: Jingzhou;Yichang;Shashi
900-904 dh_, 905-924 st_: Wuhan;Hanyang;Wuhan Leste;Xianning
900-905 jx_, 906-924 st_: Nanchang;Jiujiang;Yichun
900-908 jx_, 909-924 st_: Fuzhou JX;Ji'an;Shangrao;Jingdezhen
900-917 gz_, 918-924 st_: Ganzhou
900-907 wp_, 908-924 hn_: Changde;Jishou;Huaihua
900-906 dn_, 907-924 hn_: Yueyang
900-906 wz_, 907-924 wy_: Wenzhou;Lishui
900-910 lg_, 911-924 sh2_: Shaoguan;Chaozhou;Shantou;Meizhou;Nanning;Yulin GX;Qinzhou;Maoming;Zhanjiang;Baise""")
linha('china','CN',"""wb_ 900-911, yu 912-914, ji_ 915-922, yu 923-924: Daming@36.28,115.15;Anyang@36.10,114.35
zh_ 900-921, ji_ 922, yu 923-924: Hengshui@37.73,115.67;Zhaoxian@37.75,114.77
tc_ 900, yu 901-924: Weinan@34.5,109.5
qi_ 900-914, yu 915-924: Binxian@35.04,108.08;Qingyang@35.73,107.64
qi_ 900-908, yu 909-924: Fuxian@36.0,109.38
zk_ 900-904, yu 905-924: Jingmen@31.03,112.2
yu 900-924: Puyang@35.76,115.03;Jincheng@35.49,112.85;Heze@35.23,115.48;Jiaozuo@35.22,113.24""")
o=open('pontos76.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 900-924 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos76.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos76.txt').read().splitlines(); open('pontos76.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

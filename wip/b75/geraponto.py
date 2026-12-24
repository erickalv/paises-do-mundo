"""Monta pontos75.txt: parte de quem mandava em cada cidade em 950 (base950.txt, tirado de ../bloco950/pontos74.txt), troca a facção
nas que mudaram de mão em 925-949 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=925,949
FORA=set()
base=[]
for l in open('base950.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 950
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
    """'anos fac, anos fac' para todas as cidades da região que em 950 eram da facção"""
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
# ---- o que era diferente de 950
# França: o Artois do conde de Flandres desde a morte de Adelolfo de Bolonha (932-933); o Cotentin e o Avranchin da Normandia desde 933; a Auvérnia dos últimos duques Guilhelmidas até 927
muda('cem',"""925-931 v, 932-949 fl: Arras;Hesdin
925-932 co_, 933-949 nb_: Coutances;Avranches;Carentan;Valognes;Cherbourg;Saint-Lô
925-926 au_, 927-949 v: Aurillac;Saint-Flour""")
linha('cem','FR','au_ 925-926, v 927-949: Clermont-Ferrand@45.78,3.08;Issoire@45.54,3.25;Brioude@45.29,3.38;Riom@45.89,3.11')
# Bálcãs: a Sérvia da Bulgária entre a anexação (924) e Časlav (933); a Zaclúmia de Miguel Višević, citado até c. 935
muda('hung',"""925-932 bg_, 933-949 se_: Peć;Užice;Kraljevo;Novi Pazar;Prijepolje;Foča
925-932 bs_, 933-949 se_: Konjic;Zenica;Sarajevo;Srebrenica;Zvornik
925-935 zh_, 936-949 du_: Mostar;Nevesinje;Metković""")
# Anatólia: Melitene até maio de 934; Teodosiópolis até 949; Harput até c. 938; o norte da Síria dos abássidas até al-Ikhshid (935), de Ibn Ra'iq de 939 a 941 e de Sayf al-Dawla desde outubro de 944; a Jazira de Nasir al-Dawla desde 935-936
muda('anat',"""925-933 ml_, 934-949 bz: Malatya;Darende
925-948 er_, 949 bz: Erzurum;Horasan
925-934 ab_, 935-937 hm_, 938-949 bz: Harput;Harput Sul;Bingöl
925-934 ab_, 935-938 ik_, 939-941 rq_, 942-943 ik_, 944-949 al_: Antakya;İskenderun;Gaziantep;Maraş;Göksun;Birecik;Kilis;Kahta;Adıyaman
925-935 ab_, 936-943 hm_, 944-949 al_: Siverek;Urfa;Viranşehir;Hasankeyf;Diyarbakır;Siirt;Silvan;Çermik
925-934 ab_, 935-949 hm_: Mardin;Cizre;Şırnak""")
# Iraque: a Bagdá dos califas até dezembro de 945; Baçorá dos Baridis de 935 a 947; Mosul de Nasir al-Dawla desde 935
muda('basra','925-934 ab_, 935-946 br_, 947-949 bu_: Basra;Az Zubayr;Al-Qurnah;Al-Faw'); tudo('basra','bu_','925-944 ab_, 945-949 bu_'); tudo('basra','hm_','925-934 ab_, 935-949 hm_')
# Azerbaijão: sajidas até 929, Muflih, Daysam de 938 a 942, salaridas depois; Zanjan e Tarum sempre dos salaridas
for r_ in ('cauc','pers'):
    muda(r_,'925-949 tr_: Zanjan'); tudo(r_,'tr_','925-929 sj_, 930-937 mf_, 938-941 dy_, 942-949 tr_')
# Pérsia: Ray, Isfahan, Tabaristão e Gorgan mudam de mão entre samânidas, alidas, Asfar, ziaridas, Makan e búyidas
muda('pers',"""925-930 ab_, 931-934 mz_, 935-937 ry_, 938-939 zy_, 940-949 ry_: Isfahan;Kashan;Shahr-e Kord;Yazd
925 sj_, 926-927 sm_, 928-929 as_, 930-934 mz_, 935-939 zy_, 940 sm_, 941-942 zy_, 943-944 ry_, 945-946 sm_, 947-949 ry_: Tehran;Qom;Saveh;Qazvin;Arak
925-927 sm_, 928-929 as_, 930-934 mz_, 935-939 zy_, 940 sm_, 941-942 zy_, 943-944 ry_, 945-946 sm_, 947-949 ry_: Semnan;Damghan
925-930 ab_, 931-934 mz_, 935-942 zy_, 943-949 ry_: Khorramabad;Kermanshah;Sanandaj;Hamadan
925-927 ad_, 928-929 as_, 930 mk_, 931-934 mz_, 935-942 zy_, 943-946 hf_, 947 zy_, 948 ry_, 949 zy_: Sari;Amol;Babol;Nowshahr
925-927 ad_, 928-929 as_, 930 mk_, 931-932 mz_, 933-934 sm_, 935 zy_, 936-939 mk_, 940-942 sm_, 943-946 hf_, 947 zy_, 948 ry_, 949 zy_: Shahrud;Gorgan;Gonbad
925-934 ab_, 935-937 br_, 938-949 bu_: Hoveyzeh;Khorramshahr;Ahvaz;Shushtar;Dezful
925-931 ab_, 932-949 il_: Jiroft;Kahnuj;Kerman;Bam;Sirjan;Rafsanjan;Baft""")
tudo('pers','fk_','925-933 ab_, 934-949 fk_')
# Índia: Tondaimandalam e o Pandya dos Chola de Parantaka I até Takkolam (949)
muda('india',"""925-948 cl_, 949 wc_: Nellore;Chittoor;Tirupati;Vellore;Chingleput;Arcot;Madras;Gingee;Tiruvannamalai;Villupuram;Kavali;Tirupattur;Krishnagiri;Dharmapuri""")
tudo('india','pd','925-948 cl_, 949 pd')
# Magrebe: Fez de al-Hajjam até 927, dos miknasas até c. 938; Tlemcen dos sulaimânidas até 931; a revolta de Abu Yazid (944-947)
muda('tun',"""925-949 ft_: Mahdia;Sousse
925-943 ft_, 944-945 ak_, 946-949 ft_: Kairouan;Sbeïtla;Kasserine;Sidi Bouzid;Gafsa;Tozeur;Kebili;Gabès
925-943 ft_, 944 ak_, 945-949 ft_: Tunis;Nabeul;Zaghouan;Bizerte;Béja;El Kef;Sfax""")
muda('saara','925-943 ft_, 944-946 ak_, 947-949 ft_: Tébessa;Khenchela;Batna'); tudo('saara','yl_','925-930 sl_, 931-934 ms_, 935-943 ft_, 944-949 yl_')
tudo('mar','fz_','925-926 ha_, 927-937 ms_, 938-949 fz_')
# China: Sichuan do Tang Posterior entre a queda de Shu Anterior (novembro de 925) e Meng Zhixiang (934); Tianshui, Longnan e Fengxian de Shu só em 947; o Min até 945, com Yin em Jianzhou (943-945), Li Renda em Fuzhou (945-947) e Quanzhou; os distritos ao sul de Pequim dos Liao desde 936
muda('china',"""925-946 yu, 947-949 sh_: Tianshui;Longnan;Fengxian
925-942 mn_, 943-944 yn_, 945-949 st_: Nanping
925-944 mn_, 945-946 fu_, 947-949 wy_: Fuzhou
925-944 mn_, 945-948 st_, 949 qy_: Quanzhou;Zhangzhou""")
tudo('china','sh_','925-933 yu, 934-949 sh_'); tudo('china','li_','925-935 yu, 936-949 li_')
o=open('pontos75.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 925-949 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos75.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos75.txt').read().splitlines(); open('pontos75.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

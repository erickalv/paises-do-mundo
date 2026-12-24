"""Monta pontos78.txt: parte de quem mandava em cada cidade em 875 (base875.txt, tirado de ../bloco875/pontos77.txt), troca a facção
nas que mudaram de mão em 850-874 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point,Polygon
Y0,Y1=850,874
FORA=set()
base=[]
for l in open('base875.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 875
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
    """'anos fac, anos fac' para todas as cidades da região que em 875 eram da facção"""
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
# ---- o que era diferente de 875
# França: o Cotentin da Bretanha só desde 867; a Auvérnia de Bernardo Plantevelue desde c. 868
muda('cem',"""850-866 v, 867-874 bn_: Coutances;Avranches;Saint-Lô;Carentan;Valognes;Cherbourg
850-867 v, 868-874 au_: Aurillac;Saint-Flour;Clermont-Ferrand;Issoire;Brioude;Riom""")
# Gales: Powys de Cyngen até c. 855; Ceredigion e Ystrad Tywi (Seisyllwg) de Gwgon até 872
muda('gales',"""850-855 pw_, 856-874 go_: Wrexham;Corwen;Bala;Welshpool;Montgomery;Rhayader;Llanidloes
850-871 ce_, 872-874 dh_: Llandovery;Llandeilo;Tregaron;Aberystwyth""")
# Rus: Rurik em Novgorod desde 862, Askold e Dir em Kiev desde c. 862
tudo('les','rn_','850-861 il_, 862-874 rn_'); tudo('les','ka_','850-861 pn_, 862-874 ka_')
# Cáucaso: a Armênia dos governadores do califa até Achot ser príncipe dos príncipes (862); Xirvan desde 861
tudo('cauc','arm_','850-861 ab_, 862-874 arm_'); tudo('anat','arm_','850-861 ab_, 862-874 arm_'); tudo('cauc','sv','850-860 ab_, 861-874 sv')
# Anatólia: os paulicianos em Tefrique c. 853; Amida de Isa ibn al-Shaykh desde 870
tudo('anat','pa_','850-852 ml_, 853-874 pa_'); tudo('anat','sh_','850-869 ab_, 870-874 sh_')
# Baixo Iraque: os zanj em Basra desde setembro de 871
muda('basra',"""850-870 ab_, 871-874 zj_: Basra;Az Zubayr;Al-Qurnah;Al-Faw;Al-Majar;Amarah;Nasiriyah;Shatrah;Ali al-Gharbi""")
# Pérsia e Khorasan dos taíridas até Ya'qub ibn al-Layth: Sistão (861), Kerman (869), Herat (871), Nishapur (agosto de 873); Tabaristão dos zaiditas desde 864
muda('pers',"""850-869 ab_, 870-874 zj_: Khorramshahr;Hoveyzeh
850-874 ab_: Yasuj;Lar;Shiraz;Kazerun;Bushehr;Fasa;Abadeh;Neyriz;Behbahan
850-868 ta_, 869-874 sf_: Jiroft;Kahnuj;Kerman;Bam;Sirjan;Rafsanjan;Baft
850-853 ta_, 854-860 si_, 861-874 sf_: Nehbandan;Zabol
850-872 ta_, 873-874 sf_: Qaen;Birjand;Tabas;Gonabad;Quchan;Bojnurd;Mashhad;Nishapur;Sabzevar;Torbat;Kashmar
850-872 ta_, 873-874 ab_: Semnan;Damghan
850-863 ta_, 864-874 zd_: Shahrud;Gorgan;Gonbad;Sari;Amol;Babol;Nowshahr""")
muda('tra',"""850-872 ta_, 873-874 sf_: Merv;Serhetabad;Murghab;Ashgabat;Sarakhs;Quchan;Mashhad
850-870 ta_, 871-874 sf_: Herat;Qala-i-Naw;Shindand;Obeh;Kushk;Bala Murghab
850-853 ta_, 854-860 si_, 861-874 sf_: Farah;Delaram;Zaranj;Lashkar Gah;Musa Qala
850-864 zn_, 865-874 sf_: Kandahar;Spin Boldak;Tarinkot;Panjwayi
850-864 zn_, 865-874 gz: Qalat;Ghazni;Sharana;Gardez
850-869 hs_, 870-874 sf_: Panjshir;Kabul;Charikar""")
# Karaj e Isfahan dos duláfidas, autônomos desde a crise de Samarra
tudo('pers','du_','850-866 ab_, 867-874 du_')
# Índia: Mansura e Multan do califado até 854 e c. 861
tudo('india','hb_','850-853 sd_, 854-874 hb_'); tudo('india','mu_','850-860 sd_, 861-874 mu_')
muda('india',"""850-861 pa_, 862-874 pd: Tiruchirappalli;Pudukkottai;Perambalur;Karur;Namakkal""")
# China: Weibo do clã He até 870; Lanzhou e Hezhou com os generais tibetanos até c. 861
muda('china',"""850-860 lt_, 861-874 yu: Lanzhou;Dingxi;Linxia""")
tudo('china','wh_','850-869 wq_, 870-874 wh_')
# Vietnã: o protetorado de Annam até 866, com Nanzhao em Hanói de 863 a 866
tudo('vietna','ly','850-862 ly, 863-865 nz_, 866-874 ly')
o=open('pontos78.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 850-874 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos78.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos78.txt').read().splitlines(); open('pontos78.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

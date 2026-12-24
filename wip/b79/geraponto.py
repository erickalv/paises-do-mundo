"""Monta pontos79.txt: parte de quem mandava em cada cidade em 850 (base850.txt, tirado de ../bloco850/pontos78.txt), troca a facção
nas que mudaram de mão em 840-849 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point,Polygon
Y0,Y1=840,849
FORA=set()
base=[]
for l in open('base850.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 850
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
    """'anos fac, anos fac' para todas as cidades da região que em 850 eram da facção"""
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
# ---- o que era diferente de 850
# Iêmen: Sanaa dos governadores do califa até os iufíridas (847)
tudo('iem','sn_','840-846 ab_, 847-849 sn_')
# Balkh dos taíridas até os banijúridas (848); Cabul dos xahis turcos até c. 843
tudo('tra','bj_','840-847 ta_, 848-849 bj_'); tudo('tra','hs_','840-842 tx_, 843-849 hs_')
# Índia: Thanjavur dos Pallava até Vijayalaya Chola (c. 848)
tudo('india','cl_','840-847 pa_, 848-849 cl_'); tudo('india','hs_','840-842 tx_, 843-849 hs_')
# Birmânia: Pagan fortificada em 849; antes, as cidades pyus
tudo('birm','pg_','840-848 py_, 849 pg_')
# China: a revolta de Liu Zhen em Zhaoyi (843-844); Longyou tibetano até 849
muda('china',"""840-842 yu, 843 lz_, 844-849 yu: Changzhi;Handan;Xingtai
840-848 lt_, 849 yu: Tianshui;Longnan;Pingliang""")
o=open('pontos79.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 840-849 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos79.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos79.txt').read().splitlines(); open('pontos79.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

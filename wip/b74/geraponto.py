"""Monta pontos74.txt: parte de quem mandava em cada cidade em 975 (base975.txt, tirado de ../bloco1000/pontos73.txt), troca a facção
nas que mudaram de mão em 950-974 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections,pickle,cidade
from shapely.geometry import Point
Y0,Y1=950,974
FORA=set()
base=[]
for l in open('base975.txt'):
    r,cc,f,t=l.rstrip('\n').split('|')
    if r not in FORA: base+=[(r,cc,f,x) for x in t.split(';')]
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 975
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
    """'anos fac, anos fac' para todas as cidades da região que em 975 eram da facção"""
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
# ---- o que era diferente de 975
# França: Arras, Hesdin e o Artois do conde de Flandres até a morte de Arnulfo I e a invasão de Lotário (965)
muda('cem','950-964 fl, 965-974 v: Arras;Hesdin')
# Polônia e Rus: a Pequena Polônia dos vistulanos até a Boêmia a tomar depois da batalha do Lech (955); Polotsk de Rogvolod e os drevlianos de Oleg só desde c. 970
muda('les',"""950-954 vs_, 955-974 be_: Kraków;Oświęcim;Nowy Sącz;Bochnia;Wieliczka
950-969 kv, 970-974 ol_: Korosten;Ovruch;Olevsk;Zhytomyr;Zviahel""")
tudo('les','pr_','950-969 kv, 970-974 pr_')
# Bálcãs: a Ráscia de Časlav até c. 960, dos chefes sérvios até o catepanato de Ras (971); a Bósnia de Časlav; a Bulgária oriental de Pedro I até a invasão de Sviatoslav, bizantina desde 971
muda('hung','950-959 se_, 960-970 rs_, 971-974 bz: Kraljevo;Novi Pazar;Užice;Peć;Prijepolje')
tudo('hung','bs_','950-959 se_, 960-974 bs_')
muda('bulg',"""950-968 bg_, 969-970 rb_, 971-974 bz: Pleven;Lovech;Veliko Tarnovo;Ruse;Pliska;Preslav;Varna;Silistra;Dobrich;Gabrovo
950-969 bg_, 970 rb_, 971-974 bz: Plovdiv;Pazardzhik;Stara Zagora;Sliven;Karlovo;Velingrad""")
# Anatólia: a Cilícia de Tarso até 965; Antioquia até outubro de 969; Maraş e Doliche até 962; Samósata até 958; Taron até 967; Amida e Edessa de Alepo até Abu Taghlib de Mosul as tomar (971); Kars da coroa de Ani até c. 962
muda('anat',"""950-963 ts_, 964-974 bz: Adana;Kozan;Kadirli
950-964 ts_, 965-974 bz: Tarsus;Mersin;Pozantı
950-968 al_, 969-974 bz: Antakya;İskenderun
950-961 al_, 962-974 bz: Maraş;Gaziantep;Göksun
950-957 al_, 958-974 bz: Adıyaman;Kahta
950-966 ta_, 967-974 bz: Muş
950-970 al_, 971-974 hm_: Diyarbakır;Siirt;Hasankeyf;Viranşehir;Urfa;Siverek
950-974 al_: Birecik;Kilis
950-961 arm_, 962-974 ka_: Kars""")
linha('anat','TR','al_ 950-970, hm_ 971-974: Silvan@38.14,41.00;Çermik@38.14,39.45')
linha('anat','TR','bz 950-974: Harput Sul@38.62,39.25;Çemişgezek@39.06,38.91')
# Cáucaso: Ganja salarida até os xadádidas (971)
muda('cauc','950-970 tr_, 971-974 xg_: Ganja;Barda;Shamkir')
# Pérsia: Kerman dos Banu Ilyas até 967; Kermanshah e o Luristão dos hasanuídas desde c. 960
muda('pers',"""950-967 il_, 968-974 qw_: Kerman;Jiroft;Kahnuj;Bam;Sirjan;Rafsanjan;Baft
950-958 ry_, 959-974 hw_: Khorramabad;Kermanshah;Sanandaj""")
# Afeganistão: Gázni e Cabul dos Lawiks até Alp-Tegin (962); a facção é a mesma, o nome muda
# Índia: Tondaimandalam dos Rashtrakutas depois de Takkolam (949) até c. 966
muda('india',"""950-965 wc_, 966-974 cl_: Nellore;Chittoor;Tirupati;Vellore;Chingleput;Arcot;Madras;Gingee;Tiruvannamalai;Villupuram;Kavali;Tirupattur;Krishnagiri;Dharmapuri
950-972 wc_, 973-974 cl_: Gurramkonda;Madanapalle;Cuddapah;Jammalamadugu;Proddatur
950-972 wc_, 973-974 pm: Hoshangabad;Khandwa""")
# Magrebe: a Ifríquia e o Magrebe central dos fatímidas até al-Muizz partir para o Egito (fim de 972)
tudo('tun','zi_','950-971 ft_, 972-974 zi_'); muda('saara','950-957 yl_, 958-971 ft_, 972-974 zi_: Tlemcen;Oran;Mascara;Sebdou;Saïda;Mostaganem;Arzew'); tudo('saara','zi_','950-971 ft_, 972-974 zi_')
muda('mar','950-973 id_, 974 cc_: Ksar el-Kebir;Ouezzane;Al Hoceima Sul;Tétouan;Chefchaouen'); tudo('mar','cc_','950-958 fz_, 959-973 ft_, 974 cc_'); tudo('mar','mi_','950-958 mi_, 959-962 ft_, 963-974 mi_')
# China: a costa norte do Jiang dos Tang do Sul até 958; Shu, Chu, Jingnan e Han do Sul até os Song os tomarem; Taiyuan só separada desde 951; os distritos ao sul de Pequim (Ying e Mo) dos Liao até 959
tudo('china','nh_','950 yu, 951-974 nh_')
muda('china',"""950-974 st_: Zhenjiang;Wuxi;Changzhou
950-973 st_, 974 yu: Ma'anshan;Chizhou
950-957 st_, 958-974 yu: Hexian;Gaoyou;Yancheng;Wuhan
950-962 hn_, 963-974 yu: Xiangtan
950-970 sh2_, 971-974 yu: Shantou;Baise
950 hn_, 951-970 sh2_, 971-974 yu: Hechi""")
junta('china','CN',"""st_ 950-957, yu 958-974: Yangzhou@32.39,119.42;Taizhou JS@32.46,119.92;Huai'an@33.5,119.14;Chuzhou@32.3,118.32;Hefei@31.86,117.28;Shouxian@32.58,116.78;Lu'an@31.74,116.52;Anqing@30.53,117.05;Huanggang@30.45,114.87;Qichun@30.23,115.43;Bengbu@32.93,117.36
st_ 950-957, yu 958-974: Hanyang@30.55,114.2
yu 950-974: Xuzhou@34.26,117.19;Suqian@33.96,118.28;Suzhou AH@33.64,116.98;Fuyang@32.9,115.82;Xinyang@32.13,114.07;Anlu@31.26,113.69;Xiangyang@32.03,112.14;Suizhou@31.69,113.37;Ankang@32.69,109.02;Shangluo@33.87,109.94;Xi'an@34.27,108.95;Luoyang@34.62,112.45;Kaifeng@34.8,114.31;Linfen@36.09,111.52;Changzhi@36.2,113.12;Shijiazhuang@38.04,114.51;Xingtai@37.07,114.5;Dezhou@37.44,116.36;Jinan@36.65,117.0
st_ 950-974: Wuhan Leste@30.4,114.45;Xianning@29.84,114.32
sh_ 950-964, yu 965-974: Chengdu@30.66,104.06;Mianyang@31.47,104.68;Guangyuan@32.44,105.84;Hanzhong@33.07,107.03;Leshan@29.55,103.77;Yibin@28.75,104.64;Luzhou@28.87,105.44;Chongqing@29.56,106.55;Nanchong@30.84,106.11;Dazhou@31.21,107.47;Wanzhou@30.81,108.41;Fengjie@31.02,109.46;Fuling@29.72,107.39;Ya'an@29.98,103.0
sh_ 950-954, yu 955-974: Tianshui@34.58,105.72;Longnan@33.39,104.92;Fengxian@33.91,106.52
yu 950-974: Baoji@34.36,107.14;Pingliang@35.54,106.67
jn_ 950-962, yu 963-974: Jingzhou@30.33,112.24;Yichang@30.7,111.29;Zigui@30.83,110.98;Shashi@30.31,112.25
hn_ 950-962, yu 963-974: Changsha@28.23,112.94;Yueyang@29.36,113.13;Changde@29.03,111.7;Hengyang@26.89,112.57;Yongzhou@26.42,111.61;Shaoyang@27.24,111.47;Zhuzhou@27.83,113.13;Yiyang@28.55,112.36;Loudi@27.7,112.0;Jishou@28.31,109.74;Huaihua@27.57,110.0
hn_ 950, sh2_ 951-970, yu 971-974: Guilin@25.27,110.29;Hezhou@24.4,111.57;Chenzhou@25.77,113.01;Liuzhou@24.33,109.42
sh2_ 950-970, yu 971-974: Guangzhou@23.13,113.26;Shaoguan@24.81,113.6;Zhaoqing@23.05,112.46;Wuzhou@23.48,111.28;Nanning@22.82,108.32;Zhanjiang@21.27,110.36;Qinzhou@21.98,108.65;Maoming@21.66,110.92;Chaozhou@23.66,116.62;Meizhou@24.29,116.12;Huizhou@23.11,114.41;Yulin GX@22.65,110.18;Haikou@20.03,110.33;Sanya@18.25,109.5;Danzhou@19.52,109.58
li_ 950-958, yu 959-974: Hejian@38.44,116.09;Renqiu@38.71,116.1;Xiongxian@38.99,116.1;Bazhou@39.11,116.39
yu 950-974: Cangzhou@38.3,116.84;Baoding@38.87,115.46;Dingzhou@38.52,114.99""")
o=open('pontos74.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 950-974 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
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
import sys; sys.path.insert(0,'/home/user'); import segue; segue.conserta('pontos74.txt')   # acertos comuns a vários blocos
# o Afeganistão, o Tadjiquistão e a Transoxiana são desenhados juntos (região tra)
L_=open('pontos74.txt').read().splitlines(); open('pontos74.txt','a').write('\n'.join('tra|'+l.split('|',1)[1] for l in L_ if l.split('|')[0] in('badk','afeg'))+'\n')

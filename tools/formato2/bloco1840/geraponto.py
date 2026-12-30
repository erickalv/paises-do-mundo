"""Monta pontos34.txt: parte das cidades de 1870 (pontos34_base.txt, do bloco 1870-1899), troca a facção nas que mudaram de mão
em 1840-1869 e junta as regiões que só existem neste bloco. Datas: artigos da Wikipedia citados em docs/decisoes."""
import collections
Y0,Y1=1840,1869
base=[]   # (reg,cc,fac,cidade)
for l in open('pontos34_base.txt'):
    r,cc,f,an,t=l.rstrip('\n').split('|')
    for x in t.split(';'): base.append((r,cc,f,x))
TR=collections.defaultdict(list)   # (reg,cidade) -> [(a,b,fac)]; fora dos trechos vale a facção de 1870
def muda(reg,txt):
    """linhas 'anos fac: cidade;cidade'"""
    for l in txt.strip().splitlines():
        h,c=l.strip().split(': ',1); a,f=h.split(); a,_,b=a.partition('-')
        for x in c.split(';'):
            q=[b_ for b_ in base if b_[0]==reg and b_[3].split('@')[0].split('#')[0]==x.strip()]; assert q,(reg,x); TR[reg,x.strip()].append((int(a),int(b or a),f))
novo=[]
def nova(reg,cc,txt):
    for l in txt.strip().splitlines():
        if not l.strip() or l.strip()[0]=='#': continue
        h,c=l.strip().split(': ',1); p=h.split(); f=p[-1]
        for an in p[:-1]:
            a,_,b=an.partition('-'); novo.append((reg,cc,f,int(a),int(b or a),c))
# ---- África
muda('ao','''1840-1856 cay: Dakar
1840-1858 cay: Rufisque
1840-1863 cay: Thiès
1840-1864 cay: Tivaouane;Kébémer;Louga;Mékhé
1840-1854 wal: Dagana
1840-1853 fut: Podor
1840-1856 fut: Matam
1840-1858 bao: Kaolack;Joal-Fadiout;Mbour;Foundiougne
1840-1866 kab: Kolda;Vélingara;Gabú;Bafatá;Koundara
1840-1854 kaa: Kayes;Médine;Koniakary;Nioro du Sahel;Yélimané
1840-1865 x: Boké;Boffa
1840-1866 x: Benty
1840-1851 x: Dinguiraye
1840-1860 seg: Ségou;San
1861-1861 tuk: Ségou
1840-1861 mas: Mopti;Djénné;Bandiagara;Ténenkou;Niafunké;Tombouctou;Goundam
1840-1854 x: Bafoulabé
1840-1856 x: Koundian
1840-1842 x: Grand-Bassam;Assinie-Mafia;Aboisso
1840-1852 x: Dabou
1840-1860 lgk: Lagos;Ikorodu
1840-1862 yor: Badagry;Epe;Lekki
1840-1860 x: Bonthe
1860-1869 bol: Bolama''')
nova('ao','SN','1840-1854 wal: Richard Toll@16.46,-15.70;Nder@16.27,-15.88;Rosso Sénégal@16.49,-15.80')
nova('ao','GM','1840-1866 kab: Basse Santa Su@13.31,-14.22')
nova('ao','ML','''1840-1854 kaa: Diéma@14.55,-9.19;Troungoumbé@14.9,-8.9
1840-1860 seg: Markala@13.70,-6.08;Barouéli@13.08,-6.57;Niono@14.25,-5.99;Bla@12.95,-5.77
1861-1869 tuk: Markala@13.70,-6.08;Barouéli@13.08,-6.57;Niono@14.25,-5.99''')
muda('ac','''1840-1842 x: Libreville
1840-1861 x: Port-Gentil
1840-1859 x: Kasongo;Nyangwe
1840-1855 x: Bunkeya;Likasi;Lubumbashi;Kolwezi;Mitwaba
1840-1855 kaz: Kasenga;Pweto
1840-1856 x: Malanje
1840-1854 x: Ambriz
1840-1845 bor: Mao;Moussoro;Bol;Nokou;Rig Rig;Salal''')
base+=[('ac','CD','yek','Kasenga2@-10.3,28.4')] if 0 else []
muda('az','''1840-1863 kol: Mongu;Senanga;Kalabo;Sesheke;Lukulu;Kaoma;Livingstone;Kazungula;Lealui;Shang'ombo;Rivungo;Kalabo Oeste
1840-1863 x: Zambezi;Lumbala N'guimbo;Ninda
1840-1855 x: Chililabombwe
1840-1854 x: Mzimba
1840-1864 x: Chipata;Chadiza;Ntcheu
1840-1861 x: Zumbo''')
muda('ae','''1840-1859 x: Iringa;Mafinga;Kilolo;Pawaga''')
muda('sul','''1840-1863 nam: Okahandja;Otjimbingwe;Karibib
''')
muda('ch','''1840-1854 xoa: Ankober;Debre Berhan;Fiche
1865-1869 xoa: Ankober;Debre Berhan;Fiche
1840-1864 ot: Massawa;Arkiko
1840-1869 cla: Berbera;Bulhar
1840-1848 cla: Zeila
1840-1842 cla: Mogadíscio;Merca;Brava;Warsheikh
1840-1868 cla: Kismayo''')
muda('sud','''1840-1864 ot: Suakin;Port Sudan
1840-1862 nil: Kodok;Malakal;Renk''')
muda('saara','''1840-1851 tri: Laghouat;Djelfa;El Bayadh
1852-1852 tri: El Bayadh
1840-1853 tri: Touggourt;El Oued
1840-1843 tri: Biskra
1840-1850 tri: Tébessa
1840-1848 tri: Bou Saâda
1840-1841 abk: Tlemcen''')
nova('saara','DZ','''1840-1869 fr: Mostaganem@35.93,0.09;Annaba@36.9,7.77;Skikda@36.88,6.91;Béjaïa@36.75,5.08;Médéa@36.26,2.75;Miliana@36.3,2.23;Cherchell@36.61,2.19;Blida@36.47,2.83;Guelma@36.46,7.43;Sétif@36.19,5.41;Jijel@36.82,5.77;El Kala@36.9,8.44;Mila@36.45,6.26;Arzew@35.85,-0.32;Boufarik@36.57,2.91
1840 abk: Mascara@35.4,0.14;Tiaret@35.37,1.32;Saïda@34.83,0.15;Boghar@35.91,2.72;Theniet El Had@35.87,2.03;Relizane@35.74,0.56
1841 abk: Theniet El Had@35.87,2.03;Tiaret@35.37,1.32;Saïda@34.83,0.15;Relizane@35.74,0.56
1841-1869 fr: Mascara@35.4,0.14;Boghar@35.91,2.72
1842 abk: Theniet El Had@35.87,2.03;Tiaret@35.37,1.32;Saïda@34.83,0.15
1842-1869 fr: Relizane@35.74,0.56
1843-1869 fr: Theniet El Had@35.87,2.03;Tiaret@35.37,1.32;Saïda@34.83,0.15
1840-1842 abk: Chlef@36.17,1.33;Sebdou@34.64,-1.33;Ténès@36.51,1.3;Tissemsilt@35.61,1.81;Frenda@35.07,1.04
1843-1869 fr: Chlef@36.17,1.33;Sebdou@34.64,-1.33;Ténès@36.51,1.3;Tissemsilt@35.61,1.81;Frenda@35.07,1.04
1840-1842 abk: Ksar Chellala@35.21,2.32;Ksar El Boukhari@35.89,2.75;Sour El Ghozlane@36.15,3.69
1843-1869 fr: Ksar Chellala@35.21,2.32;Ksar El Boukhari@35.89,2.75;Sour El Ghozlane@36.15,3.69
1840-1856 kab: Tizi Ouzou@36.71,4.05;Azazga@36.74,4.37;Larbaâ Nath Irathen@36.63,4.21;Aïn El Hammam@36.57,4.31;Azeffoun@36.89,4.42;Akbou@36.46,4.53;Bouira@36.38,3.9
1840-1852 kab: Collo@37.0,6.56;El Milia@36.75,6.27;Kherrata@36.49,5.28
1853-1869 fr: Collo@37.0,6.56;El Milia@36.75,6.27;Kherrata@36.49,5.28
1857-1869 fr: Tizi Ouzou@36.71,4.05;Azazga@36.74,4.37;Larbaâ Nath Irathen@36.63,4.21;Aïn El Hammam@36.57,4.31;Azeffoun@36.89,4.42;Akbou@36.46,4.53;Bouira@36.38,3.9
1840-1843 tri: Batna@35.56,6.17;Khenchela@35.43,7.14;Arris@35.26,6.35;M'Sila@35.7,4.54;Barika@35.39,5.37;Aïn Beïda@35.8,7.39
1844-1869 fr: Batna@35.56,6.17;Khenchela@35.43,7.14;Arris@35.26,6.35;M'Sila@35.7,4.54;Barika@35.39,5.37;Aïn Beïda@35.8,7.39
1840-1843 tri: Aflou@34.11,2.1;Ouled Djellal@34.43,5.07
1844-1851 tri: Aflou@34.11,2.1;Aïn Oussera@35.45,2.9''')
muda('wall','''1840-1861 w: Angol;Lebu
1840-1867 w: Cañete
1840-1860 w: Mulchén
1840-1866 w: Collipulli
1840-1868 w: Lumaco
1840-1865 w: Toltén''')
muda('puel','''1840-1862 p: Nueve de Julio;Lincoln
1840-1866 p: Olavarría
1840-1864 p: Tres Arroyos;Rawson;Trelew
1840-1855 p: Villa Mercedes
1840-1868 p: Venado Tuerto
1840-1869 p: Puerto Santa Cruz
1840-1853 p: Mar del Plata''')
# ---- China
muda('xinjiang','''1840-1863 q: Kashgar;Hotan;Aksu;Kuqa;Korla;Shache;Yanqi;Turpan;Ürümqi;Manas
1864-1864 q: Kashgar
1864-1866 kuc: Aksu;Kuqa;Korla;Yanqi
1864-1865 kuc: Shache
1864-1866 kho: Hotan
1864-1869 dun: Turpan;Ürümqi;Manas''')
nova('xinjiang','CN','''1840-1869 q: Bole@44.9,82.07;Jinghe@44.6,82.9
1840-1863 q: Yengisar@38.93,76.17;Baicheng@41.8,81.87;Yutian@36.86,81.67
1864 q: Yengisar@38.93,76.17
1865-1869 y: Yengisar@38.93,76.17
1864-1866 kuc: Baicheng@41.8,81.87
1867-1869 y: Baicheng@41.8,81.87;Yutian@36.86,81.67
1864-1866 kho: Yutian@36.86,81.67
1864-1869 dun: Fukang@44.15,87.98;Shihezi@44.3,86.03''')
muda('gansu','''1840-1862 q: Wuzhong;Lingwu;Hualong;Datong
1840-1861 q: Linxia Chengguanzhen;Xining
1840-1864 q: Jiuquan
1863-1868 d: Pingliang;Guyuan;Yinchuan
1866-1868 d: Qingyang''')
nova('gansu','CN','''1862 d: Dali Shaanxi@34.8,109.94;Weinan@34.5,109.47;Lintong@34.37,109.21
1840-1861 1863-1869 q: Dali Shaanxi@34.8,109.94;Weinan@34.5,109.47;Lintong@34.37,109.21
1840-1869 q: Yan'an@36.6,109.49;Baoji@34.36,107.24;Hanzhong@33.07,107.02;Yulin@38.28,109.73;Shangluo@33.87,109.93;Tongchuan@34.9,108.95;Ankang@32.68,109.02''')
muda('yunnan','''1840-1855 q: Dali;Weishan;Yunlong;Eryuan
1840-1860 q: Baoshan;Tengchong;Fengqing
1863-1868 p: Lijiang
1856-1868 p: Xiangyun;Heqing
1867-1869 p: Chuxiong''')
nova('yunnan','CN','''1867-1868 p: Lufeng@25.15,102.08;Yao'an@25.5,101.24
1840-1866 1869 q: Lufeng@25.15,102.08;Yao'an@25.5,101.24
1840-1869 q: Yongsheng@26.68,100.75;Yuanmou@25.7,101.87''')
# Taiping: cidades em poder de cada lado em 31/12
TP=dict(Mengshan='24.2,110.52|1851',Wuchang='30.55,114.3|1855',Hanyang='30.55,114.22|1852 1855',Nanjing='32.05,118.78|1853-1863',Zhenjiang='32.2,119.45|1853-1856',Guazhou='32.25,119.38|1853-1856',Anqing='30.51,117.05|1853-1860',Jiujiang='29.71,115.99|1853-1857',Hukou='29.74,116.22|1854-1857',Wuhu='31.33,118.38|1853-1861',Dangtu='31.56,118.49|1853-1861',Chizhou='30.66,117.48|1853-1861',
 Tongcheng='31.05,116.96|1853-1860',Shucheng='31.46,116.94|1853-1856',Hefei='31.86,117.28|1854 1858-1861',Chaohu='31.6,117.87|1854-1861',Lujiang='31.25,117.29|1853-1861',Wuwei='31.3,117.91|1853-1861',Huangmei='30.07,115.94|1854-1856',Huanggang='30.45,114.87|1853 1855',Daye='30.1,114.97|1855',Taihu='30.45,116.3|1854-1859',Qianshan='30.63,116.57|1854-1859',
 Gaoan='28.42,115.37|1855-1856',Zhangshu='28.06,115.54|1855-1857',Yichun='27.8,114.4|1855',Jian_JX='27.11,114.98|1856-1857',Fuzhou_JX='27.95,116.36|1856-1857',Nancheng_JX='27.55,116.64|1856-1857',Xuancheng='30.94,118.76|1856 1860-1861',Luan='31.75,116.5|1857',Quanjiao='32.09,118.27|1858-1862',Pukou='32.06,118.62|1858-1862',Liuhe='32.34,118.83|1858-1862',
 Danyang='32.0,119.57|1860-1863',Changzhou='31.78,119.97|1860-1863',Wuxi='31.57,120.29|1860-1862',Suzhou='31.3,120.6|1860-1862',Kunshan='31.38,120.95|1860-1862',Jiangyin='31.91,120.26|1860-1862',Changshu='31.65,120.74|1860-1862',Jiaxing='30.75,120.75|1860-1863',Yixing='31.36,119.82|1860-1863',Liyang='31.42,119.48|1860-1863',Jurong='31.95,119.16|1856 1860-1863',Lishui_JS='31.65,119.03|1856 1860-1863',Gaochun='31.33,118.88|1860-1863',Guangde='30.89,119.42|1860-1863',
 Hangzhou='30.27,120.16|1861-1863',Yuhang='30.27,119.94|1861-1863',Huzhou='30.87,120.09|1862-1863',Shaoxing='30.0,120.58|1861-1862',Ningbo='29.88,121.55|1861',Jinhua='29.08,119.65|1861-1862',Lanxi='29.21,119.46|1861-1862',Jiande='29.48,119.28|1861-1862',Yiwu='29.31,120.07|1861-1862',Zhuji='29.71,120.24|1861-1862',Linhai='28.85,121.12|1861',Lishui_ZJ='28.45,119.92|1861',Tonglu='29.79,119.68|1861-1862',Haining='30.51,120.68|1861-1863',Cixi='30.17,121.23|1861',Fenghua='29.65,121.4|1861',
 Zhangzhou='24.51,117.65|1864',Longyan='25.08,117.02|1864',Zhangping='25.29,117.42|1864',Meizhou='24.29,116.12|1865')
QG={'1840-1869':'Beijing@39.9,116.4;Jinan@36.65,117.1;Kaifeng@34.8,114.3;Xinyang@32.12,114.08;Xiangyang@32.02,112.13;Yichang@30.69,111.29;Jingzhou@30.33,112.24;Yueyang@29.37,113.1;Changsha@28.2,112.97;Hengyang@26.89,112.6;Guilin@25.27,110.28;Zhaoping@24.17,110.81;Lipu@24.49,110.39;Teng@23.37,110.91;Nanchang@28.68,115.88;Ganzhou@25.85,114.94;Shangrao@28.45,117.97;Jingdezhen@29.29,117.2;Fuzhou@26.06,119.3;Xiamen@24.48,118.08;Quanzhou@24.91,118.58;Sanming@26.26,117.63;Nanping@26.64,118.17;Changting@25.84,116.36;Chaozhou@23.66,116.62;Heyuan@23.73,114.69;Huizhou GD@23.11,114.4;Wenzhou@28.0,120.67;Quzhou@28.94,118.87;Shanghai@31.22,121.47;Nantong@32.01,120.86;Taizhou JS@32.49,119.9;Yangzhou@32.39,119.43;Huaian@33.6,119.02;Xuzhou@34.27,117.18;Chuzhou@32.3,118.3;Bengbu@32.94,117.36;Shouxian@32.57,116.78;Huangshi@30.2,115.04;Macheng@31.17,115.01;Suizhou@31.72,113.37;Xianning@29.84,114.32;Pingxiang@27.62,113.85;Huangshan@29.87,118.43;Qimen@29.86,117.71;Zhoushan@30.0,122.1;Yugan@28.7,116.69;Xinyu@27.8,114.92;Yingtan@28.24,117.03;Ruijin@25.88,116.02;Xingning@24.14,115.73;Dabu@24.35,116.7;Yancheng@33.35,120.16;Jinggangshan@26.57,114.17;Guangzhou@23.13,113.26;Lichuan JX@27.28,116.9;Suixian@31.7,113.4;Pingjiang@28.7,113.58;Tongshan@29.6,114.5;Liuan Oeste@31.7,115.9'}
def anosde(s):
    o=set()
    for p in s.split(): a,_,b=p.partition('-'); o|=set(range(int(a),int(b or a)+1))
    return o
def faixas(ys):
    ys=sorted(ys); o=[]
    for y in ys:
        if o and o[-1][1]==y-1: o[-1][1]=y
        else: o.append([y,y])
    return o
for k,v in TP.items():
    c,a=v.split('|'); A=anosde(a); nm=k.replace('_',' ')
    for f,S in(('t',A),('q',set(range(1851,1866))-A)):
        for i,j in faixas(S): novo.append(('taiping','CN',f,i,j,f'{nm}@{c}'))
nova('taiping','CN','1851-1865 q: '+QG['1840-1869'])
nova('guangxi','CN','''1855-1860 dc: Guiping@23.39,110.08;Pingnan GX@23.54,110.39;Guigang@23.11,109.6
1857-1860 dc: Wuzhou@23.48,111.28
1855-1856 q: Wuzhou@23.48,111.28
1857 dc: Liuzhou@24.33,109.41
1855-1856 1858-1860 q: Liuzhou@24.33,109.41
1855-1860 q: Yulin GX@22.65,110.15;Guilin@25.27,110.28;Nanning@22.82,108.32;Hezhou@24.41,111.55;Zhaoqing@23.05,112.45;Laibin@23.75,109.23;Mengshan@24.2,110.52;Rongxian@22.86,110.55;Luoding@22.77,111.57;Binyang@23.21,108.81;Cenxi@22.92,110.99''')
nova('nian','CN','''1855-1862 ni: Guoyang@33.5,116.21;Mengcheng@33.27,116.56;Lixin@33.14,116.2
1855-1862 q: Bozhou@33.85,115.78;Suzhou AH@33.64,116.98;Bengbu@32.94,117.36;Fuyang@32.9,115.82;Huaibei@33.96,116.8;Shangqiu@34.41,115.65;Yongcheng@33.94,116.45;Xuzhou@34.27,117.18;Shouxian@32.57,116.78;Fengtai@32.71,116.72;Zhoukou@33.63,114.63;Xinyang@32.12,114.08''')
# ---- Índia, 31/12/1857
nova('sepoy','IN','''1857 re: Lucknow@26.85,80.95;Bareilly@28.35,79.42;Shahjahanpur@27.88,79.9;Moradabad@28.84,78.77;Bijnor@29.37,78.14;Budaun@28.04,79.12;Pilibhit@28.63,79.8;Jhansi@25.45,78.57;Kalpi@26.12,79.73;Farrukhabad@27.39,79.58;Gorakhpur@26.76,83.37;Faizabad@26.77,82.14;Gonda@27.13,81.95;Bahraich@27.57,81.6;Sultanpur@26.26,82.07;Hardoi@27.4,80.13;Sitapur@27.56,80.68;Lakhimpur@27.95,80.78;Banda@25.48,80.33;Rae Bareli@26.23,81.23;Basti@26.8,82.73;Barabanki@26.93,81.19;Pratapgarh@25.9,81.95;Rampur Norte@28.5,79.1;Lalitpur@24.69,78.41;Orai@25.99,79.45
1857 br: Delhi@28.65,77.23;Meerut@28.98,77.71;Agra@27.18,78.02;Aligarh@27.88,78.08;Kanpur@26.46,80.33;Allahabad@25.44,81.84;Varanasi@25.32,83.0;Jaunpur@25.75,82.69;Azamgarh@26.07,83.18;Patna@25.6,85.12;Etawah@26.78,79.02;Mainpuri@27.24,79.02;Fatehpur@25.93,80.81;Rampur@28.81,79.03;Saharanpur@29.97,77.55;Dehradun@30.32,78.03;Nainital@29.38,79.45;Gwalior@26.22,78.18;Rewa@24.53,81.3;Sagar@23.84,78.74;Datia@25.67,78.46;Chhatarpur@24.92,79.59;Chhapra@25.78,84.75;Bettiah@26.8,84.5;Mathura@27.5,77.67;Deoria@26.5,83.79;Mirzapur@25.15,82.57;Shivpuri@25.42,77.66;Panna@24.72,80.19;Ballia@25.76,84.15;Hathras@27.6,78.05;Almora@29.6,79.66;Satna@24.6,80.83''')
# ---- Hungria, 31/12/1848
nova('hungria','HU,SK,RO,RS,HR','''1848 h: Budapest;Debrecen;Szeged;Komárom;Komárno;Miskolc;Eger;Pécs;Székesfehérvár;Veszprém;Kecskemét;Szolnok;Nyíregyháza;Békéscsaba;Szekszárd;Kaposvár;Baja;Salgótarján;Siófok;Osijek;Novi Sad;Subotica;Sombor;Zrenjanin;Kikinda;Vršac;Oradea;Satu Mare#Satu Mare;Baia Mare;Zalău;Cluj-Napoca;Dej;Bistrița;Banská Bystrica;Zvolen;Lučenec;Rimavská Sobota;Banská Štiavnica;Munkács@48.44,22.72;Ungvár@48.62,22.3;Sighetu Marmației;Levice;Nové Zámky;Carei;Hódmezővásárhely
1848 i: Győr;Sopron;Szombathely;Zalaegerszeg;Nagykanizsa;Mosonmagyaróvár;Bratislava;Trnava;Nitra;Trenčín;Žilina;Košice;Prešov;Bardejov;Poprad;Humenné;Sibiu;Brașov;Alba Iulia;Târgu Mureș;Mediaș;Sighișoara;Hunedoara;Deva;Timișoara;Arad;Lugoj;Reșița;Pančevo;Sremski Karlovci;Bela Crkva;Titel@45.2,20.3;Virovitica;Bjelovar;Čakovec;Slavonski Brod;Vinkovci;Vukovar;Sremska Mitrovica;Miercurea-Ciuc;Zagreb''')
# ---- México
MXT=dict(Mexico='19.43,-99.13',Puebla='19.04,-98.2',Veracruz='19.2,-96.13',Xalapa='19.53,-96.92',Orizaba='18.85,-97.1',Cordoba='18.88,-96.93',Tehuacan='18.46,-97.39',Toluca='19.29,-99.66',Cuernavaca='18.92,-99.23',Pachuca='20.12,-98.73',Tulancingo='20.08,-98.36',Queretaro='20.59,-100.39',Guanajuato='21.02,-101.26',Leon='21.12,-101.68',SanLuisPotosi='22.15,-100.98',Aguascalientes='21.88,-102.3',Zacatecas='22.77,-102.58',Guadalajara='20.67,-103.35',Colima='19.24,-103.72',Tepic='21.5,-104.9',Mazatlan='23.24,-106.42',Culiacan='24.8,-107.39',Durango='24.02,-104.65',Monterrey='25.67,-100.31',Saltillo='25.42,-101.0',Parras='25.44,-102.18',Matamoros='25.87,-97.5',Camargo='26.31,-98.83',Victoria='23.74,-99.15',Tampico='22.26,-97.87',Morelia='19.7,-101.19',Uruapan='19.42,-102.06',Huetamo='18.63,-100.9',Zitacuaro='19.44,-100.36',Tlapa='17.55,-98.58',Acapulco='16.86,-99.88',Chilpancingo='17.55,-99.5',Oaxaca='17.06,-96.72',Tehuantepec='16.32,-95.24',Tlacotalpan='18.61,-95.66',Villahermosa='17.99,-92.93',Tuxtla='16.75,-93.12',SanCristobal='16.74,-92.64',Campeche='19.84,-90.53',Merida='20.97,-89.62',Carmen='18.65,-91.82',Valladolid='20.69,-88.2',Chihuahua='28.64,-106.09',Parral='26.93,-105.67',PasoDelNorte='31.74,-106.49',Guaymas='27.92,-110.9',Hermosillo='29.07,-110.96',Ures='29.43,-110.39',Alamos='27.02,-108.94',LaPaz='24.14,-110.31',SanJoseCabo='23.06,-109.7',Mulege='26.89,-111.98',Ensenada='31.87,-116.6',PiedrasNegras='28.7,-100.52',Monclova='26.91,-101.42',Matehuala='23.65,-100.64',Huejutla='21.14,-98.42',Tuxpan='20.96,-97.4',Perote='19.56,-97.24',Tlaxcala='19.32,-98.24',Huajuapan='17.8,-97.78',Tlaxiaco='17.27,-97.68',Pochutla='15.74,-96.47',Tapachula='14.9,-92.26',Coatzacoalcos='18.14,-94.46',NuevoLaredo='27.48,-99.52',Tula='23.0,-99.71',Fresnillo='23.17,-102.87',Celaya='20.52,-100.81',Zamora='19.98,-102.28',Autlan='19.77,-104.37',Manzanillo='19.05,-104.32',Coalcoman='18.78,-103.16')
def mex(reg,ano,f,cid,g='mx'):
    s=set(cid.split()); assert s<=set(MXT),s-set(MXT)
    for k,c in MXT.items(): novo.append((reg,'MX',f if k in s else g,ano,ano,f'{k}@{c}'))
mex('mexguerra',1846,'us','Monterrey Saltillo Parras Matamoros Camargo Tampico Victoria PasoDelNorte')
mex('mexguerra',1847,'us','Mexico Puebla Veracruz Xalapa Perote Pachuca Tampico Matamoros Camargo Monterrey Saltillo Mazatlan Guaymas LaPaz SanJoseCabo Carmen Tlaxcala Victoria') if 0 else mex('mexguerra',1847,'us','Mexico Puebla Veracruz Xalapa Perote Pachuca Tampico Matamoros Camargo Monterrey Saltillo Mazatlan Guaymas LaPaz SanJoseCabo Carmen')
CV='Mexico Puebla Toluca Cuernavaca Queretaro Guanajuato Leon Celaya SanLuisPotosi Guadalajara Tepic Orizaba Cordoba Xalapa Perote Tlaxcala Tehuacan Tulancingo Pachuca Colima Matehuala'
mex('reforma',1858,'co',CV); mex('reforma',1859,'co',CV+' Oaxaca Huajuapan')
E1='Mexico Puebla Veracruz Xalapa Perote Orizaba Cordoba Tehuacan Tlaxcala Toluca Cuernavaca Pachuca Tulancingo Queretaro Celaya Guanajuato Leon SanLuisPotosi Aguascalientes Morelia Tampico Zamora'
E2=E1+' Carmen Campeche Merida Valladolid Guadalajara Zacatecas Fresnillo Durango Monterrey Saltillo Matamoros Colima Manzanillo Mazatlan Tepic Autlan Matehuala Victoria Tula Huejutla Tuxpan Uruapan Camargo'
mex('imperio',1862,'fr','Veracruz Orizaba Cordoba Xalapa'); mex('imperio',1863,'fr',E1+' Carmen Merida Valladolid Matehuala'); mex('imperio',1864,'im',E2)
mex('imperio',1865,'im',E2.replace(' Camargo','').replace(' Victoria','')+' Oaxaca Huajuapan Tehuantepec Acapulco Guaymas Hermosillo Ures Alamos Chihuahua LaPaz'); mex('imperio',1866,'im','Mexico Puebla Veracruz Orizaba Cordoba Tehuacan Tlaxcala Toluca Cuernavaca Queretaro Celaya Guanajuato Leon Morelia Tulancingo Campeche Merida Valladolid Carmen')
nova('dominicana','DO','''1863 re: Santiago@19.45,-70.7;Puerto Plata@19.7,-70.69;Moca@19.39,-70.52;La Vega@19.22,-70.53;Monte Cristi@19.85,-71.65;Dajabón@19.55,-71.71;San Francisco de Macorís@19.3,-70.25;Cotuí@19.05,-70.15;Bonao@18.94,-70.41;Monte Plata@18.81,-69.78
1864 re: Santiago@19.45,-70.7;Imbert@19.75,-70.83;Moca@19.39,-70.52;La Vega@19.22,-70.53;Dajabón@19.55,-71.71;San Francisco de Macorís@19.3,-70.25;Cotuí@19.05,-70.15;Bonao@18.94,-70.41;Monte Plata@18.81,-69.78;San Juan@18.81,-71.23;Neiba@18.48,-71.42;Mao@19.55,-71.08;Barahona@18.21,-71.1
1863 es: Santo Domingo@18.48,-69.9;Samaná@19.2,-69.34;El Seibo@18.77,-69.04;Higüey@18.62,-68.71;Azua@18.45,-70.73;Baní@18.28,-70.33;San Cristóbal@18.42,-70.1;San Juan@18.81,-71.23;Neiba@18.48,-71.42;Barahona@18.21,-71.1;La Romana@18.43,-68.97
1864 es: Santo Domingo@18.48,-69.9;Samaná@19.2,-69.34;El Seibo@18.77,-69.04;Higüey@18.62,-68.71;Azua@18.45,-70.73;Baní@18.28,-70.33;San Cristóbal@18.42,-70.1;La Romana@18.43,-68.97;Monte Cristi@19.85,-71.65;Puerto Plata@19.7,-70.69''')
# ---- Estados Unidos: Guerra Civil
SUL=dict(Alexandria='38.80,-77.05|',Wheeling='40.06,-80.72|',Charleston_WV='38.35,-81.63|',Beverly='38.84,-79.88|',Romney='39.34,-78.76|1861',Lewisburg='37.8,-80.45|1861-1864',Winchester='39.19,-78.16|1861',Leesburg='39.12,-77.56|1861',Manassas='38.75,-77.47|1861',Culpeper='38.47,-78.0|1861-1862',Fredericksburg='38.3,-77.46|1861-1863',Staunton='38.15,-79.07|1861-1864',Harrisonburg='38.45,-78.87|1861-1864',Richmond='37.54,-77.44|1861-1864',Petersburg='37.23,-77.4|1861-1864',CityPoint='37.31,-77.29|1861-1863',Norfolk='36.85,-76.29|1861',Hampton='37.03,-76.35|',Williamsburg='37.27,-76.71|1861',Lynchburg='37.41,-79.14|1861-1864',Danville='36.59,-79.4|1861-1864',Wytheville='36.95,-81.08|1861-1864',Bristol='36.6,-82.18|1861-1864',Charlottesville='38.03,-78.48|1861-1864',Accomac='37.72,-75.67|',
 Louisville='38.25,-85.76|',Lexington='38.04,-84.5|',Paducah='37.08,-88.6|',BowlingGreen='36.99,-86.44|1861',Hopkinsville='36.87,-87.49|1861',Columbus_KY='36.76,-89.1|1861',Somerset='37.09,-84.6|',Pikeville='37.48,-82.52|',Owensboro='37.77,-87.11|',Middlesboro='36.61,-83.72|1861-1862',
 StLouis='38.63,-90.2|',JeffersonCity='38.58,-92.17|',Springfield='37.21,-93.29|1861',KansasCity='39.1,-94.58|',Rolla='37.95,-91.77|',NewMadrid='36.59,-89.53|1861',Joplin='37.08,-94.51|1861',PoplarBluff='36.76,-90.39|1861',CapeGirardeau='37.31,-89.52|',Sedalia='38.7,-93.23|',Kirksville='40.19,-92.58|',StJoseph='39.77,-94.85|',Osceola='38.05,-93.7|1861',
 Nashville='36.16,-86.78|1861',Memphis='35.15,-90.05|1861',Jackson_TN='35.61,-88.81|1861',Clarksville='36.53,-87.36|1861',Murfreesboro='35.85,-86.39|1861-1862',Tullahoma='35.36,-86.21|1861-1862',Chattanooga='35.05,-85.31|1861-1862',Knoxville='35.96,-83.92|1861-1862',Greeneville='36.16,-82.83|1861-1864',Cookeville='36.16,-85.5|1861-1862',Columbia_TN='35.62,-87.04|1861-1862',
 Fayetteville='36.06,-94.16|1861',FortSmith='35.39,-94.4|1861-1862',LittleRock='34.75,-92.29|1861-1862',Helena='34.53,-90.59|1861',PineBluff='34.23,-92.0|1861-1862',Camden='33.58,-92.83|1861-1864',Washington_AR='33.77,-93.68|1861-1864',Batesville='35.77,-91.65|1861-1863',Jonesboro='35.84,-90.7|1861-1864',Monticello_AR='33.63,-91.79|1861-1864',HotSprings='34.5,-93.05|1861-1864',
 Tahlequah='35.92,-94.97|1861-1862',FortGibson='35.8,-95.25|1861-1862',BoggyDepot='34.32,-96.31|1861-1864',FortWashita='34.1,-96.55|1861-1864',
 NewOrleans='29.95,-90.07|1861',BatonRouge='30.45,-91.15|1861',PortHudson='30.68,-91.27|1861-1862',MorganCity='29.7,-91.21|1861-1862',Opelousas='30.53,-92.08|1861-1864',LakeCharles='30.23,-93.22|1861-1864',Alexandria_LA='31.31,-92.45|1861-1864',Shreveport='32.52,-93.75|1861-1864',Monroe='32.51,-92.12|1861-1864',
 Vicksburg='32.35,-90.88|1861-1862',Natchez='31.56,-91.4|1861-1862',Jackson='32.3,-90.18|1861-1864',Meridian='32.36,-88.7|1861-1864',Tupelo='34.26,-88.7|1861-1864',Corinth='34.93,-88.52|1861 1864',Greenville_MS='33.41,-91.06|1861-1864',Oxford='34.37,-89.52|1861-1864',Hattiesburg='31.33,-89.29|1861-1864',Biloxi='30.4,-88.89|1861-1864',ShipIsland='30.22,-88.95|',
 Mobile='30.69,-88.04|1861-1864',DauphinIsland='30.25,-88.11|1861-1863',Montgomery='32.37,-86.3|1861-1864',Selma='32.41,-87.02|1861-1864',Tuscaloosa='33.21,-87.57|1861-1864',Birmingham='33.52,-86.8|1861-1864',Huntsville='34.73,-86.59|1861-1863',Decatur='34.61,-86.98|1861-1863',Dothan='31.22,-85.39|1861-1864',
 Atlanta='33.75,-84.39|1861-1864',Dalton='34.77,-84.97|1861-1863',Rome_GA='34.26,-85.16|1861-1863',Savannah='32.08,-81.09|1861-1863',Augusta='33.47,-81.97|1861-1864',Macon='32.84,-83.63|1861-1864',Columbus_GA='32.46,-84.99|1861-1864',Brunswick='31.15,-81.49|1861-1864',Valdosta='30.83,-83.28|1861-1864',Athens='33.96,-83.38|1861-1864',FortPulaski='32.03,-80.89|1861',
 Beaufort_SC='32.43,-80.67|',HiltonHead='32.2,-80.75|',Charleston='32.78,-79.93|1861-1864',Columbia='34.0,-81.03|1861-1864',Greenville_SC='34.85,-82.4|1861-1864',Florence='34.2,-79.76|1861-1864',Georgetown='33.38,-79.29|1861-1864',
 Wilmington='34.23,-77.94|1861-1864',Raleigh='35.78,-78.64|1861-1864',NewBern='35.11,-77.04|1861',Plymouth='35.87,-76.75|1861',Hatteras='35.22,-75.69|',ElizabethCity='36.3,-76.22|1861',Washington_NC='35.55,-77.05|1861',Goldsboro='35.38,-77.99|1861-1864',Charlotte='35.23,-80.84|1861-1864',Asheville='35.6,-82.55|1861-1864',Greensboro='36.07,-79.79|1861-1864',Fayetteville_NC='35.05,-78.88|1861-1864',MoreheadCity='34.72,-76.73|1861',
 Tallahassee='30.44,-84.28|1861-1864',Pensacola='30.42,-87.22|1861',Jacksonville='30.33,-81.66|1861-1863',StAugustine='29.89,-81.31|1861',LakeCity='30.19,-82.64|1861-1864',Gainesville='29.65,-82.32|1861-1864',Tampa='27.95,-82.46|1861-1864',KeyWest='24.56,-81.78|',Fernandina='30.67,-81.46|1861',Orlando='28.54,-81.38|1861-1864',FortMyers='26.64,-81.87|1861-1863',Marianna='30.77,-85.23|1861-1864',Miami='25.77,-80.19|1861-1864',CedarKey='29.14,-83.04|1861',
 Galveston='29.3,-94.8|1861 1863-1864',Houston='29.76,-95.37|1861-1864',Austin='30.27,-97.74|1861-1864',SanAntonio='29.42,-98.49|1861-1864',Dallas='32.78,-96.8|1861-1864',ElPaso='31.76,-106.49|1861',Brownsville='25.9,-97.5|1861-1862 1864',Laredo='27.51,-99.51|1861-1864',CorpusChristi='27.8,-97.4|1861-1864',Marshall='32.54,-94.37|1861-1864',Waco='31.55,-97.15|1861-1864',FortDavis='30.59,-103.89|1861',FortStockton='30.89,-102.88|1861-1864',Eagle_Pass='28.71,-100.49|1861-1864',SanAngelo='31.46,-100.44|1861-1864',Beaumont='30.09,-94.1|1861-1864',Mesilla='32.27,-106.8|1861')
NOR='Washington@38.9,-77.04;Cumberland MD@39.65,-78.76;Frederick@39.41,-77.41;Pt Lookout@38.04,-76.32;Salisbury MD@38.36,-75.6;Cincinnati@39.1,-84.51;Portsmouth OH@38.73,-83.0;Parkersburg@39.27,-81.56;Evansville@37.97,-87.57;Cairo@37.0,-89.18;Fort Scott@37.84,-94.71;Fort Riley@39.05,-96.8;Fort Larned@38.18,-99.22;Santa Fe@35.69,-105.94;Harrisburg@40.27,-76.88;Pittsburgh@40.44,-79.99;Altoona@40.51,-78.39;Columbus OH@39.96,-83.0;Indianapolis@39.77,-86.16;Springfield IL@39.8,-89.64;Quincy IL@39.93,-91.41;Lincoln NE@40.81,-96.7;Denver@39.74,-104.99;Fort Craig@33.64,-107.01;Las Vegas NM@35.59,-105.22'
for k,v in SUL.items():
    c,a=v.split('|'); A=anosde(a); 
    for f,S in(('c',A),('u',set(range(1861,1865))-A)):
        for i,j in faixas(S): novo.append(('civil','US',f,i,j,f'{k.replace("_"," ")}@{c}'))
nova('civil','US','1861-1864 u: '+NOR)
# ---- América do Sul
nova('farrapos','BR','''1840-1842 fa: Caçapava do Sul@-30.51,-53.49;São Gabriel@-30.34,-54.32;Alegrete@-29.78,-55.79;Bagé@-31.33,-54.1;Piratini@-31.45,-53.1;Santana do Livramento@-30.89,-55.53;Rosário do Sul@-30.25,-54.92;Uruguaiana@-29.75,-57.09;Dom Pedrito@-30.98,-54.67;Jaguarão@-32.56,-53.38;Santa Maria@-29.68,-53.8;São Borja@-28.66,-56.0;Itaqui@-29.13,-56.55;São Sepé@-30.16,-53.57;Quaraí@-30.39,-56.45;Santiago@-29.19,-54.87
1843 fa: Bagé@-31.33,-54.1;Piratini@-31.45,-53.1;Santana do Livramento@-30.89,-55.53;Dom Pedrito@-30.98,-54.67;Quaraí@-30.39,-56.45;Alegrete@-29.78,-55.79;Rosário do Sul@-30.25,-54.92
1843-1844 br: Caçapava do Sul@-30.51,-53.49;São Gabriel@-30.34,-54.32;Uruguaiana@-29.75,-57.09;Jaguarão@-32.56,-53.38;Santa Maria@-29.68,-53.8;São Borja@-28.66,-56.0;Itaqui@-29.13,-56.55;São Sepé@-30.16,-53.57;Santiago@-29.19,-54.87
1844 fa: Bagé@-31.33,-54.1;Santana do Livramento@-30.89,-55.53;Dom Pedrito@-30.98,-54.67
1844 br: Piratini@-31.45,-53.1;Quaraí@-30.39,-56.45;Alegrete@-29.78,-55.79;Rosário do Sul@-30.25,-54.92
1840-1844 br: Porto Alegre@-30.03,-51.23;Rio Grande@-32.03,-52.1;Pelotas@-31.77,-52.34;São José do Norte@-32.01,-52.04;Rio Pardo@-29.99,-52.38;Cachoeira do Sul@-30.04,-52.89;Cruz Alta@-28.64,-53.61;Passo Fundo@-28.26,-52.41;Vacaria@-28.51,-50.93;Torres@-29.33,-49.73;São Leopoldo@-29.76,-51.15;Lages@-27.82,-50.33;Santa Vitória do Palmar@-33.52,-53.37;Camaquã@-30.85,-51.81;Santo Ângelo@-28.3,-54.26;Erechim@-27.63,-52.27''')
nova('guerragrande','UY','''1843-1850 de: Montevideo@-34.9,-56.17
1845-1847 de: Colonia@-34.46,-57.84
1845-1846 de: Salto@-31.38,-57.96
1843-1844 1848-1850 ce: Colonia@-34.46,-57.84
1843-1844 1847-1850 ce: Salto@-31.38,-57.96
1843-1850 ce: Cerrito@-34.83,-56.17;Pando@-34.72,-55.96;Santiago Vázquez@-34.8,-56.35;Las Piedras@-34.73,-56.22;Canelones@-34.52,-56.28;San José@-34.34,-56.71;Rosario UY@-34.31,-57.35;Carmelo@-34.0,-58.28;Mercedes@-33.25,-58.03;Paysandú@-32.32,-58.08;Artigas@-30.4,-56.47;Constitución@-31.08,-57.85;Belén@-30.79,-57.78;Tacuarembó@-31.72,-55.98;Rivera@-30.9,-55.55;Melo@-32.37,-54.17;Treinta y Tres@-33.23,-54.38;Rocha@-34.48,-54.33;Maldonado@-34.9,-54.95;Durazno@-33.41,-56.5;Minas@-34.38,-55.24;Florida@-34.1,-56.21;Trinidad@-33.52,-56.9;Tarariras@-34.27,-57.62''')
nova('mtparaguai','BR','''1864-1867 py: Forte Coimbra@-19.92,-57.79
1864-1866 py: Dourados@-22.22,-54.81;Bela Vista@-22.11,-56.52;Antônio João@-22.19,-55.95
1865-1867 py: Corumbá@-19.01,-57.65;Albuquerque@-19.38,-57.43
1865-1866 py: Miranda@-20.24,-56.38;Nioaque@-21.14,-55.83;Aquidauana@-20.47,-55.79;Jardim@-21.48,-56.14
1864 br: Corumbá@-19.01,-57.65;Albuquerque@-19.38,-57.43;Miranda@-20.24,-56.38;Nioaque@-21.14,-55.83;Aquidauana@-20.47,-55.79;Jardim@-21.48,-56.14
1867 br: Miranda@-20.24,-56.38;Nioaque@-21.14,-55.83;Aquidauana@-20.47,-55.79;Jardim@-21.48,-56.14;Dourados@-22.22,-54.81;Bela Vista@-22.11,-56.52;Antônio João@-22.19,-55.95
1864-1867 br: Coxim@-18.51,-54.76;Cuiabá@-15.6,-56.1;Cáceres@-16.07,-57.68;Campo Grande@-20.44,-54.65;Poconé@-16.26,-56.62;Rondonópolis@-16.47,-54.64;Três Lagoas@-20.75,-51.68;Naviraí@-23.06,-54.19;Rio Brilhante@-21.8,-54.55;Porto Jofre@-17.36,-56.77''')
nova('aliados','PY','''1866-1868 al: Paso de Patria@-27.31,-58.58;Itapirú@-27.28,-58.65;Tuyutí@-27.2,-58.55
1866 py: Pilar@-26.86,-58.3;San Solano@-27.02,-58.4
1867-1868 al: Pilar@-26.86,-58.3;San Solano@-27.02,-58.4
1866-1867 py: Humaitá@-27.07,-58.5
1868 al: Humaitá@-27.07,-58.5;Villeta@-25.51,-57.56;Angostura@-25.6,-57.6;Villa Oliva@-26.01,-57.86;Lambaré@-25.35,-57.6
1866-1868 py: San Ignacio@-26.89,-57.03;Encarnación@-27.33,-55.87;Villarrica@-25.75,-56.43;Caacupé@-25.39,-57.14;Paraguarí@-25.62,-57.15;Concepción@-23.41,-57.43;Caazapá@-26.2,-56.37;San Pedro@-24.09,-57.08;Curuguaty@-24.47,-55.69;Yuty@-26.61,-56.25;Ayolas@-27.39,-56.9;San Juan Bautista@-26.68,-57.15;Laureles@-27.24,-57.49;Tacuaras@-26.8,-57.9
1866-1867 py: Villeta@-25.51,-57.56;Asunción@-25.29,-57.65;Villa Oliva@-26.01,-57.86
1868 py: Asunción@-25.29,-57.65
1869 al: Asunción@-25.29,-57.65;Pilar@-26.86,-58.3;Encarnación@-27.33,-55.87;Villarrica@-25.75,-56.43;Concepción@-23.41,-57.43;San Pedro@-24.09,-57.08;Caaguazú@-25.47,-56.02;San Estanislao@-24.66,-56.44;Horqueta@-23.34,-57.05;Ciudad del Este@-25.51,-54.61;Curuguaty@-24.47,-55.69;Bella Vista@-22.13,-56.52
1869 lo: Ygatimí@-24.13,-55.65;Panadero@-23.6,-55.6;Capitán Bado@-23.27,-55.53;Pedro Juan Caballero@-22.55,-55.73;Cerro Corá@-22.65,-56.0''')
nova('ingavi','PE','''1841 bo: Tacna@-18.01,-70.25;Arica@-18.48,-70.33;Iquique@-20.21,-70.15;Tarapacá@-19.92,-69.51;Moquegua@-17.19,-70.93;Puno@-15.84,-70.03;Juliaca@-15.5,-70.13;Juli@-16.21,-69.46
1841 pe: Arequipa@-16.4,-71.54;Ilo Norte@-17.1,-71.8;Ayaviri@-14.88,-70.59;Cusco@-13.53,-71.97;Macusani@-14.07,-70.43;Mollendo@-17.02,-72.02;Imata@-15.84,-71.09;Omate@-16.67,-70.98;Sandia@-14.32,-69.47''')
nova('guayaquil','EC','''1859 fr: Guayaquil@-2.19,-79.89;Machala@-3.26,-79.96;Babahoyo@-1.8,-79.53;Milagro@-2.13,-79.59;Santa Elena@-2.23,-80.86;Portoviejo@-1.05,-80.45;Manta@-0.95,-80.73;Jipijapa@-1.35,-80.58;Quevedo@-1.02,-79.46
1859 qu: Quito@-0.23,-78.52;Latacunga@-0.93,-78.62;Ambato@-1.24,-78.62;Riobamba@-1.67,-78.65;Guaranda@-1.59,-79.0;Cuenca@-2.9,-79.0;Loja@-3.99,-79.2;Alausí@-2.2,-78.85;Ibarra@0.35,-78.12;Esmeraldas@0.96,-79.65;Santo Domingo@-0.25,-79.17;Cañar@-2.56,-78.94;Zaruma@-3.69,-79.61;Bahía de Caráquez@-0.6,-80.42''')
nova('walker','NI','''1856 wa: Rivas@11.44,-85.83;San Juan del Sur@11.25,-85.87;San Jorge@11.46,-85.8;Tola@11.44,-85.94
1856 ni: Granada@11.93,-85.95;Nandaime@11.76,-86.05;Masaya@11.97,-86.09;Jinotepe@11.85,-86.2;Juigalpa@12.1,-85.37;San Carlos@11.12,-84.78;Peñas Blancas@11.21,-85.61;Altagracia@11.57,-85.58''')
# ---- Nova Zelândia
nova('kingitanga','NZ','''1858-1869 k: Te Kūiti@-38.33,175.17;Ōtorohanga@-38.19,175.21;Taumarunui@-38.88,175.26;Kawhia@-38.07,174.82;Piopio@-38.47,175.02
1858-1863 k: Te Awamutu@-38.01,175.32;Cambridge@-37.88,175.44;Hamilton@-37.79,175.28;Kihikihi@-38.04,175.34
1858-1862 k: Ngāruawāhia@-37.67,175.15;Rangiriri@-37.43,175.13
1863-1869 nz: Ngāruawāhia@-37.67,175.15;Rangiriri@-37.43,175.13
1864-1869 nz: Te Awamutu@-38.01,175.32;Cambridge@-37.88,175.44;Hamilton@-37.79,175.28;Kihikihi@-38.04,175.34
1858-1869 nz: Raglan@-37.8,174.88;Tuakau@-37.26,174.95;Auckland@-36.85,174.76;New Plymouth@-39.06,174.08;Whanganui@-39.93,175.05;Taupō@-38.69,176.07;Rotorua@-38.14,176.25;Tauranga@-37.69,176.17;Tūrangi@-38.99,175.81;Matamata@-37.81,175.77;Thames@-37.14,175.54;Mōkau@-38.7,174.62;Ohakune@-39.42,175.4;Whangamōmona@-39.14,174.74;Tokoroa@-38.22,175.87;Mercer@-37.28,175.05''')
# ---- Basotos a oeste do Caledon
nova('basoto','ZA','''1840-1865 b: Ladybrand@-29.19,27.46;Ficksburg@-28.87,27.88;Clocolan@-28.91,27.57;Fouriesburg@-28.62,28.21;Wepener@-29.73,27.03;Hobhouse@-29.53,27.14;Zastron@-30.3,27.08;Tweespruit Leste@-29.25,27.25
1840-1865 o: Bloemfontein@-29.12,26.21;Winburg@-28.52,27.01;Bethlehem@-28.23,28.31;Smithfield@-30.21,26.53;Rouxville@-30.42,26.84;Senekal@-28.32,27.62;Thaba Nchu@-29.21,26.84;Harrismith@-28.27,29.13;Marquard@-28.67,27.43;Dewetsdorp@-29.58,26.66;Reddersburg@-29.65,26.17;Excelsior@-28.94,27.06;Kestell@-28.31,28.7;Phuthaditjhaba@-28.53,28.82''')
# ---- Fezzan
nova('fezzan','LY','''1840-1841 f: Murzuq@25.92,13.92;Sabha@27.04,14.43;Ubari@26.59,12.78;Brak@27.55,14.27;Zuwayla@26.17,15.13;Al Qatrun@24.93,14.63;Waddan@29.16,16.14;Hun@29.12,15.95;Tmassah@26.37,15.8
1840-1841 o: Tripoli@32.89,13.19;Misrata@32.38,15.09;Mizda@31.45,12.98;Gharyan@32.17,13.02;Sirte@31.2,16.59;Awjila@29.11,21.29;Kufra@24.18,23.31;Ghadamis@30.13,9.5;Bani Walid@31.76,13.99;Zillah@28.55,17.56;Ghat@24.96,10.18;Shwayrif@29.99,14.27;Marada@29.22,19.2''')
# ---- saída
o=open('pontos34.txt','w'); o.write('# Quem mandava em cada cidade em 31/12, 1840-1869 (região|países|facção|anos|cidades). Gerado por geraponto.py.\n')
L=[]
for r,cc,f,x in base:
    k=(r,x.split('@')[0].split('#')[0]); tr=TR.get(k,[]); ant=set()
    for a,b,g in tr: L.append((r,cc,g,a,b,x)); assert not ant&set(range(a,b+1)),k; ant|=set(range(a,b+1))
    for a,b in faixas(set(range(Y0,Y1+1))-ant): L.append((r,cc,f,a,b,x))
G=collections.OrderedDict()
for r,cc,f,a,b,x in L: G.setdefault((r,cc,f,a,b),[]).append(x)
for (r,cc,f,a,b),X in G.items(): o.write(f'{r}|{cc}|{f}|{a}-{b}|{";".join(X)}\n')
G=collections.OrderedDict()
for r,cc,f,a,b,c in novo: G.setdefault((r,cc,f,a,b),[]).append(c)
for (r,cc,f,a,b),X in G.items(): o.write(f'{r}|{cc}|{f}|{a}-{b}|{";".join(X)}\n')

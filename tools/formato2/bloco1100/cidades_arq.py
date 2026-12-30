"""Prova do arquipélago indonésio (arquipelago.py), 1733-1910: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades_arq.py [b40-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b40-formas.json')); S=[s for s in S if s['y0']<=1910]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=p_=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b']):
            d=min(shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z)) for p in s['p'])
            if d==0: r=nome(s,y)
            elif d<1.5: p_=nome(s,y)
    r=r or p_   # a forma que contém o ponto; na falta dela, uma a menos de 1,5 km (porto na linha da costa)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)
T='''Siak 102.05 0.8|1733 Sultanato de Siak;1800 Sultanato de Siak;1857 Sultanato de Siak;1858 Índias Or
Pekanbaru 101.45 0.53|1749 Sultanato de Siak;1784 Sultanato de Siak;1870 Índias Or
Tanjung_Pura 98.43 3.9|1733 Principados malaios;1861 Principados malaios;1862 Índias Or
Medan 98.67 3.59|1750 Principados malaios;1814 Principados malaios;1861 Principados malaios;1863 Índias Or
Rengat 102.55 -0.4|1749 Sultanato de Indra;1837 Sultanato de Indra;1838 Índias Or
Jambi 103.6 -1.6|1733 Sultanato de Jambi;1820 Sultanato de Jambi;1833 Índias Or;1870 Índias Or
Bangko 102.27 -2.07|1800 Sultanato de Jambi;1840 Índias Or;1858 Alto Jambi;1903 Alto Jambi;1904 Índias Or
Balige 99.06 2.33|1733 Povos bat;1877 Povos bat;1882 Povos bat;1883 Índias Or
Tarutung 98.97 2.02|1850 Povos bat;1878 Índias Or
Kabanjahe 98.49 3.1|1749 Povos bat;1903 Povos bat;1904 Índias Or
Panyabungan 99.54 0.86|1750 Povos bat;1832 Povos bat;1840 Índias Or
Lampung 105.2 -5.38|1733 Sultanato de Banten;1749 Sultanato de Banten;1752 Índias Or
Mentok 105.3 -2.05|1733 Sultanato de Palem;1780 Sultanato de Palem;1811 Sultanato de Palem;1820 Índias Or
Palembang 104.76 -2.98|1733 Sultanato de Palem;1811 Sultanato de Palem;1820 Sultanato de Palem;1822 Índias Or
Bawomataluo 97.8 0.62|1750 Aldeias de Nias;1899 Aldeias de Nias;1905 Índias Or
Sambas 109.3 1.36|1733 Sultanato de Sambas;1811 Sultanato de Sambas;1818 Sultanato de Sambas;1819 Índias Or
Montrado 109.1 0.8|1740 Sultanato de Sambas;1776 Repúblicas kongsi;1853 Repúblicas kongsi;1854 Índias Or
Mandor 109.33 0.32|1749 Estados malaios e d;1777 República Lanfang;1883 República Lanfang;1884 Índias Or
Mempawah 108.98 0.36|1733 Estados malaios e d;1740 Sultanato de Memp;1786 Sultanato de Memp;1787 Índias Or
Pontianak 109.33 -0.03|1749 Estados malaios e d;1771 Sultanato de Pont;1778 Sultanato de Pont;1779 Índias Or
Sintang 111.5 0.07|1733 Estados malaios e d;1800 Estados malaios e d;1822 Índias Or/Sultanato de Banj
Tenggarong 116.99 -0.4|1733 Sultanato de Kutai;1782 Sultanato de Kutai;1843 Sultanato de Kutai;1844 Índias Or
Samarinda 117.15 -0.5|1800 Sultanato de Kutai;1850 Índias Or
Tanjung_Redeb 117.49 2.16|1749 Sultanato de Berau;1800 Sultanato de Berau;1833 Sultanato de Berau;1834 Índias Or
Tanjung_Selor 117.36 2.84|1749 Sultanato de Berau;1789 Sultanato de Bulung;1833 Sultanato de Bulung;1834 Índias Or
Long_Nawang 114.9 1.87|1733 Povos day;1850 Povos day;1893 Povos day;1894 Índias Or
Banjarmasin 114.6 -3.32|1733 Sultanato de Banj;1820 Sultanato de Banj;1840 Índias Or
Makassar 119.42 -5.14|1733 Índias Or;1790 Índias Or;1860 Índias Or
Malino 119.85 -5.25|1733 Sultanato de Gowa;1850 Sultanato de Gowa;1905 Índias Or
Watampone 120.33 -4.54|1733 Reino de Bone;1824 Reino de Bone;1859 Reino de Bone;1904 Reino de Bone;1905 Índias Or
Sengkang 120.03 -4.13|1740 Reino de Wajo;1904 Reino de Wajo;1906 Índias Or
Watansoppeng 119.88 -4.35|1749 Reinos bugis;1900 Reinos bugis;1905 Índias Or
Palopo 120.19 -3.0|1733 Reino de Luwu;1904 Reino de Luwu;1905 Índias Or
Rantepao 119.9 -2.97|1733 Povos tor;1905 Povos tor;1906 Índias Or
Majene 118.97 -3.52|1733 Reinos mand;1904 Reinos mand;1905 Índias Or
Palu 119.87 -0.9|1733 Reinos e povos do c;1823 Reinos e povos do c;1824 Índias Or
Tentena 120.64 -1.77|1749 Reinos e povos do c;1865 Reinos e povos do c;1904 Reinos e povos do c;1905 Índias Or
Baubau 122.63 -5.47|1733 Sultanato de But;1905 Sultanato de But;1906 Índias Or
Manado 124.86 1.45|1733 Índias Or;1800 Índias Or;1900 Índias Or
Gorontalo 123.06 0.58|1750 Índias Or;1880 Índias Or
Raba 118.75 -8.46|1733 Reinos de Sumb;1850 Reinos de Sumb;1905 Índias Or
Waingapu 120.24 -9.68|1733 Principados de Sumba;1865 Principados de Sumba;1866 Índias Or
Kupang 123.62 -10.19|1733 Índias Or;1800 Índias Or
Soe 124.28 -9.86|1733 Reinos de Timor;1748 Reinos de Timor;1749 Índias Or
Manokwari 134.0 -0.9|1733 Povos papuas;1850 Povos papuas;1897 Povos papuas;1898 Índias Or
Wamena 138.95 -4.1|1800 Povos papuas;1880 Povos papuas;1905 Índias Or
Padang 100.38 -0.95|1733 Índias Or;1780 Índias Or;1850 Índias Or
Banda_Aceh 95.32 5.53|1733 Sultanato de Aceh;1800 Sultanato de Aceh;1870 Sultanato de Aceh
Ambon 128.2 -3.68|1733 Índias Or;1900 Índias Or
Sukamara 111.17 -2.7|1749 Sultanato de Banj;1800 Sultanato de Banj;1830 Índias Or
Ketapang 109.98 -1.83|1740 Estados malaios e d;1777 Estados malaios e d;1790 Índias Or'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)

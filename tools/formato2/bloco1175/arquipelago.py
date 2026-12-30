"""Reinos, sultanatos e povos do arquipélago indonésio que governavam a si mesmos dentro da colônia "de papel" (1733-1904).
Usado pelo bloco 1733-1749 (zonas40.py) e, para os anos seguintes já publicados, pela emenda (emenda40.py).
Cada ilha é repartida uma vez só, pelas cidades (linha solta); o que muda com os anos é o dono de cada parte.
Datas: artigos da Wikipedia citados em FONTE; o ano final é o último 31/dez antes do domínio holandês de fato."""
from shapely.geometry import box
from shapely.ops import unary_union
from shapely import make_valid
from zonas import zona
from mundo import pol
IOH='Índias Orientais Holandesas'
def _p(t):
    o=[]
    for l in t.strip().splitlines():
        f,c=l.strip().split(': ')
        for x in c.split(';'): a,b=x.split('@')[1].split(','); o.append((float(a),float(b),f))
    return o
SUM="""x: Padang@-0.95,100.36;Pariaman@-0.62,100.12;Painan@-1.35,100.57;Indrapura@-2.05,100.9;Sibolga@1.74,98.78;Barus@2.01,98.4;Natal@0.55,99.12;Airbangis@0.2,99.38;Bukittinggi@-0.3,100.37;Payakumbuh@-0.22,100.63;Solok@-0.79,100.65;Sijunjung@-0.69,100.98;Pulau Punjung@-0.97,101.5;Lubuk Sikaping@0.13,100.17;Muko-Muko@-2.58,101.12;Bengkulu@-3.8,102.26;Curup@-3.47,102.52;Manna@-4.46,102.9;Krui@-5.19,103.93
x: Palembang@-2.98,104.76;Kayu Agung@-3.4,104.83;Muara Enim@-3.66,103.77;Sekayu@-2.89,103.84;Lubuklinggau@-3.3,102.86;Baturaja@-4.13,104.17;Martapura@-4.31,104.35;Muaradua@-4.54,104.08;Mesuji@-3.8,105.4;Bayung Lencir@-2.05,103.68;Surulangun@-2.62,102.75;Pagaralam@-4.02,103.25
x: Singkil@2.28,97.8;Subulussalam@2.65,98.0;Kutacane@3.49,97.8;Langsa@4.47,97.97;Kuala Simpang@4.28,98.06;Blangkejeren@4.0,97.33
la: Bandar Lampung@-5.43,105.26;Kotabumi@-4.83,104.9;Menggala@-4.47,105.25;Sukadana@-5.05,105.55;Kalianda@-5.73,105.6;Kota Agung@-5.5,104.62;Liwa@-5.03,104.07
ja: Jambi@-1.6,103.6;Muara Tembesi@-1.72,103.1;Kuala Tungkal@-0.82,103.46;Muara Sabak@-1.13,103.85
ju: Bangko@-2.07,102.27;Sarolangun@-2.3,102.7;Muara Bungo@-1.48,102.11;Muara Tebo@-1.49,102.44;Sungai Penuh@-2.06,101.39
in: Rengat@-0.4,102.55;Tembilahan@-0.32,103.16;Air Molek@-0.35,102.28;Teluk Kuantan@-0.53,101.58
si: Siak@0.8,102.05;Pekanbaru@0.53,101.45;Bengkalis@1.47,102.1;Dumai@1.67,101.45;Bagansiapiapi@2.16,100.81;Bangkinang@0.34,101.03;Pasir Pengaraian@0.85,100.33;Pangkalan Kerinci@0.4,101.86;Duri@1.27,101.2;Selat Panjang@1.02,102.71;Teluk Meranti@0.13,102.6
co: Medan@3.59,98.67;Binjai@3.6,98.49;Tanjung Pura@3.9,98.43;Pangkalan Brandan@4.02,98.28;Lubuk Pakam@3.55,98.87;Tebing Tinggi@3.33,99.16;Kisaran@2.98,99.62;Tanjung Balai@2.96,99.8;Rantau Prapat@2.1,99.83;Labuhan Bilik@2.52,100.15;Kota Pinang@1.86,100.08
bk: Kabanjahe@3.1,98.49;Tiga Binanga@3.1,98.22;Sidikalang@2.74,98.31;Salak@2.55,98.32;Pangururan@2.6,98.7;Pematang Siantar@2.96,99.06;Pematang Raya@2.98,98.87;Parapat@2.66,98.94
bt: Balige@2.33,99.06;Porsea@2.45,99.15;Dolok Sanggul@2.25,98.75
bs: Tarutung@2.02,98.97;Siborongborong@2.21,98.97
bm: Padang Sidempuan@1.38,99.27;Panyabungan@0.86,99.54;Sipirok@1.6,99.27;Gunung Tua@1.5,99.63;Sibuhuan@1.05,99.78;Kotanopan@0.65,99.72"""
BOR="""sa: Sambas@1.36,109.3;Pemangkat@1.17,108.97;Paloh@1.75,109.35;Sajingan@1.55,109.6
he: Montrado@0.8,109.1;Singkawang@0.91,108.98;Bengkayang@0.82,109.48
ln: Mandor@0.32,109.33;Menjalin@0.48,109.38
me: Mempawah@0.36,108.96;Sungai Pinyuh@0.27,109.05
po: Pontianak@-0.03,109.33;Kubu@-0.45,109.45;Sungai Kakap@-0.06,109.18
oc: Ngabang@0.38,109.95;Sukadana@-1.24,109.95;Ketapang@-1.83,109.98;Kendawangan@-2.53,110.2;Teluk Batang@-0.99,109.76;Sandai@-1.2,110.5
ok: Tayan@-0.03,110.1;Sanggau@0.12,110.6;Sekadau@0.03,110.95;Sintang@0.07,111.5;Nanga Pinoh@-0.34,111.73;Balai Karangan@0.82,110.4
dy: Semitau@0.55,111.97;Putussibau@0.86,112.93;Long Nawang@1.87,114.9;Long Bawan@3.9,115.7;Long Pujungan@2.6,115.75;Long Pahangai@0.9,114.7;Long Bagun@0.55,115.2;Puruk Cahu@-0.63,114.57;Tumbang Anoi@-0.55,113.5;Tumbang Senamang@-0.8,112.4;Muara Wahau@1.1,116.85
x: Banjarmasin@-3.32,114.6;Palangka Raya@-2.2,113.9;Sampit@-2.54,112.95;Pangkalan Bun@-2.68,111.63;Muara Teweh@-0.95,114.89;Buntok@-1.72,114.84;Kuala Kurun@-1.1,113.87;Kasongan@-1.9,113.4;Nanga Bulik@-2.2,111.25;Kuala Kuayan@-2.0,112.5;Barabai@-2.58,115.38;Tanjung@-2.16,115.38;Kotabaru@-3.24,116.23;Batulicin@-3.45,115.98;Tanah Grogot@-1.9,116.2
ku: Tenggarong@-0.4,116.99;Samarinda@-0.5,117.15;Balikpapan@-1.26,116.83;Bontang@0.13,117.48;Sangatta@0.5,117.55;Muara Muntai@-0.35,116.4;Melak@-0.23,115.85;Muara Ancalong@0.45,116.65;Sangkulirang@0.98,117.95
be: Tanjung Redeb@2.16,117.49;Talisayan@1.6,118.15;Merasa@2.1,117.2
bu: Tanjung Selor@2.84,117.36;Tarakan@3.3,117.63;Nunukan@4.1,117.4;Malinau@3.58,116.63;Sesayap@3.57,117.0"""
CEL="""x: Makassar@-5.14,119.42;Maros@-5.0,119.57;Pangkajene@-4.84,119.55;Bantaeng@-5.54,119.95;Bulukumba@-5.55,120.2;Benteng@-6.12,120.46;Gorontalo@0.54,123.06;Manado@1.49,124.84;Tondano@1.3,124.9;Kotamobagu@0.73,124.3;Boroko@0.9,123.27;Kwandang@0.83,122.9;Buol@1.17,121.43;Tolitoli@1.05,120.8;Parigi@-0.8,120.18;Tinombo@0.4,120.27;Luwuk@-0.95,122.79;Banggai@-1.6,123.5;Salakan@-1.31,123.3;Marisa@0.47,121.94;Tilamuta@0.52,122.33;Ampana@-0.87,121.6;Batui@-1.27,122.55
go: Sungguminasa@-5.21,119.47;Malino@-5.25,119.85;Takalar@-5.45,119.45;Jeneponto@-5.68,119.73
bo: Watampone@-4.54,120.33;Sinjai@-5.12,120.25;Camming@-4.87,120.15;Taccipi@-4.4,120.2
bg: Watansoppeng@-4.35,119.88;Sidenreng@-3.93,119.8;Pinrang@-3.79,119.65;Parepare@-4.01,119.62;Barru@-4.42,119.62;Enrekang@-3.56,119.77
wa: Sengkang@-4.13,120.03;Siwa@-3.7,120.35;Tosora@-4.1,120.15
lu: Palopo@-3.0,120.19;Belopa@-3.38,120.37;Masamba@-2.55,120.33;Malili@-2.64,121.1;Kolaka@-4.05,121.6;Lasusua@-3.5,120.88
to: Rantepao@-2.97,119.9;Makale@-3.1,119.85;Mamasa@-2.94,119.37;Kalumpang@-2.45,119.45
md: Majene@-3.54,118.97;Polewali@-3.43,119.34;Mamuju@-2.68,118.89;Topoyo@-2.03,119.28
pk: Palu@-0.9,119.87;Donggala@-0.68,119.74;Tawaeli@-0.72,119.86
ce: Sigi@-1.12,119.93;Kulawi@-1.45,119.98;Poso@-1.39,120.75;Tentena@-1.77,120.64;Bada@-1.88,120.25;Kolonodale@-2.0,121.33;Bungku@-2.55,121.97;Kendari@-3.97,122.52;Unaaha@-3.85,122.05;Wawotobi@-3.83,122.12;Asera@-3.45,122.0
bt: Baubau@-5.47,122.6;Pasarwajo@-5.5,122.85;Raha@-4.84,122.72;Rumbia@-4.78,121.95;Wangi-Wangi@-5.33,123.58;Kabaena@-5.25,121.95;Ereke@-4.75,123.17"""
TIM="""x: Kupang@-10.17,123.6;Baun@-10.3,123.72;Camplong@-10.03,123.93
t: Soe@-9.86,124.28;Kefamenanu@-9.45,124.48;Niki-Niki@-9.82,124.48;Amfoang@-9.6,123.95;Kolbano@-10.0,124.5;Betun@-9.55,124.92;Atambua@-9.1,124.9"""
OC='Estados malaios e dayaks do oeste de Bornéu (Landak, Sukadana, Sintang e outros)'
BUG='Reinos bugis menores (Soppeng, Sidenreng e outros)'; COS='Principados malaios da costa leste de Sumatra (Deli, Langkat, Asahan e outros)'; CENT='Reinos e povos do centro e sudeste de Celebes (Sigi, Mori, Konawe e outros)'
#    nome: [(ilha, partes, primeiro e último ano em 31/dez)], artigos
DONO={
 'Sultanato de Siak':([('s','si',1733,1857)],'Sultanate of Siak Sri Indrapura; Riau'),
 COS:([('s','co',1733,1861)],'Sultanate of Deli; Sultanate of Serdang; Sultanate of Langkat; Sultanate of Asahan'),
 'Sultanato de Indragiri':([('s','in',1733,1837)],'Riau; tratado de Siak de 1858 (malay--history.blogspot.com)'),
 'Sultanato de Jambi':([('s','ja ju',1733,1832)],'Jambi Sultanate'),
 'Alto Jambi (sultão Taha)':([('s','ju',1858,1903)],'Jambi Sultanate'),
 'Povos bataks':([('s','bk bt bs bm',1733,1832),('s','bk bt bs',1833,1877),('s','bk bt',1878,1882),('s','bk',1883,1903)],'Batak; Sisingamangaraja XII; Simalungun people'),
 'Sultanato de Banten':([('s','la',1733,1749)],'Lampung; Banten Sultanate'),
 'Sultanato de Palembang':([('bangka','',1733,1811)],'Bangka Island; Belitung'),
 'Aldeias de Nias':([('nias','',1733,1899)],'Nias people; museum-nias.org'),
 'Sultanato de Sambas':([('b','sa he',1733,1775),('b','sa',1776,1818)],'Sultanate of Sambas'),
 'Repúblicas kongsi de Montrado':([('b','he',1776,1853)],'Kongsi republic'),
 'República Lanfang':([('b','ln',1777,1883)],'Lanfang Republic; Kongsi republic'),
 'Sultanato de Mempawah':([('b','me',1740,1786)],'Mempawah Kingdom; West Kalimantan'),
 'Sultanato de Pontianak':([('b','po',1771,1778)],'Pontianak Sultanate'),
 OC:([('b','oc ok ln me po',1733,1739),('b','oc ok ln po',1740,1770),('b','oc ok ln',1771,1776),('b','oc ok',1777,1777),('b','ok',1778,1821)],'Pontianak Sultanate; Sintang Regency; Kongsi republic'),
 'Sultanato de Banjar':([('b','x',1733,1825)],'Sultanate of Banjar'),   # Kotawaringin, até a linha dos Estados do oeste
 'Sultanato de Kutai':([('b','ku',1733,1843)],'Kutai'),
 'Sultanato de Berau':([('b','be bu',1733,1788),('b','be',1789,1833)],'Berau Regency; Sultanate of Bulungan'),
 'Sultanato de Bulungan':([('b','bu',1789,1833)],'Sultanate of Bulungan'),
 'Povos dayaks (interior de Bornéu)':([('b','dy',1733,1893)],'Dayak people'),
 'Sultanato de Gowa':([('c','go',1733,1904)],'Sultanate of Gowa; South Sulawesi expeditions of 1905'),
 'Reino de Bone':([('c','bo',1733,1904)],'Bone state; South Sulawesi expeditions of 1905'),
 'Reino de Wajo':([('c','wa',1733,1904)],'Wajo Kingdom'),
 'Reino de Luwu':([('c','lu',1733,1904)],'Luwu; South Sulawesi expeditions of 1905'),
 BUG:([('c','bg',1733,1904)],'Bugis; South Sulawesi expeditions of 1905'),
 'Reinos mandares':([('c','md',1733,1904)],'Mandar people; South Sulawesi expeditions of 1905'),
 'Povos torajas':([('c','to',1733,1905)],'Toraja'),
 CENT:([('c','ce pk',1733,1823),('c','ce',1824,1904)],'Central Sulawesi'),
 'Sultanato de Buton':([('c','bt',1733,1905)],'Sultanate of Buton'),
 'Reinos de Sumbawa (Bima, Sumbawa, Dompu e outros)':([('sumbawa','',1733,1904)],'Bima Sultanate'),
 'Principados de Sumba':([('sumba','',1733,1865)],'Sumba'),
 'Reinos de Timor sob os topasses':([('t','t',1733,1748)],'Topasses; Battle of Penfui; West Timor'),
}
def celulas(IDN):
    d=lambda *b:pol(IDN.intersection(box(*b))); C={}
    for k,bx,t in(('s',(95,-6,106.5,5.9),SUM),('b',(108.3,-4.4,119.2,4.5),BOR),('c',(118.6,-7,125.4,1.9),CEL),('t',(123.4,-10.45,125.3,-8.9),TIM)):
        D=d(*bx)
        if k=='s': D=pol(D.difference(box(95,-6,98.13,1.65)).difference(box(98.1,-3.5,99.1,.4)).difference(box(98.1,-3.5,100.5,-1.4)).difference(box(105,-3.3,108.5,-1.4)).difference(box(103,.2,106,1.3)))   # sem Nias, Mentawai, Bangka e Riau
        if k=='b': D=pol(D.difference(box(118.6,-4.4,119.3,.4)))   # a costa oeste de Celebes
        for f,g in zona(D,_p(t),P=.02 if k!='t' else .01,minkm2=60 if k!='t' else 20).items(): C[k,f]=pol(make_valid(g.buffer(.01).intersection(D)))
    C['bangka','']=d(105.05,-3.2,106.95,-1.4); C['nias','']=d(97,.4,98.1,1.6); C['sumbawa','']=d(116.65,-9.2,119.3,-8.0); C['sumba','']=d(118.9,-10.4,120.95,-9.2); return C
def donos(C):
    """[(nome, ano, ano, forma, fonte)]"""
    return [(n,a,b,unary_union([C[i,f] for f in (p.split() or [''])]),'Wikipedia: '+w) for n,(l,w) in DONO.items() for i,p,a,b in l]
if __name__=='__main__':
    import pickle,time; from mundo import carrega_ne; t=time.time(); C=celulas(dict(carrega_ne())['IDN']); print(round(time.time()-t),{k:round(g.area,2) for k,g in C.items()}); pickle.dump(donos(C),open('/tmp/arq.pkl','wb'))

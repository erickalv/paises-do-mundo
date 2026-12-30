"""Correções achadas pela prova de cidades (cidades34.py) e pela conferência de áreas sem dono; roda.py aplica sobre a divisão pronta."""
import shapely
from shapely.geometry import MultiPoint
_hull=lambda pts,r:MultiPoint([(lo,la) for la,lo in pts]).convex_hull.buffer(r)
# Cidade Livre de Cracóvia (até 6/nov/1846): o que a Áustria ganhou na Polônia de hoje entre 1845 e 1847
corta('1840-1845','POL',CRA,'Cidade Livre de Cracóvia')
# Tenasserim (britânico desde 1826): tudo a leste do Salween, de Moulmein para o sul; o OpenHistoricalMap começa só em Ye
_mt=NE['MMR'].boundary.intersection(NE['THA'].buffer(.002)); _cf=min((p for l in shapely.get_parts(shapely.get_parts(_mt)) for p in l.coords if 17.5<p[1]<18.1),key=lambda p:p[0])   # onde o Moei encontra o Salween
SALW=Polygon([(97.45,15.0),(97.5,16.42),(97.6,16.515),(97.62,16.7),(97.62,16.88),(97.6,17.1),(97.67,17.33),_cf,(99.5,_cf[1]),(99.5,15.0)])
_IN=lambda y:'Índia (Companhia Britânica das Índias Orientais)' if y<1858 else 'Índia Britânica'
for y in ANOS: corta(y,'MMR',SALW if y<1852 else box(97.4,14.5,99.6,18.2),_IN(y),['Reino da Birmânia'])
# margem direita do Paraguai em Corumbá e Albuquerque: povoações portuguesas e brasileiras desde 1778, antes do tratado de 1867
corta('1840-1866','BRA',box(-58.3,-20.3,-57.3,-18.6),'Império do Brasil',['Bolívia'])
# tratado de Paris (1856): a Moldávia recebeu a margem norte do braço de Chilia (Izmail, Chilia); o delta ao sul dele ficou com os otomanos
for y in range(1856,1870):
    n=next(n for n,_,_ in D[y]['UKR'] if n and re.match('Principado da Mold|Principados Unidos|Romênia',n)); corta(y,'UKR',box(28.1,45.0,30.3,45.8),n,['Império Otomano'])
# presídio de Tucson e vale do Santa Cruz: guarnição mexicana até a compra de Gadsden, em 1854
TUC=_hull([(32.22,-110.97),(31.61,-111.05),(31.34,-110.94)],.12); corta('1840-1853','USA MEX',TUC,'México'); corta('1854-1869','USA',TUC,'Estados Unidos')
# vale do Willamette: colonos americanos com governo provisório próprio desde 1843; Estados Unidos desde o tratado de 1846
WIL=_hull([(45.52,-122.68),(45.36,-122.61),(45.63,-122.66),(44.94,-123.03),(44.92,-123.32),(44.64,-123.1),(44.56,-123.26)],.13); corta('1843-1845','USA',WIL,ORE); corta('1846-1869','USA',WIL,'Estados Unidos')
# Ártico sem dono ou ainda não descoberto: Svalbard e Jan Mayen (Noruega só desde 1925 e 1929), Terra de Francisco José (vista em 1873), Terra do Norte (1913)
corta(T,'NOR',box(9,74,36,81),None); corta(T,'NOR',box(-10,70,-7,72),None); corta(T,'RUS',box(40,79.5,66,82.5),None); corta(T,'RUS',box(89,77.95,106,82),None)

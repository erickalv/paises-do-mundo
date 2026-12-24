# África, 1000-1024: parte da divisão já corrigida de 1618. Os reinos e as áreas de fato ocupadas entram por cima em zonas72.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
ZPT='Zanzibar e Pemba (reinos suaílis, tributários de Portugal)'; ZANZ=unary_union([g for n,g,_ in divide(1618)['TZA'] if n==ZPT])
NADA=None
# (Maurício sem colonos até 1638)
import json as _js; from shapely.geometry import shape as _sh; _Z=_js.load(open('/home/user/zimbabue.json'))   # OpenHistoricalMap (CC0): formas de 1340 e de 1250, guardadas porque cada século só carrega os seus anos
GZI,MPG=[_sh(_Z[n_]).buffer(.01) for n_ in ('Kingdom of Great Zimbabwe','Kingdom of Mapungubwe')]
ren(T,'Sultanatos das Comores','Comores (chefias locais)',['COM','FRA'])   # nome do mapa do app antes de 1500
ren(T,ZPT,'Cidades-Estado suaílis',['TZA'])   # antes dos portugueses (1503)

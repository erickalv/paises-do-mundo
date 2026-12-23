# África, 1500-1524: parte da divisão já corrigida de 1618. Os reinos e as áreas de fato ocupadas entram por cima em zonas52.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
ZPT='Zanzibar e Pemba (reinos suaílis, tributários de Portugal)'; ZANZ=unary_union([g for n,g,_ in divide(1618)['TZA'] if n==ZPT])
NADA=None
# (Maurício sem colonos até 1638)
ren('1500-1502',ZPT,'Cidades-Estado suaílis',['TZA'])   # antes dos portugueses (1503)

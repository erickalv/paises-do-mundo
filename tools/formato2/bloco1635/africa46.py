# África, 1635-1649: parte da divisão já corrigida de 1650. Os reinos e as áreas de fato ocupadas entram por cima em zonas46.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
ZPT='Zanzibar e Pemba (reinos suaílis, tributários de Portugal)'; ZANZ=unary_union([g for n,g,_ in D45[1650]['TZA'] if n==ZPT])
NADA=None
corta('1635-1637','MUS',None,NADA)   # os holandeses se instalam em 1638
STO='São Tomé e Príncipe (Portugal)'; corta('1641-1647','STP',NE['STP'].intersection(box(6.3,-.1,6.9,.5)),'São Tomé (ocupação holandesa)')

# África, 1660-1682: parte da divisão já corrigida de 1683. Os reinos e as áreas de fato ocupadas entram por cima em zonas44.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
MSC='Mascate e Omã'; ZPT='Zanzibar e Pemba (reinos suaílis, tributários de Portugal)'; ZANZ=unary_union([g for n,g,_ in D43[1683]['TZA'] if n==ZPT])
CP='Colônia do Cabo (Holanda)'
NADA=None
corta('1660-1663','MUS',None,NADA,['Maurício (Holanda)'])   # os holandeses saíram em 1658 e voltaram em 1664
corta('1660-1664','FRA',None,NADA,['Ilha Bourbon (França)'])   # reivindicada em 1642, colônia desde 1665

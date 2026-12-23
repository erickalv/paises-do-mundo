# África, 1650-1659: parte da divisão já corrigida de 1660. Os reinos e as áreas de fato ocupadas entram por cima em zonas45.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
MSC='Mascate e Omã'; ZPT='Zanzibar e Pemba (reinos suaílis, tributários de Portugal)'; ZANZ=unary_union([g for n,g,_ in D44[1660]['TZA'] if n==ZPT])
CP='Colônia do Cabo (Holanda)'; NADA=None
corta('1650-1657','MUS',None,'Maurício (Holanda)')   # os holandeses saíram em 1658
corta('1650-1651','ZAF',None,'Povos coissãs',[CP]); corta('1650-1658','SHN',None,NADA,['Santa Helena (inglesa)'])   # Cabo: abril de 1652; Santa Helena: maio de 1659

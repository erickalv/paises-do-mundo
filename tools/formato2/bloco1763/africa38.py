# África, 1763-1788: parte da divisão já corrigida de 1789. Os reinos e as áreas de fato ocupadas entram por cima em zonas38.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
MSC='Mascate e Omã'; ZANZ=unary_union([g for n,g,_ in D37[1789]['TZA'] if n==MSC])
MER='Reino Merina'; BET='Betsimisarakas, betsileos, sacalavas e outros (independentes)'; CP='Colônia do Cabo (Holanda)'
corta('1763-1768','MAR',Point(-8.5,33.25).buffer(.07),'Mazagão (Portugal)')

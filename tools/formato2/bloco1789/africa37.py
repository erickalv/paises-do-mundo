# África, 1789-1799: parte da divisão já corrigida de 1800. Os reinos e as áreas de fato ocupadas entram por cima em zonas37.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
MSC='Mascate e Omã'; ZANZ=unary_union([g for n,g,_ in D36[1800]['TZA'] if n==MSC])
MER='Reino Merina'; BET='Betsimisarakas, betsileos, sacalavas e outros (independentes)'
IME='Reinos de Imerina (Ambohimanga, Antananarivo e outros)'
for y in ANOS: D[y]['MDG']=[[BET,NE['MDG'],'—']]; corta(y,'MDG',cl('Merina Kingdom',max(y,1792)),MER if y>1792 else IME,[BET])   # antes da união, a mesma terra do planalto
CP='Colônia do Cabo'; CPB=CP+' (ocupação britânica)'; segue([('1789-1794',CP+' (Holanda)')],'ZAF',CPB); corta('1795','ZAF',h(2977780),'República de Graaff-Reinet',[CPB])   # tomada pelos britânicos em agosto de 1796

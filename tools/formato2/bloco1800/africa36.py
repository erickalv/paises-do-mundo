# África, 1800-1814: parte da divisão já corrigida de 1815. Os reinos e as áreas de fato ocupadas entram por cima em zonas36.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
def todo(t,paises,nome):
    """país inteiro com um nome só, sem as linhas internas da fonte"""
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[nome,NE[a],'—']]
MSC='Mascate e Omã'; ZANZ=unary_union([g for n,g,_ in D35[1815]['TZA'] if n==MSC])
todo(T,'SDN','Sultanato Funje')
# --- Madagascar: o reino Merina ainda era só o planalto
MER='Reino Merina'; BET='Betsimisarakas, betsileos, sacalavas e outros (independentes)'
for y in ANOS: D[y]['MDG']=[[BET,NE['MDG'],'—']]; corta(y,'MDG',cl('Merina Kingdom',y),MER,[BET])
# --- Cabo: britânico (1795), República Batava (fev/1803), britânico de novo (jan/1806), cedido em agosto de 1814
CP='Colônia do Cabo'; CPB=CP+' (ocupação britânica)'; XHO='Xhosas e tembus (independentes)'; ZUUR=NE['ZAF'].intersection(faixa((25.7,-33.85),(25.75,-33.3),(26.0,-32.9),(26.3,-32.75),(26.65,-33.05),(27.2,-33.55),(26.4,-33.85)))
corta('1800-1811','ZAF',ZUUR,XHO,[CP]); segue([('1800-1802 1806-1813',CPB),('1803-1805',CP+' (República Batava)')],'ZAF',CP); corta('1800-1803','ZAF',None,'Povos coissãs',['Griqualândia Ocidental (griquas)'])

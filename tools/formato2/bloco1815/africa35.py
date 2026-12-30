# África, 1815-1839: parte da divisão já corrigida de 1840 e muda só o que mudou nos 25 anos.
# Os reinos e as áreas de fato ocupadas entram por cima em zonas35.py, com linha solta.
PO,PC,PL,PB,PN='Povos e chefias da África Ocidental','Povos e chefias da África Central','Povos e chefias da África Oriental','Povos bantos','Povos do alto Nilo (dincas, nueres, chilucos e outros)'
def todo(t,paises,nome):
    """país inteiro com um nome só, sem as linhas internas da fonte"""
    for y in anos(t):
        for a in paises.split(): D[y][a]=[[nome,NE[a],'—']]
MSC='Mascate e Omã'; ZANZ=unary_union([g for n,g,_ in D34[1840]['TZA'] if n==MSC])
# --- Norte
todo('1815-1834','LBY','Paxalato de Trípoli (dinastia Caramanli)')
FUN,SEG='Sultanato Funje','Sudão Egípcio'
# --- África Ocidental
todo('1815','GMB',PO); todo('1815-1821','LBR',PO); corta('1822-1838','LBR',None,'Libéria (colônia da Sociedade Americana de Colonização)',['Commonwealth da Libéria (Sociedade Americana de Colonização)']); corta('1822-1833','LBR',None,'Libéria (colônia da Sociedade Americana de Colonização)',['Maryland na Libéria (colônia)'])
corta('1828-1834','GNQ',box(8.3,3.1,9.1,3.9),'Fernando Pó (base naval britânica)')
# --- Madagascar: o reino Merina cresceu do planalto para as costas entre 1817 e 1825
MER='Reino Merina'; IND_='Sacalavas, baras, mahafalys e antandroys (independentes)'; BET='Betsimisarakas, betsileos, sacalavas e outros (independentes)'
for y in ANOS: 
    if y<1834: corta(y,'MDG',NE['MDG'].difference(cl('Merina Kingdom',y).buffer(.02)),IND_ if y>=1825 else BET,[MER,IND_])
    if y<1825: corta(y,'MDG',None,BET,[IND_])
corta("1815-1839","MDG",box(48.0,-13.6,48.5,-13.1),BET if 0 else IND_); corta('1815-1824','MDG',None,BET,[IND_]); corta('1815-1817','MDG',None,BET,['Nosy Be e Sainte-Marie (França)']); corta('1818-1839','MDG',None,'Sainte-Marie (França)',['Nosy Be e Sainte-Marie (França)'])
# o contorno do Cliopatria não acompanha a costa: a lasca de costa a menos de uns 15 km do reino Merina é dele (Toamasina, 1817)
for y in ANOS:
    q=[g for n,g,_ in D[y]['MDG'] if n in (IND_,BET)]; m=[g for n,g,_ in D[y]['MDG'] if n==MER]
    if y>=1817 and q and m:
        q=unary_union(q); l=q.difference(q.buffer(-.12).buffer(.16)).intersection(unary_union(m).buffer(.15)).intersection(box(47.2,-24,51,-12))
        corta(y,'MDG',l,MER,[IND_,BET])
corta(T,'COM',None,'Sultanatos das Comores',['Sultanatos das Comores (Mayotte francesa desde 1841)'])
# --- África Austral
TVN,TON='Transvaal (bôeres, independência não reconhecida)','Transorânia (bôeres e griquas)'; CP='Colônia do Cabo'; XHO='Xhosas e tembus (independentes)'; SOT='Povos sothos e tswanas'; NGU='Chefaturas ngunis (mtetwas, ndwandwes, hlubis e outras)'; ZUL='Reino Zulu'; NAT='República de Natália'
corta('1815-1837','ZAF',None,SOT,[TVN]); corta('1815-1835','ZAF',None,SOT,[TON]); todo('1815-1821','LSO',SOT)
corta('1815-1838','ZAF',None,NGU,[NAT]); corta('1815','ZAF',None,NGU,[ZUL]); corta('1819-1838','ZAF',None,ZUL,[NGU])   # Shaka assumiu em 1816 e, até 1824, dominou também o sul do Tugela
CIS=NE['ZAF'].intersection(faixa((26.0,-32.0),(26.35,-32.2),(26.6,-32.75),(26.65,-33.05),(27.15,-33.55),(27.6,-33.35),(27.0,-32.9),(27.1,-32.4),(26.9,-31.95)))
corta('1815-1818','ZAF',CIS,XHO,[CP]); corta('1835','ZAF',ohm('Queen Adelaide Land District',1836,'ZAF'),'Província da Rainha Adelaide (britânica)',[XHO,CP])
N05=faixa((16.0,-31.0),(17.4,-29.7),(17.35,-30.4),(18.6,-31.4),(19.6,-31.9),(20.5,-31.95),(21.5,-32.0),(22.6,-31.6),(23.6,-31.4),(24.7,-31.0),(25.1,-30.7),(26.5,-30.7),(27.0,-28.0),(16,-28.0)); corta('1815-1823','ZAF',N05,'Povos coissãs',[CP])   # limite de 1805; em 1824 passou ao Orange no nordeste

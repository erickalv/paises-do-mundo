"""Terras que o mapa de baixo dá cedo demais à Suécia, à Noruega, a Novgorod ou à Inglaterra (issues 78 e 85). Traçado aproximado, linha solta.
Fontes (Wikipedia em inglês): Second Swedish Crusade, Third Swedish Crusade, Treaty of Nöteborg, Karelians, Tavastians, Sámi people, Birkarls, Finnmark, Vardøhus Fortress, Kola Peninsula;
Lordship of Ireland, Tír Eoghain, Tír Conaill, Airgíalla, Kingdom of Breifne, Thomond, Kingdom of Desmond, Lordship of Connaught. Cliopatria: Sweden, Novgorod Republic."""
from shapely.geometry import Polygon
from shapely.ops import unary_union
SAM='Sápmi (siidas samis)'; CAR='Carélia (carélios)'; HAM='Häme (tavastianos)'; SUO='Finlândia Própria (finlandeses)'; NOV='República de Novgorod'; IRG='Reinos gaélicos da Irlanda'
# vértices comuns, para as terras vizinhas encostarem uma na outra
bot,kai=[(22.4,64.05),(24.2,63.75),(25.6,63.55),(27.2,63.8)],[(27.2,63.8),(28.6,63.7),(30.8,64.1),(32,65)]            # Ostrobótnia e Kainuu
hc=[(27.1,60.75),(27.0,61.2),(26.7,61.35),(26.4,61.9),(26.7,62.4),(26.5,63.2),(27.2,63.8)]                         # entre Häme e a Carélia
sh=[(23.2,59.5),(23.3,60.3),(23.45,60.75),(23.35,61.3),(23.1,61.65),(22.7,61.9),(22.0,62.1),(21.2,62.2),(20.6,62.25)]                       # entre a Finlândia Própria, com Satakunta, e Häme
LAP_FI=Polygon([(22.4,64.05)]+bot[1:]+kai[1:]+[(32,70.5),(20,70.5),(20,68.2),(23.2,67.2),(23.4,65.5)])
LAP_SE=Polygon([(12,65.2),(14.6,64.6),(15.9,64.15),(17.6,64.2),(19.2,64.45),(20.6,64.3),(22.2,64.5),(24.5,65.4),(24.6,67.5),(21,69.5),(17,69),(12,66.5)])
FNM=Polygon([(21.2,71.5),(21.35,70.3),(21.65,69.9),(21.3,69.45),(21.0,69.0),(24,68.4),(31.6,69),(31.6,71.6)])
KOLA=Polygon([(28.3,66.9),(30.4,66.65),(32.4,66.95),(34,66.65),(37.5,65.7),(40.3,65.9),(41.5,66.6),(42,67.2),(42,68.3),(33,70.6),(28.3,70.3)])
SAVO=Polygon(hc[1:]+kai[1:]+[(32,62.6),(29.9,61.6),(28.6,61.25),(27.8,61.3)])
KSUL=Polygon([(27.1,60.75),(27.0,61.2),(27.8,61.3),(28.6,61.25),(29.9,61.6),(30.2,61.4),(28.9,60.9),(27.9,60.3),(27.2,60.35)])
ISTMO=Polygon([(27.7,60.3),(28.9,60.25),(29.7,60.3),(30.6,60.4),(31.0,60.9),(31.0,61.5),(32.4,61.6),(32,62.7),(31.2,62.9),(29.6,61.9),(28.2,61.25)])
HAME=Polygon([(23.2,59.5),(27.2,60.2)]+hc+bot[::-1][1:]+[(20.4,63.4)]+sh[::-1][:-1])
SUOM=Polygon([(20.85,59.5)]+sh+[(20.6,61.2)])
ULS=Polygon([(-9,54.5),(-8.3,54.45),(-8.1,54.1),(-7.9,53.9),(-7.3,53.75),(-6.85,53.9),(-6.65,54.1),(-6.7,54.35),(-6.65,54.6),(-7,54.85),(-7.25,55.1),(-7.2,55.45),(-9,55.45)])
THO=Polygon([(-10.2,52.55),(-9.35,52.59),(-8.8,52.66),(-8.55,52.75),(-8.4,52.9),(-8.5,53.03),(-8.85,53.06),(-9.05,53.14),(-9.6,53.2),(-10.2,53.0)])
DES=Polygon([(-10.8,51.3),(-9.2,51.35),(-9.0,51.62),(-8.95,51.85),(-9.15,52.02),(-9.5,52.1),(-9.75,52.08),(-10.0,52.02),(-10.8,51.95)])
CON=Polygon([(-10.6,53.2),(-9.6,53.2),(-9.05,53.14),(-8.85,53.06),(-8.3,53.1),(-7.95,53.35),(-8.0,53.6),(-7.9,53.9),(-8.1,54.1),(-8.3,54.45),(-9,54.5),(-10.6,54.5)])
CNM=Polygon([(-10.6,53.2),(-9.6,53.2),(-9.09,53.23),(-8.82,53.22),(-8.9,53.57),(-9.01,53.82),(-9.31,53.81),(-9.63,53.64),(-10.6,53.62)])   # Connemara, dos Ó Flaithbheartaigh
MID=Polygon([(-7.32,53.32),(-6.97,53.34),(-6.84,53.15),(-6.93,52.93),(-7.22,52.90),(-7.30,53.06)])   # Laois e Offaly
WIC=Polygon([(-6.35,53.01),(-6.12,53.03),(-6.22,52.75),(-6.32,52.52),(-6.51,52.57),(-6.50,52.71)])   # montes Wicklow, dos O'Byrne e O'Toole
ILHA=Polygon([(-10.9,51.2),(-5.95,51.2),(-5.3,54.3),(-5.3,54.9),(-5.95,55.2),(-6.1,55.4),(-6.6,55.6),(-9,55.6),(-10.9,54.5)])
IN_='Senhorio da Irlanda (Inglaterra)'; G1=unary_union([ULS,THO,DES,CON]); G2=unary_union([ULS,THO,DES,CNM,MID,WIC])   # o resto da ilha: 1171-1234 e 1235-1541
GAL=Polygon([(-3.25,53.5),(-3.2,53.4),(-3.05,53.28),(-2.96,53.2),(-2.93,53.1),(-2.6,53.1),(-2.6,53.5)])   # Wirral e Chester: inglesas desde o século X (issue 86)
FUNDO=[(840,1322,SAM,LAP_FI,'FIN'),(840,1322,SAM,LAP_SE,'SWE'),   # até a primeira fronteira entre a Suécia e Novgorod (1323)
    (840,1305,SAM,FNM,'NOR'),                                     # Vardøhus, 1306
    (840,1264,SAM,KOLA,'RUS'),                                    # o tratado de 1265 já cita o volost de Tre
    (840,1226,CAR,ISTMO,'RUS'),                                   # Novgorod batiza os carélios em 1227
    (840,1292,CAR,SAVO,'FIN'),(840,1292,CAR,KSUL,'FIN'),          # terceira cruzada sueca, 1293
    (1293,1322,NOV,SAVO,'FIN'),
    (840,1248,HAM,HAME,'FIN'),                                    # segunda cruzada sueca, c. 1249
    (840,1154,SUO,SUOM,'FIN'),                                    # primeira cruzada sueca, data tradicional
    (1172,1541,IRG,ULS,'IRL'),(1172,1541,IRG,ULS,'GBR'),(1172,1541,IRG,THO,'IRL'),(1172,1541,IRG,DES,'IRL'),
    (1235,1541,IRG,CNM,'IRL'),(1270,1541,IRG,MID,'IRL'),(1270,1541,IRG,WIC,'IRL'),   # Lordship of Ireland, mapa de 1300; Laois e Wicklow voltam aos gaélicos na década de 1270
    (1171,1234,IN_,ILHA.difference(G1),'IRL'),(1177,1234,IN_,ILHA.difference(G1),'GBR'),(1235,1269,IN_,ILHA.difference(unary_union([ULS,THO,DES,CNM])),'IRL'),(1270,1314,IN_,ILHA.difference(G2),'IRL'),(1318,1541,IN_,ILHA.difference(G2),'IRL'),(1235,1314,IN_,ILHA.difference(ULS),'GBR'),(1318,1541,IN_,ILHA.difference(ULS),'GBR'),   # a parte inglesa tem nome próprio (issue 85)
    (1172,1234,IRG,CON,'IRL')]                                    # Connacht conquistada por Richard de Burgh em 1235
FICHA={SAM:('Comunidades','do povo sami, em siidas e sem Estado; noruegueses, suecos e Novgorod iam cobrar tributo','blank','Sámi people','Religiões tradicionais'),
    CAR:('Tribos','povo da Carélia e de Savo, com governo próprio até Novgorod e a Suécia se imporem no século XIII','blank','Karelians','Religiões tradicionais'),
    SUO:('Tribos','finlandeses do sudoeste, antes da primeira cruzada sueca (data tradicional: anos 1150)','blank','Finnish tribes','Religiões tradicionais'),
    HAM:('Tribos','povo finlandês do interior, submetido pela cruzada sueca por volta de 1249','blank','Tavastians','Religiões tradicionais')}
KUU=Polygon([(28.3,64.6),(31,64.6),(31,67.1),(28.3,67.1)])   # Salla e Kuusamo do lado russo da fronteira de hoje: samis até 1323
if __name__=='__main__':
    for y0,y1,n,g,p in FUNDO: print(y0,y1,n,p,g.is_valid,round(g.area,2))

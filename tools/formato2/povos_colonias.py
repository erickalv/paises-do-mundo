"""Tabela para povos1000.py (TABELA=povos_colonias): interior das colônias inglesas da América do Norte, 1650-1762 (issue 64). O mapa as levava
até os Apalaches desde 1650 (Virgínia e Nova Inglaterra) ou 1683 (Carolinas e Pensilvânia); aqui cada polígono é a terra ainda dos povos
nativos além da linha de povoamento daquele período. Os limites são aproximados (tracejados). Datas e fontes:
docs/decisoes/2026-12-31-oito-issues-da-revisao.md."""
COL=['Colônias inglesas da América do Norte','Colônias britânicas da América do Norte','Treze Colônias (britânicas)']
LUI=['Luisiana (reivindicada pela França)','Luisiana (França)']
def r(k,a0,a1,n,pol,o=None,sobre=COL): return dict(k=k,a0=a0,a1=a1,n=n,sobre=sobre,pol=pol,o=o)
CAR='c-povos-do-interior-das-carolinas'; PIE='c-povos-do-piemonte-da-virginia'; LEN='c-lenapes'; ABE='c-abenakis-e-outros-povos-wabanakis'
OHI='c-wyandots-shawnees-e-odawas'; CRE='c-nacao-creek-muscogees'
W=[(-84,32),(-84,36.55)]     # para oeste sobra: a região só cobre os nomes das colônias
REGIOES=[
 # Carolinas: litoral de Albemarle e Bath e de Charles Town; o resto dos tuscaroras (até 1715), yamasees (até 1715), catawbas e outros
 r(CAR,1683,1714,'Povos das Carolinas (tuscaroras, catawbas, yamasees e outros)',
   [(-84,36.55),(-77,36.55),(-76.95,35.95),(-76.95,35.4),(-76.9,34.95),(-76.9,34.3),(-79,33),(-79.45,33.25),(-80.1,33.25),(-80.45,32.95),(-80.45,32.6),(-80.3,31.5),(-84,31.5)],
   'povos independentes; as colônias inglesas ocupavam o litoral de Albemarle, de Bath e de Charles Town'),
 r(CAR,1715,1732,'Catawbas e outros povos do interior das Carolinas',
   [(-84,36.55),(-77.9,36.55),(-77.75,35.7),(-77.8,34.9),(-78.3,34.4),(-79,33.9),(-79.9,33.8),(-80.7,33.55),(-81.35,32.85),(-82.2,33.6),(-83,34.3),(-84,34.6)],
   'povos independentes; o povoamento das Carolinas não passava de uns 130 km do litoral'),
 r(CAR,1733,1746,'Catawbas e outros povos do interior das Carolinas',
   [(-84,36.55),(-78.6,36.55),(-78.6,35.8),(-79.2,35.1),(-79.9,34.7),(-80.6,34.3),(-81.05,34.05),(-81.95,33.6),(-83,34.3),(-84,34.6)],
   'povos independentes, acima da linha das quedas dos rios; os colonos chegaram ao Piemonte a partir de 1730-1747'),
 r(CAR,1747,1754,'Catawbas',[(-84,36.55),(-81,36.55),(-80.6,35.9),(-80.45,35.2),(-80.4,34.6),(-81.1,34.25),(-82.1,33.75),(-83,34.3),(-84,34.6)],
   'os colonos já ocupavam o vale do Yadkin'),
 r(CAR,1755,1762,'Catawbas',[(-81.4,34.65),(-81.35,35.1),(-80.85,35.15),(-80.55,34.9),(-80.65,34.6),(-81.1,34.5)],
   'aldeias do rio Catawba; reserva confirmada pela Carolina do Sul em 1763'),
 # Geórgia: a colônia (1733) tinha só a costa e a margem do Savannah até Augusta; o interior foi cedido em 1763
 r(CRE,1715,1732,None,[(-84,34.6),(-83,34.3),(-82.2,33.6),(-81.35,32.85),(-80.85,32),(-80.8,30.5),(-84,30.5)]),
 r(CRE,1733,1762,None,[(-84,34.6),(-83,34.3),(-82.15,33.65),(-81.9,33.3),(-81.6,32.75),(-81.45,32.2),(-81.6,31.6),(-81.7,30.5),(-84,30.5)]),
 # Virgínia e Maryland: Piemonte, além da linha das quedas
 r(PIE,1650,1713,'Povos do Piemonte da Virgínia (monacans, manahoacs, saponis e outros)',
   [(-82.5,36.55),(-77.6,36.55),(-77.4,37.2),(-77.45,37.55),(-77.45,38.3),(-77.1,38.95),(-76.85,39.3),(-76.3,39.72),(-80.5,39.72)],
   'povos independentes; o povoamento inglês parava na linha das quedas dos rios'),
 r(PIE,1714,1731,'Povos do Piemonte da Virgínia (saponis, manahoacs e outros)',
   [(-82.5,36.55),(-78.1,36.55),(-78.1,37.6),(-78,38.35),(-77.7,39),(-77.3,39.72),(-80.5,39.72)],
   'terras quase vazias ao pé da serra Azul e no vale do Shenandoah, onde os colonos entraram a partir de 1730'),
 # Pensilvânia e noroeste de Nova Jersey
 r(LEN,1650,1682,None,[(-80.5,39.72),(-75.85,39.72),(-75.6,39.85),(-75.2,40),(-74.85,40.2),(-74.6,40.75),(-74.4,41.3),(-75.3,41.9),(-80.5,41.9)]),
 r(LEN,1683,1717,'Lenapes, conestogas e shawnees',[(-80.5,39.72),(-76.1,39.72),(-75.75,40),(-75.35,40.25),(-75,40.45),(-74.75,40.9),(-74.6,41.3),(-75.3,41.9),(-80.5,41.9)],
   'as colônias ocupavam só o sudeste, em volta de Filadélfia'),
 r(LEN,1718,1736,'Lenapes e shawnees',[(-80.5,39.72),(-76.75,39.72),(-76.45,40),(-76.75,40.25),(-76.1,40.35),(-75.5,40.45),(-75.15,40.55),(-74.95,40.95),(-74.75,41.3),(-75.3,41.9),(-80.5,41.9)],
   'terras além do rio Susquehanna e do vale do Lehigh, tomadas nas compras de 1736 e 1737'),
 # norte do Hudson: além de Albany e de Saratoga, terra de caça dos mohawks até os fortes de 1755
 r('c-confederacao-haudenosaunee-iroqueses',1650,1754,None,[(-76,43.15),(-73.62,43.15),(-73.4,43.6),(-73.4,46),(-76,46)]),
 # Nova Inglaterra
 r(ABE,1650,1689,'Abenakis e outros povos wabanakis',[(-73.6,42.02),(-72.95,42.02),(-72.75,42.7),(-72,42.55),(-71.6,42.7),(-71.2,42.95),(-70.95,43.3),(-70.6,43.6),(-70.1,43.95),(-69.4,44.1),(-69.3,43.4),(-66.8,43.9),(-66.8,48),(-74,48)],
   'povos independentes do interior da Nova Inglaterra; as colônias iam pela costa até Pemaquid'),
 r(ABE,1690,1712,'Abenakis e outros povos wabanakis',[(-73.6,42.02),(-72.95,42.02),(-72.75,42.6),(-72,42.45),(-71.6,42.7),(-71.2,42.95),(-70.95,43.2),(-70.55,43.35),(-70.3,43),(-66.8,43),(-66.8,48),(-74,48)],
   'povos independentes; nas guerras de 1689 a 1713 não restou povoado inglês no Maine ao norte de Wells'),
 r(ABE,1713,1733,'Abenakis e outros povos wabanakis',[(-73.6,42.02),(-73,42.02),(-72.75,42.75),(-72,42.75),(-71.65,43.1),(-71.1,43.4),(-70.6,43.7),(-70,44),(-69.6,44.1),(-69.5,43.6),(-66.8,43.6),(-66.8,48),(-74,48)],
   'povos independentes; as colônias chegavam ao rio Kennebec, pela costa'),
 r(ABE,1734,1753,'Abenakis e outros povos wabanakis',[(-74,42.76),(-72.6,42.76),(-72.35,43.3),(-71.8,43.3),(-71.3,43.5),(-70.7,43.8),(-70,44.1),(-69.4,44.2),(-69,44.05),(-68.9,43.5),(-66.8,43.6),(-66.8,48),(-74,48)],
   'povos independentes; os postos ingleses mais avançados eram o Forte Dummer e o Número 4, no rio Connecticut'),
 r(ABE,1754,1762,'Abenakis e outros povos wabanakis',[(-74,42.76),(-72.6,42.76),(-72.35,43.4),(-71.6,43.6),(-71.1,43.75),(-70.5,44),(-69.8,44.5),(-69.5,44.55),(-69.2,44.3),(-68.8,44.5),(-68.6,44.1),(-68.6,43.6),(-66.8,43.6),(-66.8,48),(-74,48)],
   'povos independentes; fortes ingleses em Halifax, no Kennebec (1754), e em Pownall, no Penobscot (1759)'),
 # terras do vale do Ohio e do New River dadas à França, que nunca as ocupou; e Detroit, fundada em julho de 1701
 r(OHI,1682,1762,None,[(-82.7,35.9),(-79.9,35.9),(-79.3,37.4),(-78.3,39),(-78.3,41),(-80.6,41),(-82.7,38.6)],sobre=LUI),
 r(OHI,1700,1700,None,[(-84.5,41.3),(-81.8,41.3),(-81.8,43.6),(-84.5,43.6)],sobre=LUI),
]
FICHAS=[]

REMENDA_ATE=1917   # regras novas da remenda valem também nos blocos já publicados
for _n,_u,_v,_t in (('Mogulistão (Yunus Khan)',1461,'Mogulistão','Canato'),   # Esen Buqa II até 1462
    ('Canato de Sibir',1467,'Canato de Tiumen (Abu\'l-Khayr)','Canato'),   # (Wikipedia: Khanate of Sibir)
    ('Azov (fortaleza otomana)',1474,'Tana (colônias de Veneza e Gênova)','Colônias'),   # otomana desde 1475
    ('Condado da Frísia Oriental',1463,'Frísia Oriental (casa Cirksena)','Senhorio'),   # condado desde outubro de 1464
    ('Condado de Moers (Neuenahr)',1518,'Condado de Moers','Condado'),   # os Neuenahr só desde 1519
    ('Ducado de Urbino',1473,'Urbino (Federico da Montefeltro)','Senhorio'),   # duque desde 1474
    ('Canato de Shaki',1550,'Shaki (senhores locais)','Senhorio'),   # o canato é de 1743
    ('Reinos bundelas (Bundelkhand)',1500,'Chefias do Bundelkhand (bundelas e outros rajaputros)','Chefias'),   # reino de Orchha com Rudra Pratap (1501-1531)
    ('Reino dos Sen (Palpa e Makwanpur)',1517,'Chefias do Terai central (Nepal)','Chefias'),   # Mukunda Sen, rei de Palpa de 1518 a 1553
    ): antes(_n,_u,_v,_t)
_une('Cabo Verde',None,A,1461)   # ilhas desertas até o povoado português de 1462
B[:]=[f for f in B if not (f['e']=='c-reino-de-chipre-veneza' and f['y1']<=1474)]   # bases britânicas de hoje: seguiam o reino de Chipre

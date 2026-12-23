REMENDA_ATE=1917   # regras novas da remenda valem também nos blocos já publicados
for _n,_u,_v,_t in (('Mogulistão (Yunus Khan)',1461,'Mogulistão','Canato'),   # Esen Buqa II até 1462
    ('Canato de Sibir',1467,'Canato de Tiumen (Abu\'l-Khayr)','Canato'),): antes(_n,_u,_v,_t)
B[:]=[f for f in B if not (f['e']=='c-reino-de-chipre-veneza' and f['y1']<=1474)]   # bases britânicas de hoje: seguiam o reino de Chipre

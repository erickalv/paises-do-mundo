NADA=None
# Acertos feitos depois da primeira folha de conferência (valem também quando a divisão guardada é reaproveitada)
# alto rio Negro e Japurá: eram da capitania do Rio Negro, no Estado do Grão-Pará, não no do Brasil
for a_,b_ in(('1763-1771','Estado do Grão-Pará e Maranhão (Portugal)'),('1772-1774','Estados do Grão-Pará e Rio Negro e do Maranhão e Piauí (Portugal)')): corta(a_,'BRA',box(-75,-9,-58,6),b_,['Estado do Brasil (Portugal)'])
# a Companhia do Noroeste nasceu em 1779; antes fica o mapa do app (povos do subártico)
corta('1763-1778','CAN',None,NADA,['Território do Noroeste (postos da Cia. do Noroeste)'])
# Negeri Sembilan tem governante próprio desde 1773 e Pahang desde cerca de 1770: antes, no sultanato de Johor
corta('1763-1772','MYS',None,'Sultanato de Johor-Riau',['Negeri Sembilan']); corta('1763-1769','MYS',None,'Sultanato de Johor-Riau',['Sultanato de Pahang'])
# em 1787 Diriyah já tinha todo o Négede (Ha'il, Dawasir): vale o traçado de 1789; antes, as cidades de zonas38.py
DIR_=unary_union([g for n,g,_ in D37[1789]['SAU'] if n=='Emirado de Diriyah (Primeiro Estado Saudita)']); corta('1787-1788','SAU',DIR_,'Emirado de Diriyah (Primeiro Estado Saudita)',['Tribos árabes'])
# Azov, russa desde 1774 (Küçük Kaynarca, art. XX)
corta('1774-1782','RUS',Point(39.42,47.1).buffer(.3),'Império Russo',['Canato da Crimeia'])
# Makran (Kech, Panjgur, Gwadar) pagava ao cã de Kalat: a caixa de Kharan e Chagai descia até o mar
_K=[f for f in pickle.load(open('../b37/bloco.pkl','rb'))[0] if f['e']=='b-kharan'][0]['g'].buffer(.01)
MAK=NE['PAK'].intersection(box(60.5,24.5,66.3,27.35)).difference(_K); corta(T,'PAK',MAK,'Canato de Kalat',['Kharan e Chagai (chefes balúchis)'])
pickle.dump(MAK,open('makran.pkl','wb'))
# Califórnia 1769-1775: só a costa de San Diego a Monterey tinha missões e presídios
corta('1769-1775','USA',adm('USA','California').difference(faixa((-124,36.9),(-121.5,36.9),(-120.3,35.2),(-118.0,34.4),(-116.2,33.2),(-116.1,32.3),(-120,32.3),(-124,35))),'Povos indígenas',['Vice-Reino da Nova Espanha (Espanha)'])

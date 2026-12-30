"""Correções feitas depois de olhar os mapas e pela prova de cidades (cidades35.py); roda.py aplica sobre a divisão pronta."""
TI='Território Indígena (cherokees, creeks, choctaws, chickasaws, seminoles e outros)'
corta('1815-1833','USA',None,'Povos indígenas',[TI])   # os limites gerais do território são da lei de 30/jun/1834
corta('1832-1837','USA',None,EUA,['Illinois (illiniwek)'])   # as últimas terras foram cedidas em 1832
# Paquistão: em 1840 eram da Companhia só os arredores de Karachi (tomada em fevereiro de 1839); as tiras junto às montanhas são sobras de linha
_BH='Nababado de Bahawalpur'; TRB=next(n for n,_,_ in D[1830]['PAK'] if n and n.startswith('Áreas tribais'))
corta('1815-1838','PAK',box(66,24.7,67.6,26.9),'Amirados do Sind (Talpur)',[COI,_BH])
corta(T,'PAK',unary_union([box(69.2,28.62,69.86,29.8),box(69.2,31.3,70.2,32.25)]),SIK,[COI,_BH]); corta(T,'PAK',unary_union([box(70.4,33.2,71.4,33.8),box(71.5,34.0,72.6,34.7)]),TRB,[COI,_BH])

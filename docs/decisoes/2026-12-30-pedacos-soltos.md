# 2026-12-30: pedaços soltos fora do lugar (840–1564)
**Contexto:** o mapa de baixo de cada ano usa linhas de várias épocas. Quando o governo de uma terra pequena não estava escrito para o ano, ela ficava com o dono de séculos depois. A conferência por cidades não via isso, porque nesses lugares não havia cidade na lista. Dois programas agora listam todos os pedaços separados do corpo principal de cada território: `pedacos.py` (grade de 0,25 grau) e `soltos.py` (os menores). Lidos os anos 1050, 1075, 1100, 1125, 1150, 1175, 1200, 1225, 1250 e 1300. As regras estão em `remenda.py` e `nasce.txt`, com a fonte ao lado.

| Lugar | Estava com | Fica com |
|---|---|---|
| Crotone, vale do Liri, Rieti, Orbetello e Elba até 1136 | Aragão | o governo da cidade vizinha |
| Finale | Aragão | senhorios do Sacro Império |
| Montpellier até 1203 | Aragão | Reino da França (de Aragão só com o casamento de 1204) |
| Perpignan e Elne até 1171 | Aragão | Condado do Rossilhão, com conde próprio até 1172 |
| Cerdanha, Conflent, Vallespir e Segarra até 1136 | Aragão | Condado de Barcelona |
| Serras de Teruel até 1168 | Aragão ou almorávidas | o governo de Albarracín |
| Empúries e Roses até 1249 | Castela | Barcelona e depois Aragão |
| Gallura até 1287, Logudoro até 1258, sul até 1257 | Pisa, Sacro Império ou senhorios genoveses | os juizados de Gallura, Torres e Cagliari |
| Cuneo e Mondovì de 1092 a 1258 | Provença ou Saboia | o governo de Saluzzo; antes, o de Turim |
| Bobbio e o sul do Pó até 1312 | Milão | Piacenza |
| Ferrara até 1083 e de 1101 a 1114 | marquesado | Toscana e Canossa; entre as duas e até 1207, a comuna |
| Brisgóvia até 1324, Zurique e Zug até 1172 | Habsburgo | Suábia, Zähringen e condes de Freiburg |
| Arran até 1265 | Escócia | reino das ilhas |
| Annandale até 1199 | Inglaterra | Escócia |
| Budjak até 1185 | Império Bizantino ou Peremyshl | pechenegues e cumanos |
| Norte de Satakunta até 1248 e istmo da Carélia até 1292 | Suécia | tavastianos e carélios |
| Ilhas e lascas do sul da China até 1275 | Império Mongol | Dinastia Song |
| Lascas na Grécia e na Albânia até 1351 | Império Otomano | o vizinho |

**Incerto:** o juizado de Torres e o de Gallura não têm limite traçado em fonte livre; a linha entre eles é aproximada. O domínio de Cuneo entre 1198 e 1258 (comuna, marqueses de Saluzzo, bispo de Asti) também: fica com Saluzzo, o mais citado.

Fontes: Wikipedia em inglês (os artigos citados em cada regra) e Cliopatria.

## Nomes e descrições de séculos depois (30/12)

Lendo um a um os nomes em vigor em 1050, 1075, 1100, 1120 e 1125 apareceram terras e nomes que só existem mais tarde. Valem para todos os anos, também os já publicados.

- Terra devolvida a quem governava antes (`nasce.txt`): Prosek de Dobromir Crisos só desde 1197 (antes, bizantino); nizaris da Síria só com Banias desde 1126 e Masyaf desde 1141; Império Mongol em Guyuan e Haiyuan só desde 1227 (antes, Xia Ocidental); cumanos no baixo Danúbio só desde 1091 (antes, pechenegues); comuna de Milão no Ticino só desde 1097; Toungoo no Tenasserim só desde 1510.
- Nome antigo (`funda.txt`): ducado da Caríntia antes dos Spanheim (1122); Hainaut sem os Avesnes até 1279; Vogtland antes dos bailios (1122); Holsácia saxônica antes dos Schauenburg (1110); arcebispado de Ravena e bispado de Como antes das comunas; bispado de Trieste até 1294; Krk sem o nome Frangipani até 1429; marca do Savinja antes de Žovnek; Carcassonne antes dos Trencavel (1067); Östringen antes de Jever; abadia de Ellwangen até 1459.
- Descrições (`faixas.txt`): 118 territórios traziam em todos os anos a frase de um único governante (Amadeu VIII na Saboia de 1050). A frase agora só aparece nos anos dele.

Onde a data exata não é segura (comunas italianas, Badaun, Phayao), ficou o primeiro ano com notícia na Wikipedia, e antes dele um nome neutro.

**Conferência:** cada correção foi comparada com o mapa que estava no ar, de 9 em 9 anos de 1126 a 1837. Quatro lugares tinham piorado e voltaram ao que eram: o Ulster de Eduardo Bruce (1315–1317), Piacenza e a região de Parma sob o papa (1322–1335), Mirandola (até 1549) e Banias dos nizaris (1126–1128). Uma linha de `nasce.txt` pode agora excluir anos (`1512;1322-1335`).

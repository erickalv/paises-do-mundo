"""Tabela de povos1000.py: regiões novas (REGIOES, na ordem em que entram no mapa) e nomes, tipos e descrições corrigidos por ano (FICHAS).
Região: k chave da ficha; a0, a1 anos; n nome; o descrição; t tipo; r religião; 'tudo' nomes trocados por inteiro (limitados a 'so', caixa
oeste, sul, leste, norte); 'pol' contorno aproximado (lon, lat), que só vale sobre os nomes de 'sobre'. Uma região nunca cobre outro nome.
Fontes e motivos: docs/decisoes/2026-12-31-fronteiras-1000-1049-novas-fontes.md. 'hb' = historical-basemaps."""
BISAO='Povos caçadores de bisão das Grandes Planícies'
OESTE=['Povos e chefias da África Ocidental','Zenagas (berberes sanhajas)','Berberes sanhajas (Hodh e Azawad)','Zenagas do Adrar (berberes sanhajas)']
SUDO=['Navajos','Utes','Povos indígenas','Chiricahua','Mescalero','Apaches','Havasupai','Jicarilla','Riro','Paiutes do sul','(vazio)']
REGIOES=[
 # sudoeste da América do Norte
 dict(k='c-povos-pueblos-ancestrais',a0=1000,a1=1299,n='Povos pueblos ancestrais (Chaco, Mesa Verde e outros)',tudo=['Hopis','Zunis','Tano','Pewa','Navajos'],sobre=SUDO,
      pol=[(-113,37),(-111,38),(-109,38.1),(-107.3,37.5),(-106.5,36.9),(-105.5,36.6),(-105.3,35.2),(-106.5,34.3),(-108,34.3),(-109.5,34.4),(-111,35),(-111.8,35.6),(-112.3,36.2)],
      o='aldeias de pedra e barro, com o centro no cânion do Chaco até cerca de 1130 e depois em Aztec e Mesa Verde; a região foi abandonada no fim do século XIII'),
 dict(k='c-cultura-mogollon',a0=1000,a1=1449,n='Cultura mogollon (Mimbres, Jornada e outras)',tudo=['Chiricahua','Riro'],sobre=SUDO+['Pima'],
      pol=[(-109.9,34.2),(-106.5,34.2),(-105.2,33.6),(-105,32),(-105.6,30.8),(-106.5,29.6),(-108.3,29.3),(-109.3,30.2),(-109.9,31.6),(-110.2,33)],
      o='aldeias do sul do Novo México e do norte de Chihuahua; Paquimé (Casas Grandes) foi o maior centro nos séculos XIII a XV'),
 dict(k='c-cultura-hohokam',a0=1000,a1=1449,n='Cultura hohokam',tudo=['Pima','Papago'],so=(-114.9,31.3,-109,35),sobre=['Povos indígenas','Yavapai','(vazio)','Pima'],
      pol=[(-113.2,32.4),(-113,33.7),(-112.2,34.4),(-111.4,34.4),(-110.6,33.6),(-110.4,32.2),(-111,31.4),(-112.5,31.4)],
      o='aldeias com canais de irrigação nos vales do Gila e do Salt'),
 dict(k='c-cultura-fremont',a0=1000,a1=1300,n='Cultura fremont',sobre=['Utes','Shoshones','Paiutes do sul','Povos indígenas','Navajos','(vazio)'],
      pol=[(-114.3,38),(-114.3,41.6),(-112.6,42.3),(-110.6,41.9),(-108.7,41),(-108.4,39.5),(-109,38.35),(-111,38.15),(-112.6,37.6)],
      o='aldeias e acampamentos do atual Utah, antes da chegada dos utes, shoshones e paiutes'),
 dict(k='c-tarahumaras-conchos-e-outros-povos',a0=1000,a1=1524,n='Tarahumaras, conchos e outros povos',tudo=['Apaches'],t='Povos indígenas'),
 dict(k='c-povos-do-pecos',a0=1000,a1=1499,n='Povos caçadores-coletores do Pecos',tudo=['Mescalero']),
 dict(k='c-povos-do-sul-do-texas',a0=1000,a1=1499,n='Povos caçadores-coletores do sul do Texas',tudo=['Lipan']),
 dict(k='c-comancheria-comanches-e-kiowas',a0=1000,a1=1705,n=None,tudo=['Comanches','Povos das planícies do sul','Apaches das planícies']),
 # Grandes Planícies
 dict(k='c-cacadores-de-bisao',a0=1000,a1=1499,n=BISAO,tudo=['Arapaho','Assiniboines','Kiowa','Lakotas (tetons)','Cheyennes','Crows'],sobre=['Povos indígenas'],pol=[(-105,44.6),(-103.2,44.6),(-103.2,45.6),(-105,45.6)],
      o='povos nômades a pé, de antes dos cavalos; os crows, lakotas, cheyennes, arapahos e outros chegaram a estas terras depois'),
 dict(k='c-cacadores-de-bisao',a0=1500,a1=1529,n=BISAO,tudo=['Arapaho','Assiniboines','Kiowa','Lakotas (tetons)'],sobre=['Povos indígenas'],pol=[(-105,44.6),(-103.2,44.6),(-103.2,45.6),(-105,45.6)],
      o='povos nômades a pé, de antes dos cavalos; os lakotas, arapahos e outros chegaram a estas terras depois'),
 dict(k='c-povos-do-baixo-missouri',a0=1000,a1=1599,n='Povos das aldeias do baixo Missouri',tudo=['Omaha','Ponca','Kansa','Osages'],
      o='aldeias de agricultores; os omahas, poncas, kansas e osages vieram do vale do Ohio e chegaram a estas terras no século XVII'),
 # Ártico e Labrador
 dict(k='c-labrador-innus',a0=1000,a1=1299,n='Labrador (innus e cultura Dorset)',sobre=['Terra Nova (beotucos)'],pol=[(-70,61),(-61,61),(-54,54.5),(-54.6,52.2),(-55.9,51.75),(-56.7,51.42),(-57.6,51.2),(-60,49.5),(-70,49.5)]),
 dict(k='c-labrador-innus',a0=1300,a1=1501,n='Labrador (innus e inuítes)',sobre=['Terra Nova (beotucos)'],pol=[(-70,61),(-61,61),(-54,54.5),(-54.6,52.2),(-55.9,51.75),(-56.7,51.42),(-57.6,51.2),(-60,49.5),(-70,49.5)]),
 # costa norte do Peru
 dict(k='c-tallanes',a0=1000,a1=1374,n='Tallanes (Piura e Tumbes)',sobre=['Reino Chimú','Chimú'],pol=[(-82,-3),(-79,-3),(-79,-5.9),(-82,-6.4)],o='curacados da costa norte, antes do domínio chimu',t='Povo'),
 dict(k='c-cultura-sican',a0=1000,a1=1374,n='Cultura sicán (Lambayeque)',sobre=['Reino Chimú','Chimú'],pol=[(-82,-6.4),(-79,-5.9),(-79,-6.4),(-79.25,-6.9),(-79.4,-7.15),(-80.5,-7.3)],
      o='dos vales de La Leche, Lambayeque e Zaña, tomados pelo Reino Chimú por volta de 1375',t='Povo'),
 dict(k='c-cultura-casma',a0=1000,a1=1199,n='Cultura casma',sobre=['Reino Chimú','Chimú'],pol=[(-79.2,-8.5),(-77.9,-8.45),(-76.5,-10.6),(-78.5,-10.6)],o='da costa entre os vales de Chao e de Huarmey, antes do avanço do Reino Chimú para o sul',t='Povo'),
 dict(k='c-cultura-casma',a0=1200,a1=1374,n='Cultura casma',sobre=['Reino Chimú','Chimú'],pol=[(-79.2,-9.1),(-77.9,-9),(-76.5,-10.6),(-78.5,-10.6)],o='dos vales de Casma a Huarmey, tomados depois pelo Reino Chimú',t='Povo'),
 dict(k='c-cultura-chancay',a0=1000,a1=1399,n='Cultura chancay',sobre=['Reino Chimú','Chimú'],pol=[(-78.5,-10.6),(-76,-10.6),(-76,-12.5),(-78.5,-12.5)],o='dos vales de Huaura, Chancay e Chillón, de antes do domínio chimu e inca',t='Povo'),
 dict(k='c-reino-chimu',a0=1000,a1=1437,n=None,tudo=['Reino Chimú'],sobre=['Chimú'],pol=[(-80.6,-7.2),(-79.5,-7.2),(-79,-7.8),(-78.6,-8.45),(-79.4,-8.6)]),
 dict(k='c-cultura-cajamarca',a0=1000,a1=1437,n='Cultura cajamarca',tudo=['Chimú'],so=(-79.6,-10,-77,-5.8),o='da serra de Cajamarca, tomada pelos incas no século XV',t='Povo'),
 dict(k='c-wari-ayacucho',a0=1000,a1=1099,n='Wari',tudo=['Chancas','Chankas'],o='em declínio; o centro, perto de Ayacucho, ficou abandonado por volta de 1100',t='Império'),
 # resto da América do Sul
 dict(k='c-cultura-marajoara',a0=1000,a1=1199,n='Cultura marajoara',tudo=['Caçadores-coletores do Caribe'],o='aldeias sobre aterros na ilha do Marajó, conhecidas pela cerâmica'),
 dict(k='c-aruas-marajo',a0=1200,a1=1615,n='Aruãs (Marajó)',tudo=['Caçadores-coletores do Caribe']),
 dict(k='c-taironas',a0=1000,a1=1537,n='Taironas',tudo=['Kogui/Kaggabba'],o='cidades de pedra da Sierra Nevada de Santa Marta; os koguis são descendentes deles'),
 # África
 dict(k='c-reino-de-tekrur',a0=1000,a1=1034,n='Reino de Tekrur',sobre=OESTE,t='Reino',o='das duas margens do rio Senegal',
      pol=[(-16.5,15.8),(-16.3,16.9),(-13.8,16.9),(-12.3,15.6),(-12.2,15.1),(-11.8,14.9),(-11.7,14.6),(-12.5,14.4),(-13.2,14.6),(-13.7,15.1),(-15.1,15.7)]),
 dict(k='c-reino-de-tekrur',a0=1035,a1=1285,n='Reino de Tekrur',sobre=OESTE,t='Reino',r='Islã sunita',o='das duas margens do rio Senegal; muçulmano desde o rei War Jabi',
      pol=[(-16.5,15.8),(-16.3,16.9),(-13.8,16.9),(-12.3,15.6),(-12.2,15.1),(-11.8,14.9),(-11.7,14.6),(-12.5,14.4),(-13.2,14.6),(-13.7,15.1),(-15.1,15.7)]),
 dict(k='c-imperio-de-gana',a0=1000,a1=1053,n=None,tudo=['Império de Gana'],sobre=OESTE,
      pol=[[(-8.55,15.5),(-8.5,16.6),(-8,17.5),(-7.7,17.6),(-5.6,16.9),(-5.5,15.5)],[(-10.9,17),(-10.9,17.8),(-9.9,17.9),(-7.9,17.6),(-8.4,16.4),(-9.5,16.7)]]),
 dict(k='c-imperio-de-gana',a0=1054,a1=1202,n=None,tudo=['Império de Gana'],sobre=OESTE,
      pol=[(-8.55,15.5),(-8.5,16.6),(-8,17.5),(-7.7,17.6),(-5.6,16.9),(-5.5,15.5)]),
 # Sibéria
 dict(k='c-quirguizes-do-ienissei-tributarios-do-canato-zungar',a0=1000,a1=1206,n=None,tudo=['Quirguizes do Ienissei'],sobre=['Povos da Sibéria (evenques, iacutos, samoiedos e outros)','(vazio)'],
      pol=[(88.8,50),(90,52),(90.3,55),(93,55.8),(95.5,54.6),(96.2,53),(98.9,52.4),(99,51),(99,49.4),(94,49.3),(91,49.3),(88.8,49.9)]),
 # Oceania
 dict(k='c-imperio-tui-tonga',a0=1000,a1=1499,n='Império Tuʻi Tonga',tudo=['Tonga'],t='Império',o='dos chefes sagrados de Tonga, com influência sobre as ilhas vizinhas'),
 dict(k='c-havai-povoamento',a0=1000,a1=1218,n='Ilhas Havaianas (época do povoamento)',tudo=['Ilhas Havaianas (chefias rivais)'],o='navegadores polinésios; a data da chegada é discutida, de antes de 1000 até o século XIII'),
 dict(k='c-taiti-povoamento',a0=1000,a1=1149,n='Taiti e ilhas da Polinésia (início do povoamento)',tudo=['Taiti e ilhas da Polinésia (chefias rivais)'],o='chegada dos navegadores polinésios, entre 1000 e 1150'),
 dict(k='c-chefias-fijianas',a0=1000,a1=1870,n='Chefias fijianas',tudo=['(vazio)'],so=[(176.5,-19.5,180,-15.8),(-180,-21,-178,-15.8)],t='Chefias'),
 dict(k='c-novas-hebridas-povos',a0=1000,a1=1899,n='Povos das Novas Hébridas',tudo=['(vazio)'],so=(166,-20.6,170.5,-13),t='Povos e chefias'),
 dict(k='c-canaques',a0=1000,a1=1852,n='Povos canaques',tudo=['(vazio)'],so=(163,-23,168.4,-19.4),t='Povos e chefias'),
 dict(k='c-ilhas-salomao-povos',a0=1000,a1=1892,n='Povos das Ilhas Salomão',tudo=['(vazio)'],so=(155.4,-12.6,170.5,-6.6),t='Povos e chefias'),
]
T='Religiões tradicionais'
FICHAS=[]
def f(k,a0,a1,**c): FICHAS.append((k,a0,a1,c))
def sem(k,a0,a1): f(k,a0,a1,o=None)
f('c-inuites',1000,1199,n='Cultura Dorset',o='povo do leste do Ártico, antes da chegada dos inuítes, vindos do Alasca')
f('c-inuites',1200,1299,n='Cultura Dorset e inuítes',o='os inuítes, vindos do Alasca, substituíram aos poucos a cultura Dorset')
f('c-groenlandia-inuites-reivindicada-pela-dinamarca-noruega',1000,1199,n='Groenlândia (cultura Dorset)')
f('c-groenlandia-inuites-reivindicada-pela-dinamarca-noruega',1200,1260,n='Groenlândia (cultura Dorset e inuítes)')
f('c-povos-da-siberia-evenques-iacutos-samoiedos-e-outros',1000,1206,n='Povos da Sibéria (evenques, samoiedos e outros)')
f('c-transbaikalia-buriates-e-evenques',1000,1206,n='Transbaikália (povos do Baikal)')
f('c-povos-do-amur-daurs-evenques-e-nanais',1000,1232,n='Povos do Amur (mohes, jurchéns e outros)')
f('c-povos-do-amur-daures-solons-e-jurchens-do-leste',1000,1232,n='Povos do Amur (mohes, jurchéns e outros)')
f('c-imperio-de-gana',1000,1053,o='do povo soninquê, com a capital em Koumbi Saleh; dominava também Audagoste')
f('c-imperio-de-gana',1054,1076,o='do povo soninquê, com a capital em Koumbi Saleh; perdeu Audagoste para os almorávidas em 1054')
f('c-reinos-mossis',1000,1049,n='Povos do alto Volta',t='Povos e chefias')
f('c-sultanato-de-damagaram-zinder',1000,1379,n='Zinder (chefias hauçás)',t='Chefaturas')
f('c-tribos-saarauis',1000,1399,n='Berberes sanhajas (Saara ocidental)',t='Tribos')
f('c-jicarilla',1000,1399,n='Povos das planícies do sul (leste do Novo México)')
f('c-reino-bemba',1000,1699,n='Povos bantos do planalto do Chambeshi',t='Povos e chefias',o=None)
# descrições que falavam de fatos de séculos depois: só valem desde a data delas
for k,ate in [('c-tribos-saarauis',1883),('c-povos-do-alto-nilo-dincas-nueres-chilucos-e-outros',1820),('c-tribos-mouras-e-arabes-hodh-e-azawad',1399),('c-tribos-do-sul-oranes-independentes',1499),
    ('c-reinos-azandes',1699),('c-reinos-e-chefias-do-arquipelago-malaio',1601),('c-chefaturas-xonas',1837),('c-sultanato-dos-majeerteen',1499),('c-namas-e-orlams',1779),('c-quirguizes-do-pamir-oriental',1599),
    ('c-comancheria-comanches-e-kiowas',1820),('c-tihama-xarifes-de-abu-arish',1799),('c-reinos-bugis-menores-soppeng-sidenreng-e-outros',1608),('c-estados-rajaputes-das-colinas-do-punjab',1699),
    ('c-sultanato-de-indragiri',1297),('c-sultanato-de-berau',1599),('c-potawatomis',1782),('c-chechenia-e-daguestao-povos-e-canatos-independentes',1721),('c-wyandots-shawnees-e-odawas',1794),
    ('c-chefias-do-oeste-do-punjab-siais-tiwanas-e-outros',1700),('c-sultanato-de-banten',1681),('c-povos-do-amur-daurs-evenques-e-nanais',1642),('c-imamato-zaidita-do-iemen',1505),
    ('c-reino-purepecha-michoacan',1299),('c-reino-paramara-de-malwa',1142)]: sem(k,1000,ate)
f('c-sultanato-dos-majeerteen',1000,1499,t='Povos e chefias')
f('c-sultanato-de-banten',1552,1681,o='sultanato do oeste de Java')
f('c-reino-paramara-de-malwa',1000,1142,o='da dinastia Paramara, com a capital em Dhar')
f('c-reino-chimu',1000,1219,o='do vale do Moche, com capital em Chan Chan')

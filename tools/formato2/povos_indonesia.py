"""Tabela para povos1000.py (TABELA=povos_indonesia): ilhas e pedaços da Indonésia que passavam a "Índias Orientais Holandesas" já em 1605 e
antes disso eram só "Reinos e chefias do arquipélago malaio" (issue 70). Ilha afastada: nome próprio até a chegada do governo holandês; pedaço
de Sumatra ou de Celebes: o mesmo Estado do vizinho de borda mais longa, ano a ano. O contorno de cada pedaço está em indonesia70.json.
Datas, fontes e o que é aproximado: docs/decisoes/2026-12-31-oito-issues-da-revisao.md."""
import json,os
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'indonesia70.json')))
IOH=['Reinos e chefias do arquipélago malaio']+['Índias Orientais Holandesas'+v for v in('',' (ocupação britânica)',' (Reino da Holanda)',' (Império Francês)')]
def il(k,g,a1,n,o,a0=1000,**kw): return dict(k=k,a0=a0,a1=a1,n=n,sobre=IOH,pol=P[g],o=o,**kw)
R='Reinos e chefias'
REGIOES=[
 il('c-chefias-e-reinos-de-sangihe-e-talaud','talaud',1676,'Chefias e reinos de Sangihe e Talaud','sob controle holandês desde 1677',t=R),
 il('c-aldeias-das-ilhas-aru','aru',1881,'Aldeias das ilhas Aru','aldeias independentes; a Companhia Holandesa só teve um forte pequeno em Wokam; o governo holandês chegou por volta de 1882'),
 il('c-aldeias-das-ilhas-kei','kei',1881,'Aldeias das ilhas Kei','aldeias e chefes próprios; o governo holandês chegou por volta de 1882'),
 il('c-aldeias-das-ilhas-tanimbar','tanimbar',1911,'Aldeias das ilhas Tanimbar','aldeias independentes; governo holandês de fato só com a campanha de 1912'),
 il('c-aldeias-das-ilhas-babar','babar',1909,'Aldeias das ilhas Babar','aldeias independentes; posto do governo holandês desde 1910'),
 il('c-aldeias-das-ilhas-do-sudoeste','sudoeste',1871,'Aldeias das ilhas do Sudoeste (Wetar, Kisar, Leti e outras)','chefes próprios; a Companhia Holandesa teve um forte em Kisar (1665–1819); governo holandês em Leti desde 1872'),
 il('c-aldeias-das-ilhas-batu','batu',1899,'Aldeias das ilhas Batu','aldeias independentes, como as de Nias'),
 il('c-reinos-de-solor-adonara-e-lembata','solor',1909,'Reinos de Solor, Adonara e Lembata','reis próprios; fortes portugueses e depois holandeses em Solor; governo holandês de fato só em 1910',t=R),
 il('c-reinos-de-alor-e-pantar','alor',1909,'Reinos de Alor e Pantar','reis do litoral e aldeias do interior; governo holandês de fato só em 1910',t=R),
 il('c-reinos-de-savu','savu',1755,'Reinos de Savu','reis próprios, até os tratados com a Companhia Holandesa em 1756',t=R),
 il('c-reinos-de-roti','roti',1661,'Reinos de Roti','reis próprios, reconhecidos pela Companhia Holandesa desde 1662',t=R),
 il('c-reinos-e-chefias-de-selayar','selaiar',1604,'Reinos e chefias de Selayar','reis próprios, antes do domínio de Gowa',t=R),
 il('c-sultanato-de-gowa','selaiar',1666,None,None,a0=1605),
 il('c-aldeias-de-bawean-e-kangean','bawean',1292,'Aldeias de Bawean e das ilhas Kangean','ilhas ao norte de Java e de Madura, antes de Majapahit'),
 il('c-reinos-e-chefias-do-arquipelago-malaio','lepar',1805,None,None,a0=1605),
 il('c-sultanato-de-aceh','aceh',1873,'Sultanato de Aceh',None,a0=1815,t='Sultanato',r=None),
 dict(k='c-povos-mentawais',a0=1000,a1=1903,n='Povos mentawais',sobre=IOH+['Dharmasraya (reis malaios)','Reino de Pagaruyung (Minangkabau)','Sultanato de Aceh'],
      pol=[[(98.4,-.75),(99.4,-.75),(99.4,-1.95),(98.4,-1.95)],[(99.4,-1.95),(99.95,-1.95),(100.7,-2.5),(100.7,-3.5),(99.8,-3.5),(99.4,-2.5)]],
      o='aldeias independentes de Siberut, Sipora e Pagai; governo holandês de fato só no começo do século XX'),
]
# o mesmo Estado do vizinho, ano a ano
VIZINHO={
 'aceh':[(1000,1523,'c-reinos-do-norte-de-sumatra-pasai-pidie-daya-e-lamuri'),(1524,1814,'c-sultanato-de-aceh'),(1874,1897,'c-aceh-resistencia-do-sultanato')],
 'costa':[(1000,1538,'c-reino-de-aru'),(1539,1861,'c-principados-malaios-da-costa-leste-de-sumatra-deli-langkat-asahan-e-outros')],
 'batak':[(1000,1903,'c-povos-bataks')],
 'tapanuli':[(1000,1838,'c-povos-bataks')],      # litoral: governo holandês desde a tomada de Barus, 1839
 'batak2':[(1000,1832,'c-povos-bataks')],
 'siak':[(1000,1458,'c-principados-malaios-da-costa-leste-de-sumatra-deli-langkat-asahan-e-outros'),(1459,1510,'c-sultanato-de-malaca'),
         (1511,1527,'c-sultanato-de-malaca-corte-exilada-em-bintao-e-kampar'),(1528,1722,'c-sultanato-de-johor-riau'),(1723,1857,'c-sultanato-de-siak')],
 'indragiri':[(1000,1837,'c-sultanato-de-indragiri')],
 'palembang':[(1000,1820,'c-sultanato-de-palembang')],
 'lampung':[(1000,1749,'c-sultanato-de-banten')],
 'pagaruyung':[(1000,1820,'c-reino-de-pagaruyung-minangkabau')],
 'gowa':[(1000,1666,'c-sultanato-de-gowa')],       # tratado de Bongaya, 1667
 'celebes':[(1000,1904,'c-reinos-e-povos-do-centro-e-sudeste-de-celebes-sigi-mori-konawe-e-outros')],
 'ternate':[(1000,1682,'c-sultanatos-de-ternate-e-tidore-e-seus-tributarios')],
 'timor':[(1000,1652,'c-reinos-de-timor-sob-os-topasses')],      # forte Concordia, em Kupang, 1653
 'bawean':[(1293,1477,'c-imperio-majapahit'),(1478,1526,'c-majapahit-daha'),(1527,1623,'c-ducado-de-surabaya-e-aliados-madura-tuban-e-gresik'),
           (1624,1675,'c-sultanato-de-mataram'),(1676,1677,'c-java-oriental-rebeliao-de-trunajaya'),(1678,1742,'c-sultanato-de-mataram')]}
REGIOES+=[il(k,g,b,None,None,a0=a) for g,v in VIZINHO.items() for a,b,k in v]
FICHAS=[]

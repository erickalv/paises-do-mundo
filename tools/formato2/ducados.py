"""Alemanha antes de os principados existirem (919-1179): condados, cidades e senhorios que o mapa mais novo deixava para trás
voltam ao ducado de que faziam parte. Até 1137 (morte de Lotário III, duque da Saxônia) o interior aparece por ducados; de 1138 em
diante só entram aqui os condados com fundação posterior. Bispados e abadias com terra própria só desde o ano 1000.
Marcas, Boêmia, Baviera, Lorena, Luxemburgo, Hainaut, Holanda, Flandres e Lovaina têm nome próprio e ficam.
Contornos aproximados pelos limites dos bispados e rios usados nos mapas dos ducados. Wikipedia: Stem duchy, Duchy of Saxony,
Duchy of Franconia, Duchy of Swabia, Lower Lotharingia, Duchy of Lorraine, Landgraviate of Thuringia"""
from shapely.geometry import Polygon
SAX=Polygon([(8.0,54.2),(8.0,53.45),(7.6,53.1),(7.05,53.0),(7.0,52.4),(6.75,52.05),(6.7,51.85),(6.9,51.5),(7.15,51.35),(7.5,51.1),(7.9,50.95),(8.5,51.0),(8.9,51.2),(9.4,51.35),(9.65,51.4),
    (10.2,51.45),(10.7,51.6),(11.4,51.35),(11.95,51.4),(12.0,51.9),(12.2,52.2),(11.65,52.6),(11.6,53.0),(11.2,53.15),(10.6,53.4),(10.6,53.9),(10.3,54.25),(9.9,54.35),(8.8,54.35)])
FRA=Polygon([(7.9,50.95),(7.6,50.95),(7.4,50.6),(7.5,50.35),(7.7,50.0),(7.3,49.75),(7.1,49.4),(7.4,49.1),(7.9,49.0),(8.2,48.95),(8.4,48.85),(8.9,48.95),(9.3,49.0),(10.0,49.1),(10.5,49.0),(10.9,48.95),
    (11.2,49.0),(11.4,49.3),(11.6,49.6),(11.9,49.9),(12.1,50.2),(11.9,50.4),(11.3,50.5),(10.8,50.45),(10.4,50.7),(10.1,51.0),(10.2,51.2),(10.2,51.45),(9.65,51.4),(9.4,51.35),(8.9,51.2),(8.5,51.0)])
SUA=Polygon([(8.2,48.95),(8.4,48.85),(8.9,48.95),(9.3,49.0),(10.0,49.1),(10.5,49.0),(10.9,48.95),(10.88,48.6),(10.9,48.2),(10.8,47.7),(10.7,47.5),(10.4,47.4),(10.2,47.1),(10.3,46.85),(10.3,46.6),(9.5,46.3),
    (8.9,46.5),(8.4,46.55),(8.1,46.8),(7.7,47.05),(7.5,47.4),(7.0,47.45),(6.85,47.8),(7.05,48.3),(7.3,48.7),(7.5,48.95),(7.9,49.0)])
TUR=Polygon([(10.2,51.45),(10.2,51.2),(10.1,51.0),(10.4,50.7),(10.8,50.45),(11.3,50.5),(11.9,50.4),(12.2,50.7),(12.1,51.0),(11.95,51.4),(11.4,51.35),(10.7,51.6)])
BXL=Polygon([(4.2,51.35),(4.2,51.0),(3.9,50.7),(3.3,50.35),(3.3,50.0),(4.2,49.95),(5.0,49.95),(5.8,50.05),(6.3,50.3),(7.0,50.4),(7.4,50.6),(7.6,50.95),(7.9,50.95),(7.5,51.1),(7.15,51.35),(6.9,51.5),(6.7,51.85),
    (6.75,52.05),(7.0,52.4),(7.05,53.0),(6.0,52.95),(5.0,52.7),(4.2,52.0),(3.5,51.5)])
ALL_=Polygon([(5.0,49.95),(5.0,49.3),(5.2,48.6),(5.7,48.0),(6.85,47.8),(7.05,48.3),(7.3,48.7),(7.5,48.95),(7.9,49.0),(7.4,49.1),(7.1,49.4),(7.3,49.75),(7.7,50.0),(7.5,50.35),(7.4,50.6),(7.0,50.4),(6.3,50.3),(5.8,50.05)])
BAV=Polygon([(10.9,48.95),(10.88,48.6),(10.9,48.2),(10.8,47.7),(10.7,47.5),(10.4,47.4),(10.2,47.1),(10.3,46.85),(10.4,46.6),(11.2,46.7),(12.4,46.7),(12.9,47.05),(13.7,47.25),(14.3,47.6),(14.7,47.8),(14.5,48.3),
    (13.8,48.75),(12.7,49.3),(12.4,49.9),(12.1,50.2),(11.9,49.9),(11.6,49.6),(11.4,49.3),(11.2,49.0)])
MENOR=['Condado de ','Condado do ','Condados de ','Cidade Livre','Cidade de ','Principado de ','Principados de ','Ducado de Cleves','Margraviato de ','Estados menores do Sacro','Senhorio de ','Burgraviato','Alsácia (','Terras dos guelfos',
    'Ducado de Berg','Ducado de Brunsvique','Palatinado','Sacro Império Romano','Reino da Germânia','Territórios da Suábia','Schaffhausen']
FICA=('Condado de Luxemburgo','Condado de Flandres','Condado de Hainaut','Condado de Namur','Condado de Limburgo','Condado de Bar','Condado de Ferrette','Principado de Neuch','Senhorio de Mecklem','Marca','Reino da Borg','Principado de Montb')
IGREJA=['Principado-','Príncipe-','Arcebispado','Eleitorado de Mog','Eleitorado de Col','Eleitorado de Tr','Bispado','Abadia','Prebostado']
class Menores(set):   # nomes que começam por um destes, menos os que têm vida própria (FICA)
    def __contains__(s,n): return n.startswith(tuple(s)) and not n.startswith(FICA)
GUELFOS=['Principado de Calenberg','Principado de Lüneburg','Principado de Grubenhagen','Principado de Brunsvique','Cidade de Brunsvique','Terras dos guelfos','Ducado de Brunsvique']
def regras():
    R=[]; M=Menores(MENOR); I=Menores(IGREJA)
    D=[(SAX,[(919,1137,'Ducado da Saxônia')]),(FRA,[(919,938,'Ducado da Francônia'),(939,1137,'Francônia (terras do rei)')]),(TUR,[(919,1137,'Turíngia (condados)')]),(SUA,[(919,1137,'Ducado da Suábia')]),
       (BXL,[(925,958,'Ducado da Lotaríngia'),(959,1137,'Ducado da Baixa Lorena')]),(ALL_,[(925,958,'Ducado da Lotaríngia'),(959,1137,'@6.18,48.69')]),(BAV,[(919,1137,'@12.6,48.45')])]
    for g,p in D: R+=[(g,I,[(a,min(b,999),n) for a,b,n in p if a<1000]),(g,M,p)]
    R+=[(SAX,Menores(GUELFOS),[(1138,1179,'Ducado da Saxônia')]),(SAX,Menores({'Condado de Waldeck','Schaumburg'}),[(1138,1179,'Ducado da Saxônia')]),
        (SUA.union(FRA),Menores({'Condado de Hanau','Condados de Solms'}),[(1138,1142,'Francônia (terras do rei)')]),(TUR,{'Landgraviato da Turíngia (ludovíngios)'},[(919,1130,'Turíngia (condados)')]),
        (FRA.union(SAX),{'Landgraviato da Turíngia (ludovíngios)'},[(919,1121,'Francônia (terras do rei)')])]   # Hesse passou aos ludovíngios pela herança dos Giso (1122)
    return R
FICHA={'Ducado da Suábia':('Ducado','ducado do sul da Alemanha, com a Alsácia e boa parte da Suíça; dos Hohenstaufen desde 1079','blank','Duchy of Swabia','Cristianismo católico'),
'Ducado da Francônia':('Ducado','de Conrado e do irmão Eberardo; sem duque próprio depois da morte de Eberardo, em 939','blank','Duchy of Franconia','Cristianismo católico'),
'Francônia (terras do rei)':('Terras da coroa','ducado sem duque desde 939: condados, bispados e abadias ligados direto ao rei; terra de origem da dinastia sália','blank','Duchy of Franconia','Cristianismo católico'),
'Ducado da Saxônia':('Ducado','norte da Alemanha, do Reno ao Elba; dos Billung até 1106, de Lotário de Supplinburg e depois dos guelfos, até a partilha de 1180','blank','Duchy of Saxony','Cristianismo católico'),
'Turíngia (condados)':('Condados','sem duque próprio, de vários condes e do arcebispo de Mogúncia; landgraviato só em 1131','blank','Landgraviate of Thuringia','Cristianismo católico'),
'Ducado da Baixa Lorena':('Ducado','a parte norte da Lotaríngia, separada em 959; os duques de Lovaina a tiveram de 1106 a 1128 e desde 1142','blank','Lower Lotharingia','Cristianismo católico'),
'Ducado da Lotaríngia':('Ducado','reino de Lotário II, disputado entre francos do leste e do oeste e ducado alemão desde 925; dividido em 959','blank','Lotharingia','Cristianismo católico')}

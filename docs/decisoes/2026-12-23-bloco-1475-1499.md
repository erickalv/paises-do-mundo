# Decisão: bloco 4.1a, 1475–1499 (mundo inteiro)

Primeira parte da etapa 4 (840–1499). O plano previa blocos de 50 anos; este ficou com 25 porque o período traz quebras grandes: o fim do Estado borgonhês, Novgorod, Granada, Matias Corvino em Viena e o começo da expansão portuguesa e espanhola no Atlântico.

## Regra
- A mesma dos blocos anteriores: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. A divisão parte da de 1500, já corrigida, e muda só o que era diferente.
- Vale quem governava de fato em 31/dez. Guerras, ocupações e reinos sem fronteira traçada entram por cima, em **linha solta**, desenhados pelas cidades de cada lado (`pontos53.txt`).
- Onde duas fontes discordam e não apareceu uma terceira que decidisse, ficou a opção mais conservadora: o governo mais antigo, a área menor, ou o campo vazio.
- **Prova:** `cidades53.py` pergunta ao arquivo final quem manda em cada cidade e ano, de 1475 a 1499: 2.365 de 2.365. As provas dos blocos seguintes continuam certas; as diferenças que restam nelas são as correções desta página, já lidas uma a uma, e Menton em 1940, já conhecido.

## Europa ocidental
- **Borgonha:** Carlos, o Temerário, morreu em 5 de janeiro de 1477, então o Estado borgonhês vai até 1476. O ducado e as cidades do Somme passam à França em 1477; os Países Baixos ficam com Maria (até março de 1482) e depois com os Habsburgo. **Artois** francês de 1477 a 1491, menos Saint-Omer. **Franco-Condado** francês de 1479 a 1492 (devolvido em maio de 1493).
- **Gueldres** borgonhesa até 1476 e de 1481 a 1491; livre no resto. **Lorena** ocupada só em 31/dez/1475. **Liège** como protetorado até 1476.
- **Provença** até 1480. **Bretanha** como ducado até 1490: o casamento de Ana com Carlos VIII foi em dezembro de 1491. **Rossilhão** francês até 1492.
- **Castela e Aragão** aparecem separadas até 1478: Fernando só herdou Aragão em janeiro de 1479. **Toro e Zamora** com Portugal em 1475.
- **Granada** praça por praça: Alhama (1482), Ronda e Marbella (1485), Loja (1486), Málaga (1487), Vera (1488), Baza, Almería e Guadix (1489). A capital caiu em 2 de janeiro de 1492, então ainda é do emirado em 31/dez/1491.
- **Canárias:** Gran Canária (1483), La Palma (1493), Tenerife (1496). As outras já eram de Castela.
- **Senhorio das Ilhas** até 1492. **Berwick** escocesa até 1481.

## Itália e Mediterrâneo
- **Milão** dos Sforza até 1498, com Cremona. **Gênova** sob o duque de Milão até 1477 e de 1488 a 1498; república entre as duas datas. **Pisa** de Florença até 1493. **Rovigo** de Ferrara até 1481.
- **Romanha:** Forlì dos Ordelaffi, Imola dos Riario, as duas dos Riario de 1480 a 1498; Cesena do papa; Rimini e Pesaro com os seus senhores.
- **Nápoles** aragonesa no bloco todo. Carlos VIII esteve na capital só de fevereiro a julho de 1495, sem passar por um 31/dez. **Otranto** otomana em 31/dez/1480.
- **Chipre** reino até 1488. **Cefalônia** otomana de 1479 a 1499, menos 1483 e 1484; **Zacinto** veneziana desde 1483.
- **Albânia:** Krujë e Lezhë venezianas até 1477, Shkodër até 1478. **Zeta** dos Crnojević até 1495. **Novi** dos Kosača até 1481.

## Europa central e oriental
- **Matias Corvino** aparece à parte na Morávia, Silésia e Lusácia, que governou de fato até 1489, e na Baixa Áustria de 1485 a 1489. **Sigismundo** no Tirol até 1489. **Gorízia** até o fim do bloco.
- **Saxônia** inteira até a partilha de 1485. **Württemberg** condado até 1494.
- **Novgorod** até 1477, **Tver** até 1484, **Vyatka** até 1488. A terra de Vyatka é desenhada só em volta das quatro cidades que as fontes dão.
- **Moldávia** com Kilia e Akkerman até 1483. **Suécia** dos Sture até 1496; João I em 1497.

## Ásia
- **Timúridas** em Samarcanda e em Hisar até o fim do século, com Khusrau Shah em Hisar e Kunduz em 1499. **Moghulistão** com Kashgar até 1479; **Hami** de Turfan nos anos das ocupações.
- **Jaunpur** dos Sharqi até 1478 e, no Bihar, até a década de 1490. **Champaner** até 1483. **Kamata** até 1497. O **sultanato bahmânida** vale de fato até 1489 e só no nome depois.
- **Catmandu** unido sob Yaksha Malla até 1481.
- **Kotte** reina sobre todo o litoral do Ceilão.

## África e Américas
- **Império Inca** pelas etapas da Cliopatria até 1496, com a costa dos chimus; o limite do OpenHistoricalMap é o do auge e só vale desde 1497.
- **São Tomé** sem colonos até 1484. **Melilla** de Fez até 1496.
- **Império Asteca** pela forma da Cliopatria, por etapas, com Tlaxcala por dentro. **Hispaniola** taína até 1493.

## Terras dadas cedo demais a um governo (corrigidas também de 1500 em diante)
A conferência do primeiro ano achou lugares em que o mapa de base, ou o OpenHistoricalMap, dá a terra a um governo décadas antes da hora. As regras ficam em `tools/formato2/remenda.py`, com a área, os anos e a fonte de cada uma, e valem também para os anos seguintes, já publicados (até 1917 na costa de Kotor) (issue 75).
- **Semirechye, norte do Quirguistão e vale do Ili:** apareciam com os oirates já em 1475 e com o Canato Zungar desde 1634. Ficam com os mogóis (Yunus Khan, depois Mahmud de Tasquente) até 1510, e com cazaques e quirguizes depois. Os zungares entram com as campanhas de Galdan (Semirechye, 1681) e de Tsewang Rabtan (Taraz e os quirguizes, 1685). A Cliopatria já dá a Semirechye aos zungares por volta de 1640; sem uma segunda fonte com data, ficou o governo anterior.
- **Leste de Marrocos** no reino de Fez até 1548. **Derbent** com o Xirvan até 1508. **Colinas de Chittagong** com o Arracão. **Goa** com os bahmânidas até 1489. **Saluzzo** sem o "França" no nome até 1547. **Djaro-Belokani** com a Caquétia até 1615. **Frísia** livre até 1497. **Quizil Cum** com quem tinha Bucara.
- **Zeta:** a área da Montenegro velha segue os Crnojević até 1495 e os otomanos até 1515.
- **Creta** inteira com Veneza até 1644 (o mapa de base só deixava Cândia); Chania é otomana em 1645, o resto em 1646, Cândia em 1669.
- **Iêmen:** o planalto e Marib só são otomanos a partir de 1547. Antes, imamato zaidita, taíridas e tribos.
- **Yedisan (sul da Ucrânia):** estepe até 1491, Canato da Crimeia de 1492 (fortaleza de Özü) a 1537, otomano desde a campanha da Moldávia (1538). A Wikipedia diz que Khadjibey (Odesa) passou aos otomanos já em 1529; ficou uma data só para a região.
- **Cáucaso:** Artvin e Ardanuç com Samtskhe até 1550; Batumi com a Gúria até 1546; Ossétia sem Estado até 1773; litoral do Daguestão com os povos locais até 1812.
- **Rússia:** sul dos Urais, Perm e Kungur com os bashkires até 1556 (os Stroganov chegam em 1558); Cherdyn (Grande Perm) com Moscou desde 1472; Nova Zembla com os samoiedos até 1597; fatias do Altai, da Buriácia e do Trans-Ural seguem o vizinho até a chegada dos cossacos.
- **Estepe a oeste do Volga** com a Grande Horda até 1501, depois com os nogais.
- **Finale** é o marquesado dos Del Carretto até 1601 (a Espanha pôs guarnição em 1571 e só tomou posse em 1602). **Taghaza** é do Songai desde 1493. **Las Bela** com as chefias brahuis até 1591. **Golog** com o Kokonor e **deserto de Lop** com os mogóis e Yarkent. **San Juan** (Novo México) com os Navajos.
- Conferência usada: `confronto.py` compara o mapa de um ano com a Cliopatria ponto a ponto, e `visiveis.py … ilhas` lista os pedaços de um governo cercados por terra de outros. Cada diferença foi lida uma a uma; as que a Cliopatria erra ficaram como estavam.
- **Nomes da época:** Kutai, Negara Daha, Buton e Berau como reinos antes do islã; Pamir Oriental sem Estado até 1599; Yuan do Norte em toda a Mongólia até 1542; Kokonor sem os mongóis de Ibrahim e Arbus até 1508; Luba, Deogarh, Sambalpur, Akwamu e a costa leste de Sumatra com o nome anterior à fundação do Estado; Bahamas dos lucaios até 1512.
- **Costa da Crimeia** e Kerch: sandjaco otomano de Kefe de 1475 a 1770, não do Canato (o mapa de base dava a península inteira ao cã). **Gazária** genovesa antes disso.
- **Kotor, Perast e Budva** venezianas até 1796, não montenegrinas. **Baixa Navarra** separada da França: reino de Navarra até 1511, Espanha até 1521 e de 1524 a 1527, reino próprio dos Albret nos outros anos até a união de 1620. **Béarn** soberano de 1347 a 1619.
- **Merv** com quem tinha o Coração até 1524; de 1525 a 1599 as fontes divergem e ficou como estava; persa de 1600 a 1714. **Ustyug** com Moscou desde 1452. **Gibraltar** castelhana desde agosto de 1462.
- **Málaga e Vélez-Málaga** com Castela já em 31/dez/1487. As bases britânicas de hoje no Chipre seguem o governo da ilha.
- **Mayotte** entra com as outras ilhas Comores.

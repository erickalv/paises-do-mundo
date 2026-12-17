# Triagem dos vazios da varredura por 3 fontes (17/dez/2026)

`tools/triagem-vazios.py` confere cada vazio (terra sem nome, área ≥ 20) da varredura (docs/varredura-fronteiras.md, 840–1945) no ponto central, no ano do meio, com historical-basemaps (nomes genéricos como "caçadores-coletores" ignorados), Cliopatria e OHM. Regra: só se corrige com as 3 fontes dando o mesmo Estado; com 2 ou menos, o vazio fica (super conservador).

Vazios conferidos: 225. Com 0 fontes: 72; 1 fonte: 70; 2 fontes: 45; 3 fontes: 38.

## Corrigidos (3 fontes iguais)

- (Califado Abássida 840–897 em Merv: a chave do ponto já tinha nome; o vazio da varredura fica em outra célula, a achar.)
- Merv, Pérsia de Nader Xá 1736–1748 (hb Safavid Empire; Cliopatria Afsharid Iran; OHM Afsharid Empire).

## Com as 3 fontes dando nome (às vezes Estados diferentes) e ainda não corrigidos: cada caso mora numa chave diferente e exige regra própria

| território | anos | área | hb | Cliopatria | OHM |
|---|---|---|---|---|---|
| Império Samânida | 911–976 | 283 | Samanid Empire | Samanid Empire | Abbasid Caliphate |
| Pérsia (Sultanato Seljúcida do Iraque; a | 1157–1186 | 611 | Ghaznavid Emirate | Khwarezmid Dynasty | Abbasid Caliphate, Seljuk Empire |
| Tribos berberes | 1204–1235 | 406 | Ghana | Sosso Empire | Ghana Empire |
| Povos bantos | 1858–1883 | 243 | Congo | Kingdom of Lunda | Portuguese Angola |
| Capitania-Geral da Guatemala (Espanha) | 1543–1661 | 51 | Viceroyalty of New Spain | Itza Mayans | Viceroyalty of New Spain |
| Califado Abássida | 840–897 | 95 | Abbasid Caliphate | Abbasid Caliphate | Abbasid Caliphate |
| Xerifado de Meca (vassalo mameluco) | 1269–1516 | 22 | Mamluke Sultanate | Mamluk Sultanate | Mamluk Sultanate of Egypt |
| Horda de Ouro | 1271–1293 | 235 | Khanate of the Golden Horde | Mongol Empire | Il-khanate |
| Xerifado de Meca (Império Otomano) | 1517–1743 | 22 | Ottoman Empire | Ottoman Empire | Ottoman Empire |
| Canato de Bukhara | 1600–1631 | 136 | Mughal Empire | Mughal Empire | Mughal Empire |
| Pérsia (injuidas em Fars e Isfahan; muza | 1344–1352 | 469 | Ilkhanate | Sarbadars | Il-khanate |
| Xerifado de Meca | 1099–1268 | 22 | Fatimid Caliphate | Ayyubid Sultanate | Seljuk Empire |
| Pérsia | 1736–1748 | 251 | Safavid Empire | Afsharid Iran | Afsharid Empire |
| Império Mongol | 1231–1258 | 98 | Ghaznavid Emirate | Mongol Empire | Abbasid Caliphate, Mongol Empire |
| Império Qing | 1644–1646 | 846 | Ming Chinese Empire | Qing Dynasty | Qing |
| Ilcanato | 1259–1270 | 198 | Kara Khitai Khaganate | Mongol Empire | Il-khanate |
| Pérsia (muzaffáridas; injuidas em Isfaha | 1353–1356 | 469 | Ilkhanate | Sarbadars | Il-khanate |
| Emirado de Bukhara (protetorado russo) | 1880–1883 | 283 | Bokhara Khanate | Russian Empire | Russian Empire |
| Estepe cazaque e Sibéria ocidental (quip | 1190–1219 | 38 | Cuman Khanates | Kimek-Kipchak confederation | Khwarazmian Empire |
| Império Durrani | 1751–1782 | 33 | Mughal Empire | Khanate of Bukhara | Khanate of Kokand, Qing |
| Império de Oió | 1815–1835 | 49 | Oyo | Oyo Empire | Gold Coast Colony |
| Governações da Guatemala, Honduras e Nic | 1524–1542 | 51 | Viceroyalty of New Spain | Later Mayan City-States | Dzuluinicob |
| Canato de Bukhara | 1709–1735 | 33 | Mughal Empire | Khanate of Bukhara | Dzungar Khanate, Khanate of Kokand |
| Tuaregues | 1903–1912 | 88 | Kanem-Bornu | (French Third Republic), French Africa | Ubangi-Shari-Chad |
| Rússia (guerra civil) | 1918–1919 | 343 | Russian Empire | Russian State | Russian Soviet Federative Socialist Republic |
| Estado Livre do Congo | 1885–1890 | 110 | Congo | Kingdom of Lunda | Portuguese Angola |
| Afeganistão | 1880–1894 | 42 | Russian Empire | Russian Empire | Emirate of Afghanistan |
| Império Durrani | 1815–1822 | 46 | Turan | Emirate of Bukhara | Khanate of Kokand |
| Pérsia | 1736–1746 | 33 | Mughal Empire | Khanate of Bukhara | Dzungar Khanate, Khanate of Kokand |
| Rússia Soviética | 1920–1920 | 343 | USSR, USSR | Republics of the Soviet Union | Russian Soviet Federative Socialist Republic |
| Ilcanato | 1335–1337 | 98 | Ilkhanate | Ilkhanate | Il-khanate |
| Reino Tio (Anziku) | 1880–1880 | 162 | Congo | Kingdom of Lunda | Portuguese Angola |
| Califado Abássida | 870–874 | 32 | Abbasid Caliphate | Saffarid Dynasty | Abbasid Caliphate |
| Balkh (Haji Khan, canato de Maimana) | 1747–1750 | 33 | Mughal Empire | Khanate of Bukhara | Dzungar Khanate, Khanate of Kokand |
| Afeganistão (Primeira Guerra Anglo-Afegã | 1839–1841 | 42 | Turan | Emirate of Bukhara | Emirate of Kabul, Khanate of Kokand |
| Associação Internacional do Congo | 1884–1884 | 110 | Congo | Kingdom of Lunda | Portuguese Angola |
| Afeganistão (Segunda Guerra Anglo-Afegã) | 1878–1879 | 42 | Russian Empire | Russian Empire | Emirate of Afghanistan |
| Canato Zungar e Canato de Yarkent | 1646–1646 | 32 | Mughal Empire | Eastern Moghulistan | Dzungar Khanate, Khanate of Bukhara |

## Maiores vazios com 0 ou 1 fonte (ficam vazios)

| território | anos | área | fontes |
|---|---|---|---|
| Tribos mongóis | 1036–1199 | 14534 | nenhuma |
| Tribos mongóis | 1530–1603 | 14116 | nenhuma |
| Horda de Ouro | 1294–1358 | 12385 | nenhuma |
| Império Mongol | 1231–1270 | 12616 | nenhuma |
| Estepe cazaque e Sibéria ocidental (cãs  | 1402–1427 | 14011 | nenhuma |
| Canato Uzbeque (Abu'l-Khayr) | 1428–1446 | 14017 | nenhuma |
| Horda de Ouro | 1380–1395 | 13598 | nenhuma |
| Tuaregues | 1815–1879 | 3333 | Kaarta |
| Tribos jurchéns | 1501–1615 | 1834 | Ming Chinese Empire |
| Czarado da Rússia | 1604–1618 | 14006 | central Asian khanates |
| Tuaregues | 1658–1711 | 3744 | nenhuma |
| Povos coissãs | 1683–1814 | 848 | nenhuma |
| Czarado da Rússia | 1619–1629 | 9522 | central Asian khanates |
| Horda de Ouro | 1271–1278 | 13079 | nenhuma |
| Senegal (França) | 1712–1808 | 1044 | nenhuma |
| Califado Almóada | 1148–1199 | 1928 | Almoravid dynasty |
| Povos indígenas | 1670–1804 | 706 | nenhuma |
| Tuaregues | 1650–1814 | 577 | nenhuma |
| Estepe cazaque e Sibéria ocidental (quip | 1220–1226 | 13489 | nenhuma |
| Povos bantos | 1530–1699 | 553 | Lunda |
| Tribos mongóis | 1200–1205 | 14989 | nenhuma |
| Ainus | 840–1854 | 84 | Ainus |
| Dinastia Yuan | 1369–1374 | 12589 | nenhuma |
| Horda de Ouro (Grande Desordem) | 1375–1379 | 13598 | nenhuma |
| Reinos mossis | 1816–1833 | 3333 | Kaarta |
| Estepe cazaque e Sibéria ocidental (cãs  | 1396–1399 | 14755 | nenhuma |
| Abissínia | 1300–1365 | 852 | nenhuma |
| Abissínia | 1507–1635 | 398 | Ethiopia |
| Abissínia | 840–1274 | 115 | nenhuma |
| Tuaregues | 1815–1879 | 697 | nenhuma |

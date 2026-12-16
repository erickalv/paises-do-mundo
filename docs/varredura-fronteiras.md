# Varredura automática das fronteiras (16/dez/2026)

Gerada por `tools/varredura.py` sobre `history.json` + frags do `hist_overlay.py` (grade 0,2°, 1477 eras de −3100 a 1945; 1946+ foi conferido antes). Achados agrupados em trechos (mesmo território, mesma área, anos contínuos); `faixa`/`vazio`/`bolsão` só com área ≥ 10 (unidades de célula equatorial, ~490 km² cada).

- **vazio**: terra sem nome (o território é o vizinho que mais faz fronteira).
- **faixa**: pedaço fino do território (some numa abertura 3×3).
- **bolsão**: pedaço solto cercado por outro território.
- **pisca**: A→B→A numa área (renomeações do mesmo Estado já descartadas).
- **salto**: transição com área trocada ≥ mediana + 8 MAD (costuras entre mapas-base e eventos reais; triar com Cliopatria/OHM).

É uma lista para triar, não de erros confirmados: vazios no Saara/Sibéria e povos genéricos são conhecidos e propositais.

## Territórios políticos com mais alertas (ordem da revisão por território)

| território | vazio | faixa | bolsão | pisca | período |
|---|---|---|---|---|---|
| Tuaregues | 16 | 1 | 0 | 0 | 1492–1912 |
| Abissínia | 11 | 0 | 0 | 0 | 840–1884 |
| Pérsia | 5 | 4 | 0 | 1 | 1081–1912 |
| Império Romano do Ocidente | 0 | 0 | 0 | 7 | 394–394 |
| Estepe cazaque e Sibéria ocidental (quipchaques e povos locais) | 7 | 0 | 0 | 0 | 977–1226 |
| Sultanato Funje | 7 | 0 | 0 | 0 | 1504–1814 |
| Reinos mossis | 5 | 2 | 0 | 0 | 1492–1884 |
| Associação Internacional do Congo | 6 | 0 | 0 | 0 | 1884–1884 |
| Horda de Ouro | 6 | 0 | 0 | 0 | 1271–1395 |
| Império Bizantino | 0 | 4 | 0 | 3 | 500–1203 |
| Canato de Bukhara | 4 | 0 | 1 | 1 | 1530–1751 |
| Czarado da Rússia | 5 | 0 | 0 | 0 | 1604–1648 |
| Império Durrani | 4 | 0 | 0 | 0 | 1751–1822 |
| Império de Oió | 4 | 0 | 0 | 0 | 1600–1835 |
| T'atsaot'ine | 4 | 0 | 0 | 0 | -3100–1669 |
| Canadá | 3 | 1 | 0 | 0 | 1867–1945 |
| Ilcanato | 3 | 1 | 0 | 0 | 1256–1343 |
| Império Mongol | 2 | 2 | 0 | 0 | 1227–1293 |
| Império Qing | 2 | 0 | 0 | 1 | 1636–1652 |
| Monarquia de Habsburgo | 0 | 0 | 0 | 3 | 1741–1792 |
| Califado Abássida | 3 | 0 | 0 | 0 | 840–910 |
| Califado de Sokoto | 3 | 0 | 0 | 0 | 1836–1883 |
| Estado Livre do Congo | 3 | 0 | 0 | 0 | 1885–1890 |
| Império Songai | 3 | 0 | 0 | 0 | 1492–1591 |
| Império do Mali | 3 | 0 | 0 | 0 | 1279–1563 |
| Terra de Rupert (Cia. da Baía de Hudson) | 3 | 0 | 0 | 0 | 1670–1869 |
| Império Romano do Oriente | 0 | 1 | 0 | 2 | 364–499 |
| Império Timúrida (Timur) | 2 | 1 | 0 | 0 | 1385–1404 |
| Índias Orientais Holandesas | 0 | 4 | 0 | 0 | 1619–1945 |
| Índias Orientais Holandesas (ocupação britânica) | 0 | 4 | 0 | 0 | 1811–1815 |
| Índias Orientais Holandesas (ocupação japonesa) | 0 | 4 | 0 | 0 | 1942–1944 |
| Reino Lozi (Barotselândia) | 2 | 0 | 1 | 0 | 1783–1884 |
| Cusabo | 1 | 2 | 0 | 0 | -3100–1606 |
| Rússia Soviética | 1 | 2 | 0 | 0 | 1920–1921 |
| Império Russo | 0 | 0 | 3 | 1 | 1801–1852 |
| Austrália | 0 | 3 | 0 | 0 | 1901–1945 |
| Ducado da Pomerânia | 0 | 3 | 0 | 0 | 1131–1626 |
| Dinastia Jin Oriental | 0 | 0 | 0 | 2 | 403–403 |
| Finlândia | 0 | 0 | 0 | 2 | 1940–1940 |
| Império Austríaco | 0 | 0 | 0 | 2 | 1848–1848 |
| Iraque (Sultanato Jalayirida) | 0 | 0 | 0 | 2 | 1358–1393 |
| Reino da Itália | 0 | 0 | 0 | 2 | 1917–1943 |
| República das Duas Nações | 0 | 0 | 0 | 2 | 1655–1655 |
| Axanti (protetorado britânico) | 2 | 0 | 0 | 0 | 1896–1900 |
| Canato Uzbeque (Abu'l-Khayr) | 2 | 0 | 0 | 0 | 1428–1467 |
| Canato de Chagatai | 2 | 0 | 0 | 0 | 1220–1278 |
| Dinastia Jin (jurchéns) | 2 | 0 | 0 | 0 | 1126–1214 |
| Estepe cazaque e Sibéria ocidental (cãs chinguisidas rivais) | 2 | 0 | 0 | 0 | 1396–1427 |
| Etiópia (reinos pré-axumitas) | 2 | 0 | 0 | 0 | -980–0 |
| Eyaq | 2 | 0 | 0 | 0 | -3100–1804 |
| Império Corásmio | 2 | 0 | 0 | 0 | 1187–1219 |
| Império Mongol (regência de Tolui) | 2 | 0 | 0 | 0 | 1227–1228 |
| Império Mongol (Ögedei Khan) | 2 | 0 | 0 | 0 | 1229–1230 |
| Império Seljúcida | 2 | 0 | 0 | 0 | 1037–1156 |
| Império Timúrida | 2 | 0 | 0 | 0 | 1385–1506 |
| Moçambique (Portugal) | 2 | 0 | 0 | 0 | 1530–1879 |
| Pequenos reinos hindus e budistas | 2 | 0 | 0 | 0 | 400–1491 |
| Reino de Axum | 2 | 0 | 0 | 0 | 1–839 |
| Reino do Daomé | 2 | 0 | 0 | 0 | 1783–1814 |
| Rios do Petróleo, Lagos e Cia. do Níger (britânicos) | 2 | 0 | 0 | 0 | 1884–1892 |

## Camadas de povos/genéricos (bolsões esperados)

| unidade | vazio | faixa | período |
|---|---|---|---|
| Agricultores de cereais da África Ocidental | 13 | 1 | -3100–1894 |
| Povos bantos | 13 | 0 | 1492–1890 |
| Povos indígenas | 3 | 12 | -3100–1863 |
| Tribos mongóis | 7 | 1 | 500–1603 |
| Povos aborígenes | 0 | 11 | -3100–1868 |
| Povos coissãs | 5 | 0 | 1492–1837 |
| Povos da Sibéria oriental | 4 | 0 | -3100–499 |
| Povos papuas | 4 | 0 | -3100–1883 |
| Andes (Reino de Cusco e outros povos) | 0 | 3 | 1200–1437 |
| Andes (povos indígenas) | 0 | 3 | -3100–1199 |
| Etiópia (povos locais) | 2 | 0 | -3100–-981 |
| Tribos berberes | 2 | 0 | -3100–1235 |
| América Central (estados maias e outros povos indígenas) | 1 | 0 | -750–1523 |
| América Central (povos indígenas) | 1 | 0 | -3100–-751 |
| Bornéu (povos locais) | 1 | 0 | -3100–399 |
| Caçadores-coletores da floresta subártica | 1 | 0 | -3100–1669 |
| Hejaz (povos locais) | 1 | 0 | -3100–-1001 |
| Manchúria (povos locais) | 1 | 0 | -3100–-1001 |
| Sacalina (povos locais) | 1 | 0 | -3100–839 |
| Tribos jurchéns | 1 | 0 | 1501–1615 |
| Canaã costeira (povos locais) | 0 | 1 | -3100–-3001 |
| Celebes (povos locais) | 0 | 1 | -3100–0 |
| Circássia (povos locais) | 0 | 1 | -3100–-1001 |
| Pequenas Ilhas da Sonda (povos locais) | 0 | 1 | -3100–0 |
| Ponto (povos locais) | 0 | 1 | -3100–-701 |

## Maiores saltos entre eras

| anos | área trocada |
|---|---|
| 1919→1920 | 73911 |
| -3101→-3100 | 57798 |
| -1001→-1000 | 48818 |
| 1917→1918 | 47128 |
| 1916→1917 | 45163 |
| 1921→1922 | 44270 |
| 499→500 | 39033 |
| 1944→1945 | 38732 |
| 1720→1721 | 34031 |
| 1814→1815 | 28820 |
| 839→840 | 27549 |
| 1820→1821 | 25304 |
| -300→-299 | 24366 |
| 1821→1822 | 24132 |
| 1911→1912 | 24123 |
| 299→300 | 21958 |
| 349→350 | 20269 |
| 1807→1808 | 20043 |
| 1888→1889 | 18802 |
| 283→284 | 18577 |

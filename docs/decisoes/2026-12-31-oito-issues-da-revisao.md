# 2026-12-31: oito issues da revisão (61, 60, 77, 70, 64, 56, 46, 45), de 1000 em diante
**Pedido:** resolver só estas oito issues. A parada no ano 1000 continua: nada anterior a 1000 foi mudado, e o que as issues 46 e 45 têm de antes de 1000 fica nelas para quando a revisão voltar.

**Regra das divergências:** procurar mais dados; se as fontes continuarem em desacordo, fica a opção mais conservadora, com o motivo aqui.

**Programas:** governo e nomes em `tools/leaders/emendas.py` (regras em `kinds.py` e `hist-modern.mjs`). Contornos nas tabelas `povos_indonesia.py` (70), `povos_colonias.py` (64) e `povos_sobras.py` (46 e 45), desenhadas por `povos1000.py`. Todas as linhas novas são aproximadas (linha solta).

## 61, 60 e 77: governo
- **61, Áustria:** a ocupação aliada vai de 1946 a 1954. O Tratado de Estado entrou em vigor em 27/jul/1955 e as últimas tropas saíram em outubro; o mapa mostra 31 de dezembro. Em 1955 aparece "Áustria", com o presidente Theodor Körner e o chanceler Julius Raab.
- **60, parênteses:** a forma de governo vinha do texto entre parênteses ("Vêneto (Reino da Itália)" aparecia como reino). Agora são "Parte do Reino da Itália", "Território dividido" etc. Onde o parêntese é o próprio Estado, como em "Java (Reino de Medang)", a forma estava certa.
- **77, Tibete:** reinos e chefias locais até 1246; governo religioso (Sakya) de 1247 a 1353; reino (Phagmodrupa, Rinpungpa, Tsangpa) de 1354 a 1641; teocracia dos dalai-lamas só desde 1642.

## 70: ilhas da Indonésia (44 regiões)
As ilhas menores apareciam como "Índias Orientais Holandesas" ou com o nome da ilha grande desde o século XVII. Agora têm o nome dos seus povos ou reinos até a data do controle holandês: Savu 1755, Roti 1661, Sudoeste (Wetar, Kisar, Leti) 1871, Aru e Kei 1881, Batu 1899, Mentawai 1903, Solor, Adonara, Lembata, Alor, Pantar e Babar 1909, Tanimbar 1911. Sangihe e Talaud até 1676, Selayar com Gowa de 1605 a 1666, Bawean e Kangean com os Estados de Java desde 1293.
- **Aproximado:** as datas de Aru, Kei e Mentawai são as do primeiro posto permanente, não de um tratado.
- **Fica como estava:** Ambon e Lease (holandesas desde 1605 está certo).

## 64: Treze Colônias e Detroit (20 regiões, 1650–1762)
O interior e o norte já apareciam ingleses um século antes de haver colonos. Agora: Piemonte da Virgínia dos monacans, manahoacs e saponis até 1731; interior das Carolinas dos seus povos (tuscaroras, catawbas, yamasees e outros até 1714; depois, catawbas e vizinhos), com o recuo de cada década; Geórgia dos creeks fora do litoral; Pensilvânia dos lenapes até o Walking Purchase (1737); Maine e norte da Nova Inglaterra dos abenakis até a década de 1750; norte de Saratoga dos haudenosaunee. Detroit só é francesa de 1701 em diante.
Fontes: F. J. Turner, *The Frontier in American History*, cap. 3; NCpedia, "Settlement of the Piedmont, 1730-1775"; penobscotbayhistory.org; artigos da Wikipedia sobre as guerras tuscarora e yamasee, os povos e os fortes citados.
A borda da ocupação avança em degraus de cerca de vinte anos: é uma aproximação do povoamento, não um limite legal.

## 56: Anatólia (sem mudança)
O mapa novo já estava certo. Parte otomana da Anatólia, em % (mapa / Cliopatria / OpenHistoricalMap): 1344: 7,5 / 17 / 4,5; 1362: 13,4 / 17,1 / 4,7; 1389: 18 / 20,3 / 4,7; 1396: 31 / 20,3 / 4,7; 1400: 45,2 / 20,3 / 4,7; 1402: 22,1 / 16,2 / 4,7. A Cliopatria e o OHM têm um contorno só para décadas; o salto do mapa em 1398–1400 é a anexação de Karaman e das terras do cádi Burhan al-Din por Bajazeto I, desfeita por Tamerlão em 1402.

## 46: bordas em que duas fontes concordam e o mapa não
Medida de 10 em 10 anos, de 1000 a 1945, com a Cliopatria, o OpenHistoricalMap e o historical-basemaps: pontos em que duas fontes põem a mesma borda e a do mapa está a mais de 0,6°. O mapa antigo tinha 23.351; o novo, 11.542. As 135 maiores diferenças foram lidas e 24 vistas em imagem. A maioria é escolha já registrada: povos indígenas no lugar de territórios só reivindicados, Kham e Kokonor, estepe cazaque. Eram erros e foram corrigidos:
| Lugar | Estava | Fica |
|---|---|---|
| Baixa Núbia | Egito até a fronteira de hoje (22° N) | Makúria no vale até Assuã até 1274; bejas a leste até 1263; o litoral de Aydhab segue egípcio |
| Bacia do Pechora | Sibéria a leste de 60° E desde 1478 | Moscou até a serra dos Urais, 1478–1594, como já era com Novgorod |
| Maynas e Jaén | Peru | Nova Granada em 1718–1723 e 1739–1801 (Real Audiência de Quito); Peru desde a real cédula de 1802 |

## 45: vazios, bolsões, piscadas e saltos
| Lugar | Estava | Fica |
|---|---|---|
| Colônia do Rio Swan, 1829–1831 | todo o oeste da Austrália | só Perth e arredores; o resto dos povos aborígenes, como já era em 1832 |
| Bashkíria, 1220 | por um ano ia do Volga ao Aral | o contorno de 1219; o resto, cumanos |
| Kumamoto, 1000–1332 | um pedaço com o nome de Goryeo (Coreia) | Japão |
| Terra do Fogo e canais, 1541–1842 | Chile | povos fueguinos, chonos e kawésqares, até o Forte Bulnes (1843) |
| Ngami (Botsuana), 1000–1794 | reinos tsuanas | povos coissãs; os batauanas chegam por volta de 1795 |
| Norte da Groenlândia, 1000–1379 | beirada com as colônias nórdicas | cultura Dorset, depois inuítes |
| Costas habitadas sem nome nenhum | vazio | o povo do lugar: tlingits e haidas, costa noroeste, aleutas, alutiiqs, yupiks, inupiat, noroeste da Califórnia, mojaves, Califórnia, pueblos, karankawas, litoral do Golfo, mi'kmaq, Bahamas, inuítes, tchuktchis, itelmenes, ainus, papuas e outros |
| Alasca e noroeste da América, 1000–1783 | "Eyaq" do mapa de base descia até Ketchikan | tlingits e haidas no litoral, atabascanos no interior, eyaq só junto ao rio Copper; costa noroeste até as montanhas (até 1804) |
| Flórida, até a chegada espanhola | beirada com outro nome | calusas no sul, timucuas no norte |

Continuam sem nome, por não haver habitantes conhecidos ou por serem ilhotas: Malvinas (até haver colônia), Kerguelen, Geórgia do Sul, Reunião, Jan Mayen e ilhas do alto Ártico.

## Fontes em desacordo: fica como estava
- **Núbia depois de 1274:** os mamelucos intervêm em Dongola desde 1276 e as fontes põem a borda em lugares diferentes. O deserto a oeste do Nilo, ao sul de 24° N, também fica.
- **Paraguai e Chaco; Horda de Ouro e nogais; Índia em 1810; Kham:** cada fonte tem um contorno, e o do mapa está entre elas.

## O que foi conferido e o que não foi
- **De perto:** imagens da Indonésia (1700), colônias (1660, 1700, 1725, 1758), costa oeste da América do Norte (1600), Austrália (1830), Núbia (1100), Urais (1500), Maynas (1750), Patagônia (1600), Alasca e noroeste (1600), litoral leste da América do Norte, Kamchatka, Ártico, Papua, África Ocidental e Caribe (1400); história do nome, ano a ano, em 19 lugares.
- **Por amostra:** comparação de todos os nomes antes e depois em 19 anos: só mudou o previsto.
- **Não conferido:** a tela do celular; e, na issue 46, as diferenças menores que as 135 maiores.

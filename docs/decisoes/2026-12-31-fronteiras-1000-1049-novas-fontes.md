# 2026-12-31: fronteiras de 1000 a 1049 sem fonte da época (Sibéria, Oceania, interior das Américas, África ao sul do Saara)
**Pedido:** procurar fontes novas para as regiões que os blocos 1000–1024 e 1025–1049 deixaram como "não conferido"; onde não houver, a fronteira segue aproximada (linha solta), com o motivo registrado.

**Como foi feito:** o nome mostrado pelo app em cerca de 85 sítios arqueológicos e cidades foi comparado, em 14 anos de 1000 a 1600, com os artigos da Wikipedia em inglês, espanhol e alemão, a Cliopatria e o historical-basemaps ("hb"). Não há mapa feito na época para nenhuma destas regiões: as fontes novas são de arqueologia. Os contornos seguem a área descrita nos artigos ou o traçado de uma dessas duas bases, sempre em linha solta. O erro mais comum era o nome de um povo dos séculos XVI a XIX já em 1000. As regiões e os textos estão em `tools/formato2/povos1000_dados.py`; o programa é `povos1000.py`, seguido de `povos1000_rotulos.py`.

A correção vai além de 1049 até a data documentada, para não criar um salto em 1050.

## Corrigido, com fonte
| Lugar | Estava | Fica | Fonte e motivo |
|---|---|---|---|
| Chaco, Mesa Verde e alto Rio Grande | navajos, hopis, zunis, tano, pewa | Povos pueblos ancestrais, 1000–1299 | Ancestral Puebloans; Cliopatria (Chaco 850–1151, Aztec até 1304). Os povos de língua atabasca só chegam entre os séculos XI e XVI |
| Sul do Novo México, norte de Chihuahua | chiricahuas, mescaleros, apaches | Cultura mogollon, 1000–1449 | Mogollon culture; Paquimé |
| Gila e Salt | pimas e papagos | Cultura hohokam, 1000–1449 | Hohokam |
| Utah | utes, shoshones, paiutes | Cultura fremont, 1000–1300 | Fremont culture (1 a 1301) |
| Chihuahua e Sonora | apaches | Tarahumaras, conchos e outros povos, 1000–1524 | nome que o mapa já usava desde 1525 |
| Pecos e sul do Texas | mescaleros, lipans | caçadores-coletores, 1000–1499 | hb ("Desert hunter-gatherers"); apaches só desde 1500 |
| Texas central | comanches | o mesmo nome das planícies do sul, 1000–1705 | Comanche: separam-se dos shoshones por volta de 1700, primeira notícia em 1706. O mapa já usava 1706 ao lado |
| Grandes Planícies | crows, lakotas, cheyennes, arapahos, assiniboines, kiowas | Povos caçadores de bisão, 1000–1499 (até 1529 para quem o hb só mostra em 1530) | hb de 900 a 1500 ("Plain bison hunters") |
| Baixo Missouri | omahas, poncas, kansas, osages | Povos das aldeias do baixo Missouri, 1000–1599 | Omaha people e Dhegihan migration: perto do Ohio por volta de 1600, no Missouri no fim do século XVII; Plains Village period |
| Ilha de Baffin | inuítes | Cultura Dorset, 1000–1199; Dorset e inuítes, 1200–1299 | Dorset culture, Thule people; hb mostra Dorset até 1279. A Groenlândia segue as mesmas datas |
| Labrador | beotucos | innus e Dorset até 1299; innus e inuítes até 1501 | Beothuk (só na ilha da Terra Nova); hb mostra os innus |
| Piura e Tumbes | Reino Chimú | Tallanes, 1000–1374 | es.wikipedia "Tallán": sob os chimus desde cerca de 1375 |
| Lambayeque | Reino Chimú | Cultura sicán, 1000–1374 | Sican culture; conquista por volta de 1375 |
| Chao a Huarmey | Reino Chimú | Cultura casma, 1000–1199; de Casma a Huarmey até 1374 | Penn Museum, "Life on the Frontier in Ancient Peru": a expansão começa depois de 1200, em duas ondas |
| Huaura a Chillón | Reino Chimú | Cultura chancay, 1000–1399 | Chancay culture: tomada em parte pelos chimus no começo do século XV |
| Serra de Cajamarca | Chimú | Cultura cajamarca, 1000–1437 | es.wikipedia "Cultura Cajamarca" |
| Ayacucho | chancas | Wari, 1000–1099 | Wari culture (fim por volta de 1100); hb mostra Huari até 1200 |
| Marajó | "Caçadores-coletores do Caribe" | Cultura marajoara, 1000–1199; aruãs, 1200–1615 | Marajoara culture (fases marajoara 400–1200 e aruã) |
| Serra Nevada de Santa Marta | koguis | Taironas, 1000–1537 | Tairona (os koguis são descendentes) |
| Médio Senegal | sem nome próprio | Reino de Tekrur, 1000–1285; muçulmano desde 1035 | Takrur; contorno da Cliopatria |
| Gana | 45 mil km², "já em declínio" | cerca do dobro; com Audagoste até 1053 | Ghana Empire; só a área em que Cliopatria e hb concordam, sem a parte que o mapa dá a Kaniaga. O declínio só aparece no texto desde 1077 |
| Tuva e leste dos Saianos | "Povos da Sibéria" | Quirguizes do Ienissei, 1000–1206 | Yenisei Kyrgyz; Cliopatria 850–1205 |
| Alto Volta, Zinder | reinos mossis, "chefias sob Bornu" | povos do alto Volta até 1049; chefias hauçás até 1379 | Mossi Kingdoms (Oubri, por volta de 1050); Bornu só a oeste do lago Chade desde o fim do século XIV |
| Tonga | Tonga | Império Tuʻi Tonga, 1000–1499 | Tuʻi Tonga Empire (desde cerca de 950, auge 1200–1500); hb |
| Havaí e Taiti | "chefias rivais" | época do povoamento até 1218 e até 1149 | a data da chegada dos polinésios é discutida |
| Fiji, Novas Hébridas, Nova Caledônia, Ilhas Salomão | sem nome | chefias e povos locais, até o primeiro nome que o mapa já tinha | habitadas desde a cultura Lapita, cerca de 1200–900 a.C. O hb põe Fiji no império de Tonga em 1000, mas o artigo não sustenta isso, e ficou de fora |

**Só o nome:** "iacutos" sai dos povos da Sibéria até 1206 (chegam ao Lena no século XIII); "buriates" da Transbaikália até 1206; "daurs, solons e nanais" do Amur até 1232 (mohes e jurchéns); bembas até 1699; saarauis até 1399 (sanhajas).

**Descrições:** 27 fichas traziam em 1000 frases de séculos depois ("linha do tratado de Greenville", "governo egípcio ou mahdista", "dependente da Companhia Holandesa", o imame Sharaf ad-Din do século XVI). Agora só aparecem desde a data de que falam.

## Segue aproximado, e por quê
- **Taiga da Sibéria, Kamchatka, Chukotka e baixo Amur:** as duas bases só têm áreas genéricas ("Paleo-Siberian hunter-gatherers"); a primeira notícia escrita é russa, dos séculos XVI e XVII.
- **Austrália e Nova Guiné:** sem fonte antes do século XIX; as áreas de povos são as registradas depois do contato.
- **Amazônia, Brasil central, Chaco, Pampa e Patagônia:** as áreas são dos povos registrados desde 1500; a arqueologia dá culturas e sítios, não limites.
- **Florestas do leste, Subártico, Planalto, Grande Bacia do oeste e Califórnia na América do Norte:** as áreas são das primeiras notícias europeias. Também os navajos e apaches de 1300 a 1499: a data da chegada vai do século XI ao XVI.
- **Povos patayan** (baixo Colorado): os yumas, yavapais e walapais de lá são descendentes deles; o nome ficou.
- **África central, oriental e do sul:** áreas genéricas de povos bantos e coissãs nas duas bases; a expansão banta não tem limites traçados por século. **Nri** (Igbo-Ukwu) não entrou: datas contraditórias e nenhum contorno.
- **Tiwanaku:** o centro foi abandonado por volta de 1000; ficou "Aymara".
- **Ilhas do alto Ártico, Rapa Nui e Micronésia:** sem nome, porque não achamos quem vivia lá em 1000 com data segura.

**Divergência que fica:** de 1500 a 1700 os lakotas, cheyennes, arapahos e kiowas continuam onde o hb os põe, embora a Wikipedia date a chegada deles às planícies de 1680 a 1800. Vale a regra de preferir o hb.

**Pendente do Erick?** Não.

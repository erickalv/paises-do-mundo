# Pendências da grande revisão (24/dez/2026)

Notas para quem retomar os blocos de 1100 para trás. O ponto exato da parada está em `historia-retomada-24dez.md`, na memória do projeto.

## A fazer antes do bloco 1100–1124
- Issue 78: Finlândia, Lapônia e Finnmark cedo demais nos reinos da Suécia e da Noruega.

## A conferir em cada bloco (nomes que só nascem depois)
Minsk e Vitebsk 1101 · Aragão 1137 · Kutch 1147 · Mithila 1097 · Sena 1070 · Sind Soomra 1026 · Sistão 1029 · Mayapan 1007 · Xoa 896 · Solanki 940 · Paramara 948 · Hoysala 950 · Kilwa 957 · Bali 914 · Sunda 932 · Bar 1033 · Saboia 1003 · Armagnac 960 · Hainaut 880 · Montbéliard 1042 · Zagwe 1137 · Danismêndidas, Saltúquidas, Shah-Armens e Rum 1071–1077 · Kerman 1041 · Áden 1083 · Pisa 1000 · comunas italianas antes de c. 1100 · Vidin · Baghelas · Meca antes de 967 · Vaud antes de 1033 · estepe da Valáquia e da Moldávia · Sorben · Indragiri · Jaintia · Reino Pondo · chahamanas sob os Pratiharas até c. 944 · "Oirates" no Altai · Nijni e mordovianos antes de 1221 · "Carlucos (vassalos dos Kara Khitai)" antes de 1130 (Yining 1075) · "Principado de Koknese" antes de 1180.
- Testes da Silésia nos arquivos cid67, cid71, cid73 e cid74.
- Os nomes antes do bloco b75 usam "Reino da Germânia" e "Frância Oriental"; `ducados.py` só vale desde 919.
- Conferir Dubrovnik com `tempos.py` em todo bloco. Nekor não é desenhado em 840–1019.
- Nomes de Montenegro, Kosovo e Macedônia em b66 a b75.

## Não regenerar
As zonas de b57 a b79 têm edição à mão (por exemplo `LES_['sm']=LES_['kv']` em b69 a b76). Não rodar `fazzonas.py` por cima.

## Por bloco
- b69: Benevento papal desde 1077; al-Hasa dos uyúnidas 1077–1078.
- b72: Trípoli "1000 zi_" (opcional).
- b76: falta no geraponto "Linfen;Yuncheng", 900, Hezhong do clã Wang.
- b65 a b75: Chandela próprio; b76 a b79: sob os Gurjara-Pratihara.
- b62: falta `notas.txt`.

## Religião sem decisão (relig.txt)
Canato Cázaro, Bósnia (senhores locais), Banato da Bósnia, Arbanon e senhores albaneses, vassalos dos Kara Khitai, Bargauatas, Sanaa, Estados rebeldes chineses do século XIV, Xia, Liao Oriental, Xingliao, Ganga Ocidental, Singapura, Chagatai, Ögedei, Grande Sul, chefes ghúridas, Koknese, Jersika, Cefalônia, jarls de Lade.

## Dúvidas em anos já publicados
Esmirna, Quios, Khuzistão 1335–1349, Kyustendil, Mônaco 1331–1357, Kashira e Kaluga, Patani, Guastalla sob Cremona até 1307, Cincinnati, Colônia do Sacramento (1716 ou 1718), Eastmain e Fort Severn, Barysaw 1661–1662, cidades de Spiš, Matamba e Cassanje (faltam), Hospitalários em Salona 1404–1410, Split e Klis 1526–1536, Bône, Kórykos, Batumi 1547, Merv 1525–1599, Kotor 1941–1943, Inverness 1450–1474, Shkrel 1470, Kalinjar 1202–1205, Ajmer 1200, "Estados Unidos" em ilhas do Texas e da Califórnia 1841–1844.
- Nomes duplicados: Iroqueses e Haudenosaunee, Potawatomi(s), Povos do Amur, Ordem Teutônica, Schwarzburg, Reuss, Arborea, Plantageneta e Angevino.

## Ideias para funda.txt (nome antes da fundação)
Wendat até 1399, Garhwal até 887, Junagadh até 874, Djenné até c. 1279, hauçás até c. 998, Jaintia até 1499, Indragiri até 1297, povoamento do Havaí e do Taiti, Fante, Reino Pondo.

## Artigos que não existem na Wikipedia em inglês com este título
Owain ap Hywel (Deheubarth) · Ademar of Capua/Salerno · Markward of Eppenstein · Vijayapala (Pratihara) · Jata Choda Bhima · Li Jipeng · Alptakin · Hamdanid Emirate of Mosul · Hubert Margrave of Tuscany (usar March of Tuscany) · Trilochanapala/Anandapala (usar Hindu Shahis) · Mazyadids (usar Banu Mazyad) · Kulin Ban of Bosnia (usar Ban Kulin) · Medang Kingdom (usar Mataram) · Khyen dynasty (usar Khen) · Tahirid Emirate (usar Tahirid dynasty) · Mufarraj ibn Sallam (usar Emirate of Bari) · Musa ibn Abi al-Afiya (usar Miknasa) · emires aglábidas por nome (usar Aghlabid dynasty) · Yahya ibn Idris (usar Idrisid dynasty) · Zaydi dynasties of Tabaristan (usar Alid dynasties of northern Iran) · Siconulf Prince of Salerno (usar Siconulf of Salerno).
Passar todo título novo por `wp.py`: ele imprime AUSENTE.

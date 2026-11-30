# Comparação do modo História com outras fontes

Feita em 30/11/2026, sobre o `history.json` do commit `53f7ba1`. Nenhum dado foi alterado.

## Como foi feito

- **Atlas do norway-charts** ("World map through the ages"): usa o [historical-basemaps](https://github.com/aourednik/historical-basemaps) puro, 53 mapas, sem líderes nem população. É a mesma base que o nosso mapa usa antes de 1946, então a maioria das diferenças são correções que nós já fizemos.
- **Cliopatria** ([Seshat](https://github.com/Seshat-Global-History-Databank/cliopatria), 3400 a.C.–2024): base independente, feita a partir de outras fontes, com página da Wikipedia e Wikidata para cada Estado. É mais grossa (junta impérios inteiros), mas serve para desempatar.
- Método: uma grade de pontos a cada 0,5° no globo. Para cada ponto e ano, comparei a unidade deles com a nossa (a mesma busca que o app faz ao tocar). Anos do atlas: 900, 1000, 1100, 1200, 1279, 1300, 1400, 1492, 1500, 1530, 1600, 1650, 1700, 1715, 1783, 1800, 1815, 1878, 1880, 1900, 1914, 1920, 1930, 1938 e 1945. Anos da Cliopatria: 900, 1000 … 1700 (de 100 em 100), 1750, 1800, 1850, 1900, 1920 e 1938.
- Depois, para cada lugar com diferença, olhei em que anos o nosso dado fica assim.
- **Não comparado:** 1946–2026 (o atlas e a Cliopatria são muito grossos nesse período, e a CShapes 2.0 está num site que a rede da sessão bloqueia), e líderes (nenhuma das duas bases tem líderes).

## O que nós temos errado

Itens marcados *Corrigido em 30/11* já foram mudados no app (tools/hist-fixes.mjs). O que falta está em [pendencias-comparacao.md](pendencias-comparacao.md).

Legenda da fonte: **W** = conferido na Wikipedia; **A** = o atlas discorda; **C** = a Cliopatria discorda. As coordenadas (long., lat.) servem para achar o lugar no globo.

### Graves (área grande, muitos anos)

1. **Leste da Ucrânia como Rússia desde 850.** Kharkiv, Poltava, Dnipro, Donetsk e Luhansk (ex.: 33,49; 36,50; 35,48,5; 37,8,48) aparecem como "Rostov-Suzdal (Rus de Kiev)" (882–1156), "Grão-Principado de Vladimir" (1157–1262), "Principado/Grão-Principado de Moscou" (1263–1546) e "Czarado da Rússia" (1547–1720). É a chave "Russian Empire" do mapa de 1900, que inclui essa parte da Ucrânia.
   Na realidade, era estepe dos cázaros, pechenegues e cumanos, depois da Horda de Ouro, da Lituânia (Poltava 1362–1569), da Polônia (1569–1648) e do Hetmanato Cossaco, e os Campos Selvagens no sudeste. Fonte: **A** (Campos Selvagens/Crimeia em 1492 e 1600), **C** (Lituânia em 34,49 em 1400; Galícia-Volínia em 1200). Kyiv está certa. *Corrigido em 30/11 (e o Hetmanato da margem esquerda agora vai até 1764, sob suserania russa).*
2. **Império Inca na Patagônia, nos Pampas, no Uruguai e no Chaco, de 1438 a 1532** (ex.: −65,−38; −70,−48; −57,−32; −62,−24). De 1533 a 1600 a mesma área vira "Nova Castela" e depois "Vice-Reino do Peru". O Inca só chegou ao norte da Argentina e ao centro do Chile, e nunca passou do rio Bío-Bío. **W** ([Inca](https://en.wikipedia.org/wiki/Inca): "extended into corners of what are today the north of Argentina"; [Incas in Central Chile](https://en.wikipedia.org/wiki/Incas_in_Central_Chile): "never crossed Bío Bío River"), **A**. Para 1533–1600 o Peru tinha só reivindicação nominal; pela regra do governo de fato, a área deveria ficar com os povos indígenas.
3. **Alxa (oeste da Mongólia Interior) como Liao e Jin no tempo da Xia Ocidental.** O ponto 105,5,39 que usei como "Yinchuan" fica, na verdade, no Alxa. Yinchuan (106,3,38,5) já estava certa (Xia Ocidental). O Alxa aparecia como "Dinastia Liao" de 1028 a 1121 e como "Dinastia Jin" de 1125 a 1214. Ali fica Khara-Khoto, cidade tangute construída em 1032 e tomada por Gêngis Khan em 1226. **W** ([Khara-Khoto](https://en.wikipedia.org/wiki/Khara-Khoto), [Western Xia](https://en.wikipedia.org/wiki/Western_Xia)), **A**, **C**. *Corrigido em 30/11.*
4. **Congo Francês no Chade de 1880 a 1909** (Kanem-Bornu, Wadai; ex.: 16,15 e 22,16). A França só chegou ao Chade nos anos 1890: Bornu caiu em 1900–1902, Abéché (Wadai) em 1909, e o Wadai inteiro em 1912. Antes disso eram o Wadai, o Kanem-Bornu e o domínio de Rabih. **W** ([Rabih War](https://en.wikipedia.org/wiki/Rabih_War), [Wadai War](https://en.wikipedia.org/wiki/Wadai_War)), **A**.
5. **Baluchistão (Kalat) como Mogol, depois Companhia Britânica e Índia Britânica.** Em 65,28 está "Império Mogol" de 1779 a 1802, "Companhia Britânica das Índias Orientais" de 1803 a 1857 e "Índia Britânica" de 1858 a 1876. Em 66,28 está "Sultanato de Délhi" de 1206 a 1525 e "Império Mogol" de 1555 a 1750. O Canato de Kalat era vassalo dos Durrani desde 1748, ficou quase independente em 1818 e só entrou em aliança subsidiária com a Índia Britânica em 1876. O Sultanato de Délhi nunca governou Kalat. **W** ([Khanate of Kalat](https://en.wikipedia.org/wiki/Khanate_of_Kalat): "Since 1748, Kalat was a vassal state of Durrani Empire"), **A**, **C** (1300, 1500, 1800). *Corrigido em 30/11 (unidade nova do Baluchistão, 849–1912).*
6. **Ladakh como Império Qing de 1740 a 1840** (79,34). Ladakh era um reino independente (dinastia Namgyal) até a invasão dogra de 1834–1835 e o fim da dinastia em 1842. **W** ([Namgyal dynasty of Ladakh](https://en.wikipedia.org/wiki/Namgyal_dynasty_of_Ladakh), [Dogra invasion of Ladakh](https://en.wikipedia.org/wiki/Dogra_invasion_of_Ladakh)), **A**. *Corrigido em 30/11: o problema era maior, porque Leh aparecia como Caxemira, Mogol, Durrani e Sikh desde 1400. Agora é Maryul (930–1459) e Namgyal (1460–1834).*

### Médios

7. **Anjou, Maine, Touraine e Poitou como "Reino da França" de 1154 a 1204/1224** (ex.: −0,5,47,5; 0,46). A Guiena está certa (Inglaterra). De fato, essas terras eram dos Plantagenetas: Anjou até 1204 e Poitou até 1224. **A** (Império Angevino em 1200), **C** (Inglaterra em 1200). Wikipedia não lida.
8. **"Império Mogol" no Rajastão de 1760 a 1802** (74,26), e também em Kumaon/Garhwal (79,30) e no Baluchistão (67,30) de 1740 a 1800. Depois de 1739 o Império Mogol era praticamente só Délhi. O Rajastão ficou com os reinos rajputes e os maratas (Ajmer com Scindia), e Kumaon e Garhwal eram reinos próprios até a conquista gurkha (1790/1804). **A**, **C** (1800). *Corrigido em 30/11: Rajastão "tributários dos maratas" de 1752 a 1817 (Ajmer Subah); Kumaon e Garhwal como reinos próprios de 1760 a 1803, gurkhas de 1804 a 1815.*
9. **Regência de Argel em todo o Saara argelino de 1554 a 1829** (Hoggar 7,22; Touat −1,28). Argel controlava a costa e o Tell. Touat foi conquistado pelo Marrocos saadiano em 1583, e o Hoggar era tuaregue. **A** (1783, 1815), **C** (Touat saadiano em 1600). Wikipedia não lida.
10. **Sultanato Lodi no oeste do Sind e no Baluchistão de 1451 a 1525** (67,27). O Sind era da dinastia Samma, e Multan era independente (Langah). **A**, **C** (1500). Wikipedia não lida.

### A conferir (só uma fonte discorda)

11. **Nova França nos Grandes Lagos e no Illinois desde 1600** (−89,40; −80,47). Em 1600 era só o posto de Tadoussac, e Québec foi fundada em 1608. O Illinois só foi explorado em 1673. **A**.
12. **Mato Grosso do Sul português desde 1500** (−54,−22: "Terra de Santa Cruz", "Capitanias", "Estado do Brasil" até 1760). Fica a oeste da linha de Tordesilhas, numa área de povos indígenas e de missões espanholas (Itatim), antes do Tratado de Madri (1750). **A**.
13. **Dunhuang como Dinastia Ming de 1370 a 1643** (94,7,40,1). O limite oeste dos Ming era Jiayuguan. Shazhou era uma guarnição mongol nominal e caiu com Turfan no séc. XVI. **C** (1600, Oirates).

## Onde o atlas está errado e nós certos (não mexer)

A maioria das diferenças com o atlas são correções nossas que já estão feitas. Por exemplo: Bessarábia russa em 1914; Rumélia Oriental e Macedônia otomanas em 1880; Cuba ocupada pelos EUA em 1900; Sudão separado do Egito; Itália sem Anatólia em 1920; Luisiana espanhola em 1783; Toledo castelhana em 1200; Bagdá safávida em 1530; Caxemira durrani em 1815; Tenasserim siamês em 1700. O mapa de 1945 bate em tudo.

## Outros sites e bases para inspiração

| Fonte | O que tem de interessante | Dados baixáveis? |
|---|---|---|
| [Cliopatria / Seshat World Map](https://seshat-db.com/core/world_map) | Fronteiras de 3400 a.C. a 2024. Cada Estado tem link para a Wikipedia, o Wikidata e dados do Seshat (população, governo, religião) | Sim (GeoJSON, usado aqui) |
| GeaCron | Atlas mundial ano a ano desde 3000 a.C., com linha do tempo de eventos | Não |
| Euratlas Periodis | Europa século a século, com hierarquia de soberania (vassalos e suseranos) | Pago |
| Centennia | Europa e Oriente Médio mês a mês desde 1000, com legenda de eventos | Não (programa pago) |
| OpenHistoricalMap | "OpenStreetMap do passado", com fronteiras, cidades e estradas datadas e editáveis | Sim (a rede da sessão bloqueia) |
| CShapes 2.0 | Fronteiras de Estados e colônias de 1886 a 2019, com data exata de cada mudança | Sim (a rede da sessão bloqueia) |
| Chronas | Mapa com reinos, cultura, religião e governantes por ano, ligado à Wikipedia | Parcial |
| Running Reality | Mapa muito detalhado (cidades, províncias, pessoas) dia a dia | Não |
| World History Maps (Thomas Lessman) | Mapas detalhados de 1 em 1 século, com Estados pequenos | Não |
| TimeMaps / HistoryMaps | Narrativa: texto explicando cada época junto com o mapa | Não |

Ideias que se repetem nesses sites: link para a Wikipedia em cada território, camada de religião e cultura, eventos marcados no mapa, cidades datadas e grau de certeza da fronteira (o atlas do norway-charts mostra "fronteira aproximada" e "fronteira definida").

Nota: a lista de sites vem de conhecimento geral e de uma busca, não visitei cada um.

# Pendências da comparação com outras fontes

Pausado em 30/11/2026 a pedido do Erick. O que já entrou no app está em `tools/hist-fixes.mjs` (unidades novas em `hist-overrides.json`, mapa de 1900):
leste e sul da Ucrânia (Campos Selvagens, Sich de Zaporíjia, Sloboda), Hetmanato até 1764, Baluchistão/Kalat, Ladakh, Alxa (Xia Ocidental),
Rajastão (tributário dos maratas) e Kumaon/Garhwal. Nada foi mexido antes de 849.

## Falta fazer (fontes já lidas, em en.wikipedia)

1. **Povos nativos da América do Sul** (o que o Erick viu no atlas). Rascunho pronto em `/mnt/project-files/docs/rascunhos/gen-sa-natives.py`:
   recorta os ~400 povos do mapa de 1492 do historical-basemaps e os mostra de 1400 a 1599 onde o nosso mapa tem nome genérico
   ("povos indígenas", "Reino de Cusco e outros povos") ou o Inca fora da área inca do mapa de 1530. Para usar: copiar para tools/,
   pôr `dl/hb/world_1492.geojson` e `world_1530.geojson`, rodar `hist_overlay.py 1900` sem as chaves "SA ", depois o script e o
   overlay de novo. O `hist_overlay.py` já aceita `"from"` no `"cut"` para isso. Faltava acertar um erro no build (TypeError em
   `.map` de null, provavelmente um povo sem geometria em algum ano) e conferir o resultado no globo.
2. **Depois de 1532, terras indígenas independentes** que hoje aparecem como colônia ou país:
   - Pampa e Patagônia argentinas até a Conquista do Deserto (Río Negro/Neuquén ~1879–1882; Chubut e Santa Cruz até o fim de 1884).
   - Araucanía (sul do Bío-Bío) independente de fato de 1599 (Curalaba, 23/dez/1598) a 1883 (Occupation of Araucanía). Valdivia
     reocupada em 1644 e Chiloé espanhola: ficam fora.
   - Uruguai: Colônia do Sacramento 1680, Montevidéu 1726 (History of Uruguay); antes disso charruas e minuanos.
   - Chaco: povos guaicurus resistem "do séc. XVI ao início do XX" (Gran Chaco); a página não dá datas de conquista, falta fonte.
   - Mato Grosso do Sul e Mato Grosso a oeste de Tordesilhas antes do Tratado de Madri (1750); Cuiabá 1719 (vila em 1727).
3. **Chade** (hoje a chave "French Congo" cobre o Chade todo e aparece como Congo Francês de 1880 a 1909, e sem nome antes de 1880).
   Dividir por províncias em Kanem (Kanem-Bornu: Bilala c. 1380 até o início do séc. XVI; Bornu depois), Bagirmi (tributário do Wadai
   desde 1805; Rabih 1893; protetorado francês 1897), Wadai (1635–1909; ocupação total em 1912), norte (Tibesti, Borkou, Ennedi: tubus)
   e sul (povos sara). Fontes: Kanem–Bornu Empire, Sultanate of Bagirmi, Wadai Empire, Rabih War, Wadai War.
4. **Anjou, Maine, Touraine e Poitou** como Plantagenetas: Anjou/Maine/Touraine 1151–1203, Poitou até 1224 (Siege of La Rochelle 1224).
5. **Nova França** maior que a real desde 1600 (Tadoussac em 1600, Québec 1608, Illinois só em 1673): falta ler as fontes.
6. **Dunhuang** como Ming de 1370 a 1643: falta fonte.
7. **Uttarakhand antes de 1760** aparece como Sultanato de Délhi e Império Mogol; os reinos Katyuri, Chand e Garhwal eram próprios
   (Garhwal tributário dos mogóis desde 1655). Falta fonte para os anos 849–1654.
8. **Punjab indiano** (chave "British Raj") como Mogol até 1802; de fato eram as misls sikhs e depois o Império Sikh.

## Conferido e mantido

- **Touat**: pagava tributo aos deis de Argel até 1830 (Touat), então a Regência de Argel ali não é erro claro.
- **Caxemira depois de 1846** como Índia Britânica segue a regra do projeto para estados principescos (Hyderabad e Mysore também).

## Notas técnicas

- Ambiente: `shapely==2.0.6`, admin-1 do natural-earth-vector v5.1.2, mapas do historical-basemaps; com
  `NODE_OPTIONS="--preserve-symlinks --preserve-symlinks-main"` dá para rodar os scripts de uma pasta de trabalho com links para tools/.
- Saída reproduzida byte a byte antes das mudanças (commit 53f7ba1).

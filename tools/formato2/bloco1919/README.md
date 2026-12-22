# Bloco 3.1: 1919–1945, mundo inteiro

Aqui o método muda. Até 1946 o mapa de países de hoje servia de base; de 1919 a 1945 não serve. Cada ano passa a ser uma divisão completa do mundo:

1. A fronteira é a do Natural Earth onde a da época é a mesma de hoje, e a do OpenHistoricalMap onde não é (`mundo.py`, `bruto.py`). Assim nada pula em 1946 e nenhuma linha vem das províncias de hoje.
2. Cada pedaço recebe o nome que o app já dava àquele governo (`tab31.py`), com as correções de `nomes31.py`, uma por linha e com o motivo.
3. Por cima vão as zonas de guerra e de ocupação (`zonas31.py`), traçadas pelas cidades de cada lado em 31/dez (`pontos31.txt`), em linha solta.
4. Só vira forma nova o governo cujo chão difere do mapa atual em algum ano (`monta31.py`). As formas do bloco 1946–1974 que já existiam antes continuam iguais (`emenda31.py`).

Decisões: `docs/decisoes/2026-12-22-bloco-1919-1945.md`. Lista: `docs/bloco1919/territorios.md`. Formas prontas (1870–2026, com as correções feitas depois): `docs/bloco1870/formas.json.gz`.

## Como refazer
Copie esta pasta e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py` para uma pasta de trabalho com `ne/` (Natural Earth, como no bloco 2000–2026). Precisa de `/home/user/work/dl` (`tools/fontes.sh`: `ohm-polys.jsonl`, `cliopatria.geojson`, `admin1.geojson`), do `bloco.pkl` do bloco 1946–1974 e das saídas do piloto. Os caminhos estão no começo de cada script. Depois: `./roda.sh`.

Mudou só uma cidade, um nome ou uma ficha? Rode de `roda2.py` em diante.

| Arquivo | O que é |
|---|---|
| `pontos31.txt` | cidades por região, lado e ano; coordenadas do GeoNames (`gaz/cidades.csv`, só as usadas) ou escritas na linha |
| `fichas31.txt`, `lideres31.txt`, `religiao31.txt` | nome, forma de Estado, dono ou situação, bandeira e artigo dos territórios novos |
| `verifica.py`, `compara.py` | leem nos artigos das cidades as datas de tomada e libertação e apontam o que discorda de `pontos31.txt` |
| `lid.py`, `intros.py` | fichas e introduções dos artigos dos territórios novos |
| `finaliza.py` | simplifica as linhas (a mesma fronteira dá os mesmos pontos nos dois lados e em todos os anos), marca firme ou solta e escreve as fichas |
| `cidades31.py`, `cidades.py` | provas: quem governa em cidades e anos de resposta conhecida |
| `some.py` | nomes do mapa antigo que sumiram |
| `vista31.py` | folhas de conferência: `python3 vista31.py saida.jpg 1942,-12,35,45,70` (com `*`, nome do mapa antigo) |
| `documenta.py` | a lista em `docs/bloco1919/` |

O arquivo do app é o "PDM4" (`../pecas.py`, `../linhas.py`): as formas são cortadas numa grade de 2° e cada pedaço é guardado uma vez só, mesmo que sirva a muitos anos e donos.

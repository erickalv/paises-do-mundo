# Bloco 3.4: 1840–1869, mundo inteiro

Mesmo método de `../bloco1870/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos34.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-22-bloco-1840-1869.md`. Lista: `docs/bloco1840/territorios.md`. Formas prontas (1763–2026): `docs/bloco1750/formas.json.gz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1870 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda34.py` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco34.py` | carrega as peças e aplica as correções |
| `nomes34.py`, `africa34.py` | nomes e datas de cada pedaço, um por linha e com o motivo |
| `acertos34.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `pontos34_base.txt` | escrevem `pontos34.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas34.py`, `pontos34.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta34.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas34.txt`, `lideres34.txt`, `religiao34.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda34.py` | junta com o bloco 1870–2026 e marca as linhas soltas |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `cidades34.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas34.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista34.py` | folhas em imagem para conferir a olho |

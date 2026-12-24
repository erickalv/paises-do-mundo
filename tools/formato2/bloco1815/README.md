# Bloco 3.5a: 1815–1839, mundo inteiro

Mesmo método de `../bloco1840/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos35.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-22-bloco-1815-1839.md`. Lista: `docs/bloco1815/territorios.md`. Formas prontas (1763–2026): `docs/bloco1250/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1840 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda35.py` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco35.py` | carrega as peças e aplica as correções |
| `nomes35.py`, `africa35.py` | nomes e datas de cada pedaço, um por linha e com o motivo |
| `acertos35.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `pontos35_base.txt` | escrevem `pontos35.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas35.py`, `pontos35.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta35.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas35.txt`, `lideres35.txt`, `religiao35.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda35.py` | junta com o bloco 1840–2026 e marca as linhas soltas |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `cidades35.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas35.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista35.py` | folhas em imagem para conferir a olho |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

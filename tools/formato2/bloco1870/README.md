# Bloco 3.3: 1870–1899, mundo inteiro

Mesmo método de `../bloco1900/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. A África foi refeita: a divisão guarda só as colônias com limite reconhecido, e os reinos entram por cima, desenhados pelas cidades de `pontos33.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-22-bloco-1870-1899.md`. Lista: `docs/bloco1870/territorios.md`. Formas prontas (1763–2026): `docs/bloco1400/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1900 pede e, dele, `bloco.pkl`, `eras.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda33.py` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco33.py` | carrega as peças e aplica as correções |
| `nomes33.py`, `africa33.py` | nomes e datas de cada pedaço, um por linha e com o motivo |
| `zonas33.py`, `pontos33.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta33.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas33.txt`, `lideres33.txt`, `religiao33.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda33.py` | junta com o bloco 1900–2026 e marca as linhas soltas |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `cidades33.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista33.py` | folhas em imagem para conferir a olho |

# Bloco 4.1a: 1475–1499, mundo inteiro

Mesmo método de `../bloco1500/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos53.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-23-bloco-1475-1499.md` e `docs/decisoes/2026-12-23-terras-indigenas-1700-1879.md`. Lista: `docs/bloco1475/territorios.md`. Formas prontas (1425–2026): `docs/bloco1425/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, `../bloco1815/`, `../bloco1800/`, `../bloco1789/`, `../bloco1763/`, `../bloco1750/`, `../bloco1733/`, `../bloco1715/`, `../bloco1700/`, `../bloco1660/`, `../bloco1650/`, `../bloco1635/`, `../bloco1618/`, `../bloco1600/`, `../bloco1575/`, `../bloco1550/`, `../bloco1525/`, `../bloco1500/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1650 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda53.py`, `indigenas.sh` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco53.py` | carrega as peças e aplica as correções |
| `nomes53.py`, `africa53.py` | nomes e datas de cada pedaço, um por linha e com o motivo; parte da divisão de 1500 (`d2.pkl` do bloco 1500), que já traz os Estados do Sacro Império um a um |
| `ohmde/` | busca no OpenHistoricalMap os Estados um a um (`q.txt`, `q2.txt` são as consultas; `pega.py` baixa e `monta.py` escreve `hre.pkl`) |
| `acertos53.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `base1500.txt` | escrevem `pontos53.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas53.py`, `pontos53.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta53.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas53.txt`, `lideres53.txt`, `religiao53.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda53.py` | junta com o bloco 1500–2026, corrige os anos seguintes e marca as linhas soltas |
| `indigenas.sh`, `indigenas53.py`, `postos53.txt` | depois da emenda: terras de povos indígenas que os governos só reivindicavam, de 1600 a 1879 (América do Norte, Brasil, Austrália), e os postos e povoados no meio delas; escreve também `indig.pkl`, para o bloco seguinte |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `provas.py` | roda todas as provas de cidades numa passada só (lê as formas uma vez) |
| `cidades53.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas53.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista53.py` | folhas em imagem para conferir a olho |
| `ver.py`, `onde.py`, `olha.py` | desenho rápido de um ano e uma janela; quem governa um ponto; que formas cobrem um ponto |
| `gera_cidades53.py`, `cid53.txt` | escrevem `cidades53.py`: as cidades estáveis do bloco 1500 mais as linhas novas |
| `arquipelago.py`, `cidades_arq.py` | os sultanatos, reinos e povos da Indonésia de 1733 a 1905 (usado aqui e na emenda), e a prova deles |
| `ilhas.py` | pedaços de um país soltos dentro de outro (sobras de recorte ou enclaves de verdade): `python3 ilhas.py ano...` |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

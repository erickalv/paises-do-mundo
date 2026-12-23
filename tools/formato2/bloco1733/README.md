# Bloco 3.7a: 1733–1749, mundo inteiro

Mesmo método de `../bloco1750/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos40.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-22-bloco-1733-1749.md`. Lista: `docs/bloco1733/territorios.md`. Formas prontas (1733–2026): `docs/bloco1700/formas.json.gz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, `../bloco1815/`, `../bloco1800/`, `../bloco1789/`, `../bloco1763/`, `../bloco1750/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1750 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda40.py` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco40.py` | carrega as peças e aplica as correções |
| `nomes40.py`, `africa40.py` | nomes e datas de cada pedaço, um por linha e com o motivo; parte da divisão de 1750 (`d2.pkl` do bloco 1750), que já traz os Estados do Sacro Império um a um |
| `ohmde/` | busca no OpenHistoricalMap os Estados um a um (`q.txt`, `q2.txt` são as consultas; `pega.py` baixa e `monta.py` escreve `hre.pkl`) |
| `acertos40.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `base1750.txt` | escrevem `pontos40.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas40.py`, `pontos40.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta40.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas40.txt`, `lideres40.txt`, `religiao40.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda40.py` | junta com o bloco 1750–2026, corrige os anos seguintes e marca as linhas soltas |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `cidades40.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas40.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista40.py` | folhas em imagem para conferir a olho |
| `ver.py`, `onde.py`, `olha.py` | desenho rápido de um ano e uma janela; quem governa um ponto; que formas cobrem um ponto |
| `gera_cidades40.py`, `cid40.txt` | escrevem `cidades40.py`: as cidades estáveis do bloco 1750 mais as linhas novas |
| `arquipelago.py`, `cidades_arq.py` | os sultanatos, reinos e povos da Indonésia de 1733 a 1905 (usado aqui e na emenda), e a prova deles |
| `ilhas.py` | pedaços de um país soltos dentro de outro (sobras de recorte ou enclaves de verdade): `python3 ilhas.py ano...` |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

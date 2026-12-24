# Bloco 3.9c: 1600–1617, mundo inteiro

Mesmo método de `../bloco1618/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos48.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-23-bloco-1600-1617.md` e `docs/decisoes/2026-12-23-terras-indigenas-1700-1879.md`. Lista: `docs/bloco1600/territorios.md`. Formas prontas (1325–2026): `docs/bloco1325/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, `../bloco1815/`, `../bloco1800/`, `../bloco1789/`, `../bloco1763/`, `../bloco1750/`, `../bloco1733/`, `../bloco1715/`, `../bloco1700/`, `../bloco1660/`, `../bloco1650/`, `../bloco1635/`, `../bloco1618/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1650 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda48.py`, `indigenas.sh` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco48.py` | carrega as peças e aplica as correções |
| `nomes48.py`, `africa48.py` | nomes e datas de cada pedaço, um por linha e com o motivo; parte da divisão de 1618 (`d2.pkl` do bloco 1618), que já traz os Estados do Sacro Império um a um |
| `ohmde/` | busca no OpenHistoricalMap os Estados um a um (`q.txt`, `q2.txt` são as consultas; `pega.py` baixa e `monta.py` escreve `hre.pkl`) |
| `acertos48.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `base1618.txt` | escrevem `pontos48.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas48.py`, `pontos48.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta48.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas48.txt`, `lideres48.txt`, `religiao48.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda48.py` | junta com o bloco 1618–2026, corrige os anos seguintes e marca as linhas soltas |
| `indigenas.sh`, `indigenas48.py`, `postos48.txt` | depois da emenda: terras de povos indígenas que os governos só reivindicavam, de 1600 a 1879 (América do Norte, Brasil, Austrália), e os postos e povoados no meio delas; escreve também `indig.pkl`, para o bloco seguinte |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `provas.py` | roda todas as provas de cidades numa passada só (lê as formas uma vez) |
| `cidades48.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas48.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista48.py` | folhas em imagem para conferir a olho |
| `ver.py`, `onde.py`, `olha.py` | desenho rápido de um ano e uma janela; quem governa um ponto; que formas cobrem um ponto |
| `gera_cidades48.py`, `cid48.txt` | escrevem `cidades48.py`: as cidades estáveis do bloco 1618 mais as linhas novas |
| `arquipelago.py`, `cidades_arq.py` | os sultanatos, reinos e povos da Indonésia de 1733 a 1905 (usado aqui e na emenda), e a prova deles |
| `ilhas.py` | pedaços de um país soltos dentro de outro (sobras de recorte ou enclaves de verdade): `python3 ilhas.py ano...` |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

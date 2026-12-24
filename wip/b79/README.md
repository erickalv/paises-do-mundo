# Bloco 4.14: 840–849, mundo inteiro

Mesmo método de `../bloco850/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos79.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-24-bloco-840-849.md` e `docs/decisoes/2026-12-24-terras-indigenas-1700-1879.md`. Lista: `docs/bloco840/territorios.md`. Formas prontas (840–2026): `docs/bloco840/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, `../bloco1815/`, `../bloco1800/`, `../bloco1789/`, `../bloco1763/`, `../bloco1750/`, `../bloco1733/`, `../bloco1715/`, `../bloco1700/`, `../bloco1660/`, `../bloco1650/`, `../bloco1635/`, `../bloco1618/`, `../bloco1600/`, `../bloco1595/`, `../bloco1550/`, `../bloco1525/`, `../bloco1500/`, `../bloco1475/`, `../bloco1450/`, `../bloco1425/`, `../bloco1400/`, `../bloco1375/`, `../bloco1350/`, `../bloco1325/`, `../bloco1300/`, `../bloco1275/`, `../bloco1250/`, `../bloco1225/`, `../bloco1200/`, `../bloco1175/`, `../bloco1150/`, `../bloco1125/`, `../bloco1100/`, `../bloco1075/`, `../bloco1050/`, `../bloco1025/`, `../bloco1000/`, `../bloco975/`, `../bloco950/`, `../bloco925/`, `../bloco900/`, `../bloco875/`, `../bloco850/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1650 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda79.py`, `indigenas.sh` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco79.py` | carrega as peças e aplica as correções |
| `nomes79.py`, `africa79.py` | nomes e datas de cada pedaço, um por linha e com o motivo; parte da divisão de 850 (`d2.pkl` do bloco 850), que já traz os Estados do Sacro Império um a um |
| `ohmde/` | busca no OpenHistoricalMap os Estados um a um (`q.txt`, `q2.txt` são as consultas; `pega.py` baixa e `monta.py` escreve `hre.pkl`) |
| `acertos79.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `base850.txt` | escrevem `pontos79.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas79.py`, `pontos79.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta79.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas79.txt`, `lideres79.txt`, `religiao79.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda79.py` | junta com o bloco 850–2026, corrige os anos seguintes e marca as linhas soltas |
| `indigenas.sh`, `indigenas79.py`, `postos79.txt` | depois da emenda: terras de povos indígenas que os governos só reivindicavam, de 1600 a 1879 (América do Norte, Brasil, Austrália), e os postos e povoados no meio delas; escreve também `indig.pkl`, para o bloco seguinte |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `provas.py` | roda todas as provas de cidades numa passada só (lê as formas uma vez) |
| `cidades79.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas79.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista79.py` | folhas em imagem para conferir a olho |
| `ver.py`, `onde.py`, `olha.py` | desenho rápido de um ano e uma janela; quem governa um ponto; que formas cobrem um ponto |
| `gera_cidades79.py`, `cid79.txt` | escrevem `cidades79.py`: as cidades estáveis do bloco 850 mais as linhas novas |
| `arquipelago.py`, `cidades_arq.py` | os sultanatos, reinos e povos da Indonésia de 1733 a 1905 (usado aqui e na emenda), e a prova deles |
| `ilhas.py` | pedaços de um país soltos dentro de outro (sobras de recorte ou enclaves de verdade): `python3 ilhas.py ano...` |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

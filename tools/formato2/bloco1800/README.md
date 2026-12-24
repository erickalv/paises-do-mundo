# Bloco 3.5b: 1800–1814, mundo inteiro

Mesmo método de `../bloco1815/`: cada ano é uma divisão completa do mundo, com a linha do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é. Reinos, guerras e ocupações entram por cima, desenhados pelas cidades de `pontos36.txt`, em linha solta.

Decisões: `docs/decisoes/2026-12-22-bloco-1800-1814.md`. Lista: `docs/bloco1800/territorios.md`. As formas prontas, já com as correções do bloco seguinte, estão em `docs/bloco1300/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, `../bloco1900/`, `../bloco1870/`, `../bloco1840/`, `../bloco1815/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1815 pede e, dele, `bloco.pkl`, `eras.pkl`, `m3.pkl`, `d2.pkl`, `ohm.pkl` e `bruto.pkl` (os caminhos estão no começo de cada script). Depois: `./roda.sh`. Os artigos citados nas fichas são baixados por `wp.py`.

Mudou só uma cidade ou uma zona? `GUARDADO=1 ./refaz.sh`. Mudou uma ficha? `emenda36.py` e `faz.sh`.

| Arquivo | O que é |
|---|---|
| `bloco36.py` | carrega as peças e aplica as correções |
| `nomes36.py`, `africa36.py` | nomes e datas de cada pedaço, um por linha e com o motivo |
| `alemanha36.py` | Alemanha, Suíça e vizinhança ano a ano, com os Estados do Sacro Império, da Confederação do Reno e os governos provisórios de 1813–1814 |
| `ohmde/` | busca no OpenHistoricalMap os Estados um a um (`q.txt`, `q2.txt` são as consultas; `pega.py` baixa e `monta.py` escreve `hre.pkl`) |
| `acertos36.py` | correções achadas pela prova de cidades, aplicadas sobre a divisão pronta |
| `geraponto.py`, `pontos36_base.txt` | escrevem `pontos36.txt` a partir das linhas do tempo de cada guerra ou reino |
| `zonas36.py`, `pontos36.txt` | reinos, guerras e ocupações, e as cidades de cada lado em 31/dez |
| `monta36.py`, `roda.py` | escolhem o que difere do mapa atual e juntam os anos iguais |
| `fichas36.txt`, `lideres36.txt`, `religiao36.txt` | forma de Estado, situação, bandeira, artigo, líderes e religião dos territórios novos |
| `emenda36.py` | junta com o bloco 1815–2026, corrige os anos seguintes e marca as linhas soltas |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app, e rodam as provas |
| `cidades36.py` | prova: quem governa em cidades e anos de resposta conhecida |
| `licencas36.py` | licença de cada forma do OpenHistoricalMap usada |
| `mapa31.py`, `vista36.py` | folhas em imagem para conferir a olho |
| `ver.py`, `onde.py`, `olha.py` | desenho rápido de um ano e uma janela; quem governa um ponto; que formas cobrem um ponto |
| `emenda_confere.py` | o que muda de dono entre dois anos seguidos, em km² (use nas emendas entre blocos) |

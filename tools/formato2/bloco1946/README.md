# Bloco 2.3: 1946–1974, mundo inteiro

Mesmo método dos blocos 2000–2026 e 1975–1999 (`../bloco1975/README.md`): o mapa de países fica por baixo e só entram os territórios em que, em 31/dez, quem governava não era o país daquele mapa. As formas que continuam depois de 1974 são as mesmas do bloco 1975–1999, para não haver salto na virada.
Decisões: `docs/decisoes/2026-12-22-bloco-1946-1974.md`. Lista com fontes: `docs/bloco1946/territorios.md`. Formas prontas (1946–2026): `docs/bloco1946/formas.json`.

Rode numa pasta de trabalho (padrão `/home/user/b23`) com os arquivos daqui copiados, `ne/` (Natural Earth, como no bloco 2000–2026), `/home/user/work/dl/admin1.geojson` e `cliopatria.geojson` (de `tools/fontes.sh`) e, ao lado, `../b22/bloco.pkl` já feito pelo `bloco75.py` do bloco 1975–1999.

| Passo | Comando | O que faz |
|---|---|---|
| 1 | `python3 artigos.py`, depois `python3 le.py 'Título' 'palavras'` | baixa os artigos de `artigos.txt` (versões em `docs/bloco1946/artigos-wikipedia.json`) e mostra as frases que interessam |
| 2 | `python3 ohm-lista.py`, `python3 viz.py`, `python3 ohm.py ID ...` | relações do OpenHistoricalMap no período, onde a fronteira de um país mudou entre duas versões, e formas por id (as usadas já estão em `ohm-formas.json`) |
| 3 | `python3 coords.py`, depois `coords-wd.py` | coordenadas das cidades de `pontos-extra.txt` (já prontas em `coords.json`, com 12 postas à mão) |
| 4 | `python3 bloco46.py` | monta as formas dos três blocos (`bloco.pkl`, ~40 s) e lista as áreas |
| 5 | `python3 folhas.py saida.png 1948@72,18,136,54 ...` | conferência rápida em imagem |
| 6 | `python3 finaliza.py PILOTO.json PILOTO-hist2.json b23-eu.json b23-hist2.json` | junta com o piloto, marca linha firme ou solta e escreve as fichas |
| 7 | `python3 cidades.py` | prova: quem governa em 462 pares de cidade e ano de resposta conhecida |
| 8 | `python3 documenta.py ../../docs/bloco1946` | lista de territórios com fontes e versões dos artigos |
| 9 | `node ../pack-tri.mjs b23-eu.json hist2.bin` | empacota para o app |
| 10 | `python3 ver.py`, depois `./olha.sh 1946@12,49,3000` | imagem com os shaders do app |

`pontos-extra.txt` tem uma linha por lado e por período: região, quem controla, anos e cidades. Para corrigir uma zona, mude a cidade ou o ano ali e rode do passo 3 em diante.

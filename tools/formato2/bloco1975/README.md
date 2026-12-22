# Bloco 2.2: 1975–1999, mundo inteiro

Mesmo método do bloco 2000–2026 (`../bloco2000/README.md`): o mapa de países fica por baixo e só entram os territórios em que, em 31/dez, quem governava não era o país daquele mapa. As formas que continuam depois de 1999 são as mesmas do bloco 2000–2026, para não haver salto na virada.
Decisões: `docs/decisoes/2026-12-22-bloco-1975-1999.md`. Lista com fontes: `docs/bloco1975/territorios.md`. Formas prontas (1975–2026): `docs/bloco1975/formas.json`.

Rode numa pasta de trabalho (padrão `/home/user/b22`) com os arquivos daqui copiados, `ne/` (Natural Earth, como no bloco 2000–2026), `/home/user/work/dl/admin1.geojson` (de `tools/fontes.sh`) e, ao lado, `../b21/bloco.pkl` já feito pelo `bloco.py` do bloco 2000–2026.

| Passo | Comando | O que faz |
|---|---|---|
| 1 | `python3 artigos.py`, depois `python3 le.py 'Título' 'palavras'` | baixa os artigos de `artigos.txt` (versões em `docs/bloco1975/artigos-wikipedia.json`) e mostra as frases que interessam |
| 2 | `python3 ohm.py ID ...` | formas do OpenHistoricalMap (as usadas já estão em `ohm/`) |
| 3 | `python3 coords.py`, depois `coords-wd.py` | coordenadas das cidades de `pontos-extra.txt` (já prontas em `coords.json`) |
| 4 | `python3 baixa_svg.py 'Arquivo.svg'`, `node svgpts.mjs ARQUIVO.svg bant.json`, `python3 bantustoes.py` | bantustões: mapa do Commons posto no lugar pelo contorno do país (pronto em `bantustoes.json`) |
| 5 | `python3 bloco75.py` | monta as formas dos dois blocos (`bloco.pkl`, ~20 s) e lista as áreas |
| 6 | `python3 folhas.py saida.png 1993@14.5,42.3,19.8,46.6 ...` | conferência rápida em imagem |
| 7 | `python3 finaliza.py PILOTO.json PILOTO-hist2.json b22-eu.json b22-hist2.json` | junta com o piloto, marca linha firme ou solta e escreve as fichas |
| 8 | `python3 cidades.py b22-formas.json` | prova: quem governa em 250 pares de cidade e ano de resposta conhecida |
| 9 | `node ../pack-tri.mjs b22-eu.json hist2.bin` | empacota para o app |
| 10 | `python3 ver.py`, depois `./olha.sh 1993@17.5,44.5,7000` | imagem com os shaders do app |

`pontos-extra.txt` tem uma linha por lado e por período: região, quem controla, anos e cidades. Para corrigir uma zona, mude a cidade ou o ano ali e rode do passo 3 em diante.

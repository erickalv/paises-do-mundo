# Bloco 3.2: 1900–1918, mundo inteiro

Mesmo método de `../bloco1919/`: cada ano é uma divisão completa do mundo. A linha é a do Natural Earth onde a fronteira da época é a de hoje e a do OpenHistoricalMap onde não é; cada pedaço recebe o nome que o app já dava, corrigido em `nomes32.py`; por cima vão as zonas de guerra de `zonas32.py`, traçadas pelas cidades de `pontos32.txt`.

Decisões: `docs/decisoes/2026-12-22-bloco-1900-1918.md`. Lista: `docs/bloco1900/territorios.md`. Formas prontas (1763–2026): `docs/bloco1300/formas.json.xz`.

## Como refazer
Copie para uma pasta de trabalho, nesta ordem, `../bloco1919/`, esta pasta por cima e `../pecas.py`, `../linhas.py`, `../pack-linhas.mjs`, `../confere_pecas.py`. Precisa do que o bloco 1919 pede e, dele, `bloco.pkl`, `m3.pkl`, `eras.pkl` e `bruto.pkl`. Os caminhos estão no começo de cada script. Depois: `./roda.sh`.

Mudou só uma cidade, um nome ou uma ficha? Rode de `roda2.py` em diante.

| Arquivo | O que é |
|---|---|
| `bloco32.py` | carrega as peças e aplica as correções |
| `nomes32.py` | nomes e datas de cada pedaço, um por linha e com o motivo |
| `zonas32.py`, `pontos32.txt` | zonas de guerra e ocupação, e as cidades de cada lado em 31/dez |
| `fichas32.txt`, `lideres32.txt`, `religiao32.txt` | nome, forma de Estado, dono ou situação, bandeira e artigo dos territórios novos |
| `emenda32.py` | junta com o bloco 1919–2026: o mesmo governo vira uma ficha só, de ponta a ponta |
| `finaliza.py`, `faz.sh` | simplificam as linhas, escrevem as fichas e o arquivo do app |
| `cidades32.py`, `cidades.py` | provas: quem governa em cidades e anos de resposta conhecida |
| `verifica.py`, `compara.py` | leem nos artigos das cidades as datas e apontam o que discorda |

Os outros scripts são os mesmos de `../bloco1919/`.

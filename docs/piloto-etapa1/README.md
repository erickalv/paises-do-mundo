# Piloto da etapa 1: Europa 1000–1300 (22/dez/2026)

Janela 12° O a 45° E, 34° a 72° N. Dado de teste, **ainda fora do app publicado**. Passo a passo em `tools/formato2/README.md`; decisões em `docs/decisoes/`.

- `europa-1000-1300.json.gz`: as formas. Campos: `e` entidade, `n` nome na fonte, `y0`/`y1` validade, `c` certeza (2 confirmada, 0 não), `f` fonte, `r` regra de correção, `p` polígonos (1/100 de grau), `k` pontos em que a linha troca entre firme e solta.
- `nomes.json`: nome de cada entidade em cada período, Wikidata e a quem pertencia.
- `datas.json`: de onde veio o ano de cada troca. `names-wd.json`: rótulos do Wikidata.
- `webgl-*.png`: o mesmo arquivo do app desenhado com os shaders do app.

## Medidas (média de 1000 a 1300, de 5 em 5 anos)
| | 1ª versão | Agora |
|---|---|---|
| Terra sem dono | 7,3% | 1,2% |
| Concorda com o mapa atual | 64,9% | 69,6% |
| Concorda com o OHM | 70,8% | 71,7% |
| Concorda com o historical-basemaps | 68,4% | 65,8% |
| Duas fontes juntas contra | 11,4% | 10,5% |
| Área que troca de dono a cada 5 anos (mil km²) | 554 | 479 |

A concordância com o historical-basemaps caiu: a 1ª versão copiava os retratos dele para anos em que não valiam.
Tamanho: 1.955 formas, 304 mil pontos, 562 KB comprimidos em JSON. O arquivo do app, já triangulado, tem 6,7 MB (cerca de 1,7 MB comprimido).

## O que estava errado na 1ª versão
- **Nomes:** os das áreas do historical-basemaps foram ligados por área a um arquivo com outra numeração, e vários saíram trocados. Agora vêm da tabela `entidades.txt`.
- **Triângulo no leste e faixas no Adriático e na Grécia** (vistos no Xiaomi): arredondar ponto a ponto fazia o contorno se cruzar, e a triangulação errava. Eram 247 polígonos; agora são 0, e `pack-tri.mjs` avisa se voltar a acontecer.
- **Tracejado invisível:** o traço recomeçava a cada lado do contorno, mais curto que o próprio traço. Agora segue de um lado para o outro, e a linha do vizinho é apagada por baixo para não tapar os vãos.

## Continua valendo
- Contornos independentes desenhados do maior para o menor. Arestas compartilhadas não ficaram mais leves (`docs/decisoes/2026-12-22-arestas.md`).

## Falta
- Oeste da Argélia (~0°, 35° N) e trecho da Pomerânia em 1101–1125 sem dono; 483 trocas só com a data do retrato.
- Quando um Estado tem uma parte da Cliopatria e outra do historical-basemaps, a linha entre as duas ainda aparece (cumanos em 1200).
- Rótulos e toque no app; religião, bandeiras e líderes ligados às entidades.

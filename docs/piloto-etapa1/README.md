# Piloto da etapa 1: Europa 1000–1300 (22/dez/2026)

Janela 12° O a 45° E, 34° a 72° N. Dado de teste, **ainda fora do app publicado**. Passo a passo em `tools/formato2/README.md`; decisões em `docs/decisoes/`.

- `europa-1000-1300.json.gz`: as formas. Campos: `e` entidade, `n` nome na fonte, `y0`/`y1` validade, `c` certeza (2 confirmada, 0 não), `f` fonte (ou as duas, quando o mesmo Estado tem uma parte de cada), `r` regra de correção, `m` nome e `d` Estado maior (só nos territórios menores), `x` forma que passa da janela do piloto e foi completada até a fronteira dela, `p` polígonos (1/100 de grau), `k` pontos em que a linha troca entre firme e solta.
- `fichas.json`: o que o app usa para os nomes e o toque: lugar do nome em cada ano, área à vista, bandeira, a quem pertence, religião, governo e líder.
- `nomes.json`: nome de cada entidade em cada período, Wikidata e a quem pertencia.
- `atributos.json`: religião, governo, líder e bandeira de cada entidade. Religião em 94% da área e governo em 98%; líder em 31% e bandeira em 4%, só o que o app já tinha conferido (o resto fica em branco até a etapa 7).
- `datas.json`: de onde veio o ano de cada troca. `names-wd.json`: rótulos do Wikidata.
- `webgl-*.png`: o mesmo arquivo do app desenhado com os shaders do app.

## Medidas (média de 1000 a 1300, de 5 em 5 anos)
| | 1ª versão | Agora |
|---|---|---|
| Terra sem dono | 7,3% | 1,0% |
| Concorda com o mapa atual | 64,9% | 70,0% |
| Concorda com o OHM | 70,8% | 71,8% |
| Concorda com o historical-basemaps | 68,4% | 66,1% |
| Duas fontes juntas contra | 11,4% | 10,3% |
| Área que troca de dono a cada 5 anos (mil km²) | 554 | 481 |

A concordância com o historical-basemaps caiu: a 1ª versão copiava os retratos dele para anos em que não valiam.
Tamanho: 2.548 formas (671 de territórios menores dentro do Sacro Império), 373 mil pontos, 718 KB comprimidos em JSON. O arquivo do app, já triangulado, tem 8,5 MB (cerca de 2,0 MB comprimido).

## O que estava errado na 1ª versão
- **Nomes:** os das áreas do historical-basemaps foram ligados por área a um arquivo com outra numeração, e vários saíram trocados. Agora vêm da tabela `entidades.txt`.
- **Triângulo no leste e faixas no Adriático e na Grécia** (vistos no Xiaomi): arredondar ponto a ponto fazia o contorno se cruzar, e a triangulação errava. Eram 247 polígonos; agora são 0, e `pack-tri.mjs` avisa se voltar a acontecer.
- **Tracejado invisível:** o traço recomeçava a cada lado do contorno, mais curto que o próprio traço. Agora segue de um lado para o outro, e a linha do vizinho é apagada por baixo para não tapar os vãos.

## Continua valendo
- Contornos independentes desenhados do maior para o menor. Arestas compartilhadas não ficaram mais leves (`docs/decisoes/2026-12-22-arestas.md`).

## Falta
- Oeste da Argélia (~0°, 35° N) e trecho da Pomerânia em 1101–1125 sem dono; 499 trocas só com a data do retrato.
- Rótulos e toque no app; mais líderes e bandeiras (etapa 7).

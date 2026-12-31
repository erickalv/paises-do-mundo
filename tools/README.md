# tools

Scripts que geram os dados do app Android (`android/app/src/main/assets`). Rodam numa pasta de trabalho (padrão `/home/user/work`) com links para os arquivos de `tools/`.

## Sessão nova

```
bash tools/fontes.sh            # ou: bash tools/fontes.sh PASTA
export NODE_OPTIONS="--preserve-symlinks --preserve-symlinks-main --max-old-space-size=12288"
cd /home/user/work
```

`fontes.sh` instala `rsvg-convert` e o Python de `requirements.txt` (shapely 2.0.6: a 2.2 quebra `split_regions.py`), os pacotes npm fixos de `package-lock.json` (`npm ci`), cria os links e baixa do release [`fontes`](https://github.com/erickalv/paises-do-mundo/releases/tag/fontes), conferindo `SHA256SUMS`:

| Arquivo na pasta | Fonte |
|---|---|
| `dl/hb/world_ANO.geojson` | [historical-basemaps](https://github.com/aourednik/historical-basemaps) (GPL-3.0), commit fixo |
| `dl/admin1.geojson` | Natural Earth admin-1 10m (natural-earth-vector, = v5.1.2) |
| `dl/cliopatria.geojson` | [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) (CC BY 4.0) |
| `dl/ohm-polys.jsonl` | OpenHistoricalMap (ODbL), polígonos com datas, baixados por overpass em 5/dez/2026 |
| `dl/reign/` | REIGN (OEF Research): `REIGN_2021_8.csv`, `leader_list_8_21.csv` |

Archigos não está no release (o site bloqueia a sessão): ver `leaders/` para o método sem ele.

Para trocar a versão de uma fonte: mude o commit em `fontes-publicar.sh` e dê push; o workflow "Fontes dos dados" baixa de novo e republica o release. O OHM não tem versão na origem: grave o arquivo novo como `ohm-polys.jsonl.gz` no branch `fontes-ohm` e rode o workflow (Actions → Fontes dos dados → Run workflow).

Arquivo novo em `tools/`: rode `fontes.sh` de novo (só cria os links que faltam). Antes de um build, confira com `ls -la` que nenhum arquivo de `tools/` virou cópia na pasta de trabalho (`sed -i` num link troca o link por cópia).

## Push em main

Duas frentes podem estar publicando ao mesmo tempo, e o build da História leva de 20 a 60 minutos. Para nenhuma perder o trabalho da outra, quem vai publicar dados gerados usa a trava (`trava.sh`, branch `trava` no GitHub):

1. `bash tools/trava.sh pegar "nome da frente"` antes de começar o build que vai ser publicado. Se der `OCUPADA`, siga editando as fontes e tente de novo depois (não compile para publicar).
2. Com a trava: `git fetch --depth=50 origin main`, rebase dos seus commits (só das fontes, sem os assets gerados), build completo, commit dos assets, `git -c push.negotiate=true push`.
3. Esperar o CI do APK (`gh run watch`) e então `bash tools/trava.sh soltar`. Solte também se desistir.
4. Trava com mais de 3 h é de sessão que caiu: `bash tools/trava.sh forcar "nome da frente"`.

Mudança só de código Kotlin, documentação ou `tools/` que não muda os assets não precisa de trava: basta rebase antes do push. No rebase, conflito em arquivo gerado (`history.json`, `hist/`, `leaders.json`, `religion.json`) se resolve gerando de novo, nunca à mão; e confira `religion/rules.txt` por marcas de conflito, que às vezes ficam sem aparecer como conflito.

## Ordem

1. `python3 split_regions.py`: regiões de corte das partes históricas de países de hoje (DEU~E, YEM~S, VNM~S...).
2. `ANDROID=1 node build-data.mjs`: países e peças modernas.
3. `python3 hist_overlay.py`: mapas históricos refeitos sobre as províncias de hoje.
4. `python3 fill_overlay.py`: formas de preenchimento de cada unidade nos mapas antigos (cor da unidade e amarelo ao tocar). Cada forma cresce 0,01° (OVERLAP) para que o arredondamento a 1/100° não abra rachaduras claras entre vizinhas (#41). Só o preenchimento mudou? `node refill.mjs PASTA_DOS_ASSETS ANOS...` refaz hist/f<ano>.bin sem o build de 1 h (as unidades têm de vir da mesma rodada de hist_overlay.py dos assets).
5. `node gen-hist-flags.mjs`: bandeiras históricas.
6. `node build-android-assets.mjs PASTA_DE_SAIDA`: grava `globe.bin`, `entities.json`, `pieces.json`, `history.json`, `hist/` e `flags/`. O `history.json` guarda as eras dos mapas antigos na forma compacta de `hist-compact.mjs` (linhas `U` com número fixo e só as mudanças de cada era); os scripts Python leem com `load_history()` de `histjson.py`. No fim, `pack-assets.mjs` compacta `globe.bin` e `hist/*.bin` (coordenadas em 16 bits, diferenças em planos de bytes; o app lê em `Pack.kt`, o Python em `packed.py`); rodar sozinho: `node pack-assets.mjs PASTA`.
6b. Só quando mudar o mapa de 1900 (chaves, overrides): `python3 fix_enclaves.py PASTA_DE_SAIDA relatorio.tsv`, depois o passo 6 de novo; repetir até o script dizer `decisions 0`.
7. `python3 gen-hist-leaders.py ARCHIGOS.tsv REIGN_leader_list.csv codelist.csv`: grava `leaders.json` (líderes, cargos, tipo de território e sistema de governo).
8. `python3 religion/gen-religion.py [--report]`: grava `religion.json` (religião de cada território de 840 em diante, pelas regras e fontes de `religion/rules.txt`; `religion/natives.txt` lista os povos indígenas das camadas hist-na/sa/au).

## Arquivos

| Arquivo | O que faz |
|---|---|
| `fontes.sh`, `fontes-publicar.sh`, `package.json`, `requirements.txt` | Preparar a pasta de trabalho e publicar o release `fontes` (ver "Sessão nova"). |
| `trava.sh` | Trava de push em main (ver "Push em main"). |
| `hist-modern.mjs` | Unidades de 1946 a 2026, feitas de peças modernas. |
| `hist-old.mjs` | Eventos antes de 1946: renomeações, bandeiras, fusões, ano a ano. |
| `hist-early.mjs` | Anos antes de 840 no mapa revisado ano a ano (rodadas por década, de trás para frente, com a Cliopatria, o OpenHistoricalMap e o historical-basemaps; anos da Wikipedia). Vêm por último e vencem no mesmo ano. A régua abre em `OPEN_FROM` (`hist-modern.mjs`); `HIST_OPEN=ano node build-android-assets.mjs PASTA` abre mais anos só para conferir um build local. Os dados (pisos de `perYear`, `hist-gaps.mjs`, `hist-isles.mjs`, `hist-fixes.mjs`) já descem até 700. As chaves `FR Aquitaine` e `FR Septimania` (tiradas de France em `hist-overrides.json`) só existem para a Aquitânia (até 767) e a Septimânia (até 758); depois `hist-fixes.mjs` as junta à França. Depois de mudar `OPEN_FROM`: `religion/gen-religion.py` e os líderes antes de 840. |
| `hist-ancient.mjs` | Mapas antigos do historical-basemaps (123.000 a.C. até o ano anterior a `OPEN_FROM`): traduções (TR_OLD), correções conferidas por mapa (FIX_OLD) e "pertence a" (OWN_OLD). Cada correção traz a fonte em comentário (W = Wikipedia, C = Cliopatria). |
| `gen-natives.py`, `hist-sa.mjs`, `hist-na.mjs`, `hist-au.mjs` | Povos nativos: Austrália (nações aborígenes do mapa de 1700 até a colônia de cada estado; região `au`), América do Sul (mapa de 1492 do historical-basemaps, com terras indígenas até a conquista na Pampa, Patagônia, Araucanía e Uruguai, e em cada estado do Brasil até o primeiro povoado português, `BR_COL`) e América do Norte (mapa de 1600). Só é preciso rodar de novo quando mudar o mapa de 1900: tire as chaves `SA ` (ou `NA `) de `hist-overrides.json`, deixe `hist-sa.mjs` (ou `hist-na.mjs`) com `export const SA_NATIVES = [];` (ou `NA_NATIVES`), rode os passos 3, 4 e 6, depois `python3 gen-natives.py PASTA_DE_SAIDA/history.json sa` (ou `na`) e os passos 3, 4 e 6 de novo. |
| `gen-hbgaps.py`, `hbpol.py`, `hist-gaps.mjs`, `hist-cells.json` | Estados e povos da África e da Ásia do historical-basemaps (mapas de 1000 a 1880) onde o nosso mapa não tem nome; anos conferidos em `hbpol.py`. Regerar como em `gen-natives.py` (chaves `HB `, `HB_GAPS`): `python3 gen-hbgaps.py PASTA_DE_SAIDA/history.json`. |
| `gen-cliogaps.py`, `hist-clio.mjs`, `hist-cells-clio.json` | Terra sem nome onde a Cliopatria tem um Estado da TABLE e o OHM ou o historical-basemaps (mapa do ano, anterior ou seguinte) confirma em ≥30% da área; `FORCE` para datas conferidas à parte (Funje 1504–1821). Chaves `CL kN | pai`, `CLIO_GAPS`. Regerar: tirar as chaves `CL ` de hist-overrides/hist-enclaves, esvaziar hist-clio.mjs, rodar overlay+build, `python3 gen-cliogaps.py PASTA/history.json CLIOPATRIA.geojson OHM.jsonl`, overlay+build de novo e `fix_enclaves.py`. As chaves `CL ` não têm alvo fixo: o `hist-fixes.mjs` gera eventos `jn` e o `buildEras` (hist-old.mjs) junta cada uma, no fim do ano, à unidade que tiver o nome conferido (vizinha, senão a maior); ficam fora do `fix_enclaves.py`. Conferir com um script que compare o nome de cada chave `CL` no history.json com o da linha. |
| `fix_enclaves.py`, `hist-enclaves.json` | Pedaços soltos: o `hist_overlay.py` separa cada pedaço desconexo de uma unidade em `CHAVE#ISO` (ISO = província de hoje que tem mais dele); o `hist-old.mjs` junta de volta à chave, menos nos anos em que `hist-enclaves.json` dá o pedaço ao vizinho. O script decide ano a ano pelos mapas do historical-basemaps de antes e de depois (mesmo Estado que o resto da unidade = enclave de verdade, fica; mesmo Estado que um vizinho = vai para ele; pedaço sem apoio = vai para o vizinho principal; unidade inteira só muda com apoio do mapa antigo) e precisa de `rasterio`. Com `CLIO=cliopatria.geojson` e `OHM=polys.jsonl` (OpenHistoricalMap por overpass) também confere a Cliopatria e o OHM: só move se nenhuma fonte apoia ficar. Tira piscas: junta brechas de até 2 anos entre decisões iguais e apaga decisões de até 2 anos soltas (`smooth`). |
| `gen-sa-lowland.py`, `hist-sa-lowland.mjs`, `hist-shapes/inca-1530.geojson` | América do Sul antes de 1533: o que das chaves Argentina/Peru/Bolívia/Equador/Paraguai fica fora do Império Inca de 1530 (chaves `SA fora do Inca | X`) é de povos indígenas, e os povos de `hist-sa.mjs` fora do Inca vão com elas. Depois do passo 3 (lê `data/android/frag_1900.geojson`): `python3 gen-sa-lowland.py` e os passos 4 e 6. |
| `hist-shapes/*.geojson` | Formas sem província de hoje (corte `file` em `hist-overrides.json`): Comtat Venaissin, Vármia 1466–1772, Prússia Real/Danzig/Netze, Neukamerun, Kars-Batumi 1878–1918 e oeste do Rio Grande do Sul até 1801 (Cliopatria, CC BY 4.0, e/ou OpenHistoricalMap, ODbL), Terra de Rupert (OHM), Inca 1530 (historical-basemaps), Chaco não conquistado até o rio Salado (`chaco-salado.geojson`, rio do Natural Earth; oeste no meridiano 64 O, aproximado). Arquipélago Ártico do Canadá sem Baffin (Natural Earth, `arctic-islands.geojson`). Chaves postas à mão com essas formas ficam fora do `fix_enclaves.py` (`PROTECT`). O `fix_enclaves.py` também não mexe em "Povos indígenas"/"Povos aborígenes" (restos sem nome, separados de propósito) nem em 40 unidades inteiras com nome conferido à mão (`WHOLE_FIXED`, issue #22), e nunca dá pedaço de povo nativo (`SA `, `NA `, `AU `) à colônia vizinha. |
| `hist-names.mjs` | Traduções, bandeiras e "pertence a" das unidades históricas. |
| `hist-isles.mjs`, `hist-overrides.json` | Ilhas e correções que os mapas antigos deixam sem dono. |
| `tri.mjs` | Triangulação de polígonos sobre a esfera. |
| `religion/` | Religião da História: `rules.txt` (regras por nome e anos, com as fontes) e `gen-religion.py`. |
| `events/` | Eventos da História (`assets/events.json`): eventos locais do Wikidata e o artigo da Wikipedia de cada um (ver `events/README.md`). |
| `leaders/` | Dados de líderes: `recent.json` (2021–2026), `heads/` (chefes de Estado), `old/` (antes de 1875), `kinds.py` (tipo de território, regime e cargo). |

As partes de países divididos precisam manter os mesmos pontos de fronteira dos vizinhos, senão a linha some (`restorePoints` em `build-data.mjs` e `split_regions.py`).

## Impérios agrupados
Que Estados formam cada império, ano a ano, está em `tools/grupos/regras.txt` (motivos em `docs/decisoes/2026-12-30-imperios-agrupados.md`).
Depois de **cada publicação de `hist2.bin`/`hist2.json`**, na raiz do repositório e nesta ordem:
1. `python3 tools/grupos/gera.py`: escreve `assets/grupos.json`. Com algum `ERRO` não escreve nada: corrigir a regra (nome que mudou, anos sem o Estado). `aviso` não impede.
2. `python3 tools/grupos/cores.py` e `gera.py` outra vez: a cor de cada império, a que menos se repete nos vizinhos (~10 s). Só quando os grupos mudarem.
3. `python3 tools/grupos/corta.py`: acrescenta ao `hist2.bin` o limite dentro dos territórios que ficam só em parte num império (~55 s). Pode repetir; `--sem` devolve o arquivo original. **Para emendar ou comparar blocos, usar o arquivo sem os cortes.**
4. `python3 tools/grupos/confere.py PASTA_DAS_FONTES`: cruza com a Cliopatria e o OpenHistoricalMap de 10 em 10 anos.

## Classificações do mapa novo (forma de governo e religião)
Depois de cada publicação de `hist2.json` (motivos em `docs/decisoes/2026-12-30-classificacoes-1000-2026.md`):
1. `python3 tools/formato2/efet.py tipos`: nomes que não combinam com a forma de governo mostrada (`SEM` = sem forma, `FORA` = fora das categorias do app). Correções em `tools/formato2/tipos.txt`, aplicadas com `python3 tools/formato2/tipos.py --grava`.
2. `python3 tools/formato2/relgap.py --grava`: preenche os anos sem religião; ler `/tmp/relgap/feito.txt` e `nada.txt`. Regras novas em `tools/religion/rules-novo.txt`.

Nomes fora de época: `python3 tools/formato2/lascas.py` mostra e corrige (`--grava`) os restos de traçado com o nome de um Estado que ainda não existia ou já tinha acabado; a lista é a do próprio arquivo. Rodar entre `corta.py --sem` e `gera.py`.

Povos e reinos de 1000 em diante com fonte de arqueologia (sudoeste e planícies da América do Norte, Ártico, costa do Peru, Marajó, Tekrur, Gana, Tuva, Oceania): `povos1000_dados.py` é a tabela (contorno, nomes, anos, textos), `povos1000.py --grava` desenha as regiões por cima só dos nomes que elas substituem, e `povos1000_rotulos.py --grava` acerta o lugar dos nomes. Já aplicado em 31/12/2026: só rodar de novo sobre um `hist2` anterior a isso, depois de `corta.py --sem`. Motivos em `docs/decisoes/2026-12-31-fronteiras-1000-1049-novas-fontes.md`.
Outras tabelas para os mesmos programas: `povos_indonesia.py`, `povos_colonias.py` e `povos_sobras.py` (issues 70, 64, 46 e 45), com `TABELA=povos_indonesia,povos_colonias,povos_sobras` antes de `python3 povos1000.py --grava` e de `povos1000_rotulos.py --grava`. Cada tabela só pode ser aplicada uma vez; para emenda nova, fazer uma tabela nova. Motivos em `docs/decisoes/2026-12-31-oito-issues-da-revisao.md`.
`tools/leaders/emendas.py --grava` leva correções pontuais de governo a `leaders.json`, `history.json` e `religion.json` sem refazer os líderes; pode repetir.

## Cores do mapa

Amarelo e laranja são só do território tocado (`pick`) e dos que dependem dele (`sub`). Mudou alguma cor do globo em `Themes.kt`:
`python3 tools/temas/confere_cores.py` (termina com erro se outra cor do mapa ficar parecida com essas duas, em qualquer tema).

## Varredura de fronteiras

`python3 tools/varredura.py HISTORY.json PASTA_FRAGS SAIDA` (frags = `work/data/android/frag_*.geojson` do passo 3; ~35 min, 4 processos) acha vazios, faixas, bolsões, piscas e saltos em todas as eras de −3100 a 1945 e grava `SAIDA.tsv`/`SAIDA.md`. O resultado triado fica em `docs/varredura-fronteiras.md`.

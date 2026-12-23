# Formato novo da História: como o piloto é montado

Contornos próprios por ano, tirados das fontes, sem as províncias de hoje. Tudo o que está em `docs/piloto-etapa1/` sai destes passos.
Entradas: `bash tools/fontes.sh` (Cliopatria, OHM, historical-basemaps, Natural Earth) em `$DL` (padrão `/home/user/work/dl`); arquivos de trabalho em `$PILOTO` (padrão `/home/user/pilot`), que é também a pasta em que os três primeiros passos rodam.

| Passo | Comando | O que faz |
|---|---|---|
| 1 | `python3 load.py` | separa a Cliopatria da janela (`eu.pkl`) |
| 2 | `python3 coast.py` | costa do Natural Earth (`land.pkl`) |
| 3 | `python3 wd.py` | rótulos em português do Wikidata (`names-wd.json`; a cópia usada está em `docs/piloto-etapa1/`) |
| 4 | `python3 entidades.py` | confere que `entidades.txt` cobre todos os nomes das quatro fontes |
| 5 | `python3 divergencias.py 10` | lista onde duas fontes discordam juntas da Cliopatria (base de `correcoes.py`) |
| 6 | `python3 monta.py eu2.json` | corrige, data, preenche, recorta na costa e mede a certeza (~2 min, 4 processos) |
| 6b | `python3 membros.py eu2.json eu3.json` | territórios menores dentro do Sacro Império, tirados do mapa atual |
| 7 | `python3 medidas.py antes=A.json depois=B.json` | terra sem dono, concordância com cada fonte, saltos |
| 8 | `python3 nomes.py nomes.json` | nome de cada entidade em cada ano |
| 8b | `python3 atributos.py eu3.json nomes.json atributos.json` | religião, governo, líder e bandeira de cada entidade, do que o app já tem conferido e de `atributos.txt` |
| 8c | `python3 vida.py eu3.json nomes.json` | compara a duração de cada Estado com o Wikidata |
| 8d | `python3 emenda.py eu3.json eu4.json` | leva até a fronteira de verdade os Estados que a janela cortava em linha reta |
| 8e | `python3 rotulos.py eu4.json nomes.json atributos.json hist2.json` | ficha de cada entidade: lugar do nome em cada ano, área, bandeira, a quem pertence, religião, governo e líder |
| 9 | `python3 pecas.py eu4.json pec.json` , `python3 linhas.py pec.json lin.json` e `EARCUT=.../earcut.js node pack-linhas.mjs lin.json hist2.bin` | corta em pedaços sem repetição, separa as fronteiras das cores (cada uma guardada uma vez, sem o que ficaria escondido, com os pontos que bastam para o globo de longe), triangula e empacota para o app (formato "PDM4"); `confere_pecas.py eu4.json hist2.bin` compara as áreas. `pack-tri.mjs` é o formato anterior ("PDMU"), sete vezes maior |
| 10 | `node harness.mjs hist2.bin GlobeRenderer.kt PASTA 1100 1200@22,41,3200` | desenha o mesmo arquivo com os shaders do app (ano@longitude,latitude,raio); use o `GlobeRenderer.kt` do branch `teste-formato2` |

`entidades.txt` é a peça central: uma linha por Estado ou povo, com o nome em cada fonte, o código do Wikidata e a quem pertencia em cada período.
`measure.py`, `pilot.py`, `render.py`, `hbcmp.py` e `triple.py` são as medições da primeira rodada. `pack2.py` grava o formato "PDM2", lido por `Shapes2.kt` da main, ainda desligado.

Blocos seguintes: `bloco2000/` (2000–2026, mundo inteiro), `bloco1975/` (1975–1999), `bloco1946/` (1946–1974), `bloco1919/` (1919–1945), `bloco1900/` (1900–1918), `bloco1870/` (1870–1899), `bloco1840/` (1840–1869), `bloco1815/` (1815–1839), `bloco1800/` (1800–1814), `bloco1789/` (1789–1799), `bloco1763/` (1763–1788), `bloco1750/` (1750–1762), `bloco1733/` (1733–1749), `bloco1715/` (1715–1732), `bloco1700/` (1700–1714), `bloco1683/` (1683–1699), `bloco1660/` (1660–1682), `bloco1650/` (1650–1659), `bloco1635/` (1635–1649), `bloco1618/` (1618–1634), `bloco1600/` (1600–1617), `bloco1575/` (1575–1599), `bloco1550/` (1550–1574), `bloco1525/` (1525–1549), `bloco1500/` (1500–1524) e `bloco1475/` (1475–1499), cada um emendado com o anterior. A partir de `bloco1919/` cada ano é uma divisão completa do mundo, sem o mapa de hoje por baixo.

As formas prontas ficam em `docs/blocoNOVO/formas.json.xz` (só no bloco mais antigo já publicado, com tudo até 2026): `xz -dc formas.json.xz > formas.json`. Em gzip o mesmo arquivo passava de 40 MB.

Ajudantes dos blocos, na raiz desta pasta: `lintadm.py` confere os nomes de província usados em `adm()` antes da divisão, `basegen.py` tira de `pontosNN.txt` a base do bloco anterior no tempo e `acerta_cid.py` passa para `cidNN.txt` as respostas da prova de cidades depois de revisadas uma a uma. Os caminhos `/home/user/bNN` são as pastas de trabalho. `porta.py` leva os scripts depurados de um bloco para o anterior; `testa.py` diz quem manda em cada cidade antes da emenda; `nomesde.py` lista os nomes em vigor num ano; `regera.sh` refaz a base e os pontos dos blocos ainda não montados; `pubdocs.sh` copia o bloco pronto para o repositório. `lintnomes.py` acha variáveis sem definição em `nomesNN.py`, `africaNN.py` e `zonasNN.py`; `lista_ano.py` lista os nomes em vigor num ano; `testacid.py` confere as cidades de prova na divisão do mundo, antes da emenda; `linha.py` diz quem governa um ponto ano a ano; `bordas.py` mostra com quem cada território faz fronteira. `lista_bloco.py` e `onde_nome.py` fazem a mesma lista antes da compactação e dizem onde está cada nome; `grade.py` desenha em letras quem governa cada ponto de uma janela, e `grade_fonte.py` faz o mesmo com as formas de uma fonte, para comparar. `estepe.py` refaz a estepe ao sul de Moscou (1400–1670) e é usado pelas emendas desde o bloco 1500–1524. `remenda.py` guarda as correções de lugar que valem em vários blocos (terra dada cedo demais a um governo), cada uma com área, anos e fonte; toda emenda o chama. `confronto.py bNN ANO` compara o mapa de um ano com a Cliopatria ponto a ponto, e `visiveis.py` lista os nomes que se veem num ano e, com `ilhas`, os pedaços cercados por terra de outros. `brasil.py` devolve aos povos indígenas o interior do Brasil até 1869, pelas datas das vilas em `brvilas.txt` (issue 76).

`reforma.py` corrige, em todos os blocos, a religião e as descrições que só valem desde um certo ano: as tabelas são `reforma.txt` (território, último ano da religião antiga, religião antiga, artigo) e `textos.txt` (território, primeiro ano do texto, texto de antes). É chamado por `finaliza.py`. Para conferir: `muda.py NN` lista os donos das cidades que mudam no bloco e `tempos.py bNN 'nome,lon,lat;…' ANO1 ANO2` mostra quem governava cada ponto ao longo dos anos. Se a segunda parte de `finaliza.py` parar no meio, `REUSA=1 ./faz.sh` retoma das formas já fechadas (`fin.pkl`).

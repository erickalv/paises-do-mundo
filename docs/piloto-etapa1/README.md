# Piloto da etapa 1, primeira rodada (22/dez/2026)

Europa (-12..45 E, 34..72 N), 1000–1300, só Cliopatria (CC BY 4.0). Scripts em `tools/formato2/` (`load.py` → `measure.py` → `pilot.py` → `render.py`). Resultado em `eu-1000-1300.json.gz` (dado de teste; **não está no app**).

## Medidas
- **1.484 formas únicas** cobrem os 301 anos (em média ~80 ativas por ano; só ~5 mudam de um ano para o outro).
- **126.761 pontos** depois de simplificar a 0,02° e quantizar a 0,01°: JSON de 1,5 MB, **192 KB comprimido** para toda a Europa em 301 anos. Referência: o pacote atual do mundo todo (840–2026) tem hist/ de 11 MB e history.json de 2,2 MB.
- **Sobreposição**: ~21–28% da área aparece em mais de uma forma no mesmo ano (um Estado dentro de outro maior, vassalos e membros de "Brythonic Kingdoms", etc.). Por isso o desenho usa **prioridade**: forma maior embaixo, menor em cima. Não foi preciso refazer a geometria ano a ano.

## Imagens
`p1066.png` e `p1200.png`: renderização simples (PIL, projeção não corrigida) só para ver que as formas fecham e que a ordem de prioridade funciona. Não é o harness WebGL.

## O que NÃO está feito ainda
Recorte pela costa, arestas compartilhadas, certeza por aresta, cruzamento com OHM e historical-basemaps, nomes/bandeiras/líderes/religião ligados às formas, leitura em Kotlin e teste no harness WebGL.

## Decisões desta rodada (registradas)
- Prioridade por área (maior embaixo) em vez de subtrair vizinhos: guarda cada forma uma única vez. Conservador: nada é apagado das fontes.
- Escopo do piloto limitado à Cliopatria porque ela já traz período (`FromYear`/`ToYear`) por forma, o que o formato novo exige.

# Segunda rodada (22/dez/2026): costa e cruzamento com hb e OHM

Scripts: `coast.py`, `hbcmp.py`, `triple.py`, `merge.py` em `tools/formato2/`. Resultado: `eu-merged.json.gz`, imagens `m1100.png` e `m1200.png`.

## O que as fontes mostram (Europa, janela -12..45 E, 34..72 N; % da terra da janela)
| Ano | Cliopatria deixa vazio | hb tem entidade nesse vazio | desse vazio, OHM também cobre |
|---|---|---|---|
| 1000 | 37,0% | 35,1% | 2,9% |
| 1100 | 26,9% | 23,6% | 12,3% |
| 1200 | 20,7% | 17,4% | 11,8% |
| 1300 | 17,7% | 15,3% | 10,5% |

A Cliopatria não cobre o norte e o leste (sámis, povos fino-úgricos, Rus', cumanos, Khazares, etc.). O historical-basemaps preenche quase tudo, mas **quase sempre sozinho**: só ~3–12% é confirmado também pelo OHM. O OHM sozinho acrescenta só ~1–2%.
Terra sem forma nenhuma e forma no mar: forma no mar é pequena (~16–19 graus²) e some com o recorte pela costa; o recorte está no `merge.py` para as formas do hb e ainda não para as da Cliopatria.

## Decisão desta rodada (conservadora, a pedido do Erick)
Fonte única não vira "fato": as áreas que só o hb nomeia entram com **certeza baixa** (`c=0`) e são desenhadas em tom claro com borda solta, **por baixo** das formas certas (`c=2`, Cliopatria). Só preenchem terra que a Cliopatria **nunca** cobre durante o intervalo da validade do mapa do hb. Resultado: 1.484 formas certas + 109 de certeza baixa, 144 mil pontos, **227 KB comprimidos** para Europa 1000–1300.
Registrado em `docs/decisoes/2026-12-22-hb-fonte-unica.md`.

## Ainda por fazer no piloto
Arestas compartilhadas e certeza por aresta (hoje a certeza é por forma), recorte das formas da Cliopatria pela costa, uso do OHM para elevar a certeza das áreas do hb, ligação com nomes/bandeiras/líderes/religião, e leitura em Kotlin com chave de compatibilidade.

## Arestas compartilhadas: resultado do experimento (22/dez)
Teste em 1100 e 1200 (`tools/formato2/arcs.py`, biblioteca `topojson` 2.2): depois de resolver as sobreposições por prioridade, os 104–107 Estados do ano deram ~5.700–6.350 pontos como contornos independentes e **~8.100–8.300 pontos em 1.540–1.590 arcos** com arestas compartilhadas. Ou seja, **não ficou mais leve**: as bordas da Cliopatria entre vizinhos não coincidem vértice a vértice, então a topologia cria muitos arcos curtos (frestas e sobras).
**Decisão** (regra do plano: se não for mais leve nem mais fiel, voltar para contornos independentes com "snap" nas junções): o piloto fica com **contornos independentes + prioridade de desenho**, e a certeza por forma. A topologia compartilhada fica como otimização opcional, só depois de um passo de "snap" que alinhe os vértices de vizinhos; o registro está em `docs/decisoes/2026-12-22-arestas.md`.

## Harness WebGL2 (22/dez)
`tools/formato2/harness.mjs DADOS.json GlobeRenderer.kt PASTA 1100 1200` extrai os shaders de preenchimento e de linha **direto do app** (`VS_FILL`, `FS_FILL`, `VS_LINE`, `FS_LINE`), triangula as formas e desenha o globo no Chrome headless. Imagens: `webgl-1100.png`, `webgl-1200.png` (tracejado = certeza baixa).
- Preparo (triangulação de 1.593 formas): ~0,8 s no computador da nuvem; desenho de um ano (~106 formas): 12–29 ms em renderização por software (SwiftShader). Não é o tempo no celular.
- A coordenada em 1/100 de grau é a mesma que o shader do app já lê, então o dado pode ir direto para a GPU.

## Nomes ligados às formas (22/dez)
- Ligar pelo mapa atual (a área de cada forma contra as unidades de hoje) **não serve**: erra (ex.: Fatímidas viram "Reino Hamádida") e deixa 1/3 sem nome.
- Melhor: o código Wikidata que a Cliopatria traz em cada forma. Rótulo em português do Wikidata (`wd.py`, resultado em `names-wd.json`): **208 de 253 nomes**; os 45 sem rótulo estão em `sem-rotulo.json` (a traduzir com conferência; não invento).
- `apply.py` gera `eu-named.json.gz`: 640 formas com um nome que o app **já usa** (religião, bandeira e líderes podem vir direto), 724 com nome novo em português (precisam de regra de religião e conferência de bandeira/líder) e 229 sem nome em português.
- Os rótulos do Wikidata precisam de revisão (ex.: "County of Berga" → "Berga"; "Old Kingdom of Norway" → "Noruega").

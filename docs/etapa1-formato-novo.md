# Etapa 1: desenho técnico do formato novo (PROPOSTA para o Erick aprovar)

Status: desenho APROVADO pelo Erick em 19/dez/2026 (início da execução só quando ele mandar). Nada implementado. A revisão completa está **parada por pedido do Erick**; isto só descreve como a etapa 1 seria feita.

## O problema
Hoje cada ano é montado sobre as **províncias atuais** (admin-1 do Natural Earth, divididas por `split_regions.py`): `hist_overlay.py` pinta cada província com o dono do ano, e cortes "cut" (`tools/hist-shapes/`) abrem exceções. Por isso o formato dos países de hoje vaza para o passado.

## Proposta
1. **Camada de geometria própria por ano**: para cada ano (ou época) guardar polígonos por Estado/território, vindos direto das fontes (Cliopatria, OHM, historical-basemaps), com a fonte e a licença anotadas por polígono. As províncias atuais deixam de ser a unidade de desenho e servem só como base de recorte da costa.
2. **Costa**: recortar cada polígono pela costa de Natural Earth (e, em eras antigas, pela costa de hb), para não haver mar pintado nem terra sem dono.
3. **Incerteza**: cada polígono ou aresta leva um nível de certeza (conferido por 2+ fontes / fonte única / aproximado). Aproximado é desenhado como linha mais solta (tracejada ou difusa).
4a. **Formas únicas, ano = lista de ids**: cada forma tem id, período (y0..y1), nome, tipo, dono e certeza, e é guardada **uma vez**; o ano é só a lista de ids ativos em 31/dez. Forma que não muda não é repetida a cada ano, o que evita o crescimento do pacote. Triangulação e índice por ano ficam num pacote novo (`hist2/`), lido por `Data.kt` e desenhado por `GlobeRenderer.kt`. Anos ainda não revisados seguem no formato antigo; o app aceita os dois lado a lado até a etapa 8.
4. **Continuidade entre anos**: polígonos mantêm identidade (id do território) entre anos para o app poder animar e seguir um território; mudanças de fronteira geram versões novas do mesmo id.
5. **Compactação**: o pacote atual (`pack-assets.mjs`, 16 bits) continua; meta de tamanho a definir no piloto (hoje hist/ ≈ 11 MB e history.json ≈ 2,2 MB).

## Piloto
Europa, 1000–1300, em formato novo, lado a lado com o atual:
- números: área sem dono, saltos ano a ano e divergências com cada fonte, antes e depois;
- tamanho dos arquivos e tempo de abertura;
- imagens do **harness WebGL2** (Chrome headless, mesmos shaders e assets) mostrando antes e depois.

## Sem o celular (pedido do Erick, ausência a partir de quarta)
Como o Xiaomi não ficará conectado:
- a etapa 1 gera os dados e valida **só no harness WebGL**;
- o trecho Kotlin que lê o formato novo é escrito com **chave de compatibilidade**: o app continua lendo o formato atual por padrão e só usa o novo quando o asset novo existir;
- **nada do formato novo vai para o APK de produção** sem teste no celular; o que for publicado antes disso fica como dado extra, desligado;
- testes no Xiaomi ficam listados em `docs/testes-pendentes-xiaomi.md` para a volta dele.

## Riscos e decisões que tomo sozinho (registradas em `docs/decisoes/`)
- Fontes discordam do contorno: vale a que 2+ fontes independentes apoiam; na dúvida, o traçado menor ou linha solta.
- Tamanho do app cresce demais: reduzir detalhe (simplificação) por era, nunca apagar território.
- Quebra de formato: manter o formato atual funcionando até o piloto ser aprovado.

## O que o Erick precisa aprovar
Esta proposta (polígonos próprios por ano, incerteza como linha solta, chave de compatibilidade) e o piloto Europa 1000–1300 como primeiro passo.

## Pontos de decisão do piloto
- Tamanho: medir contra os assets atuais (hist/ ≈ 11 MB e history.json ≈ 2,2 MB) e fixar a meta depois.
- Risco principal: custo de desenho no OpenGL com muitas formas e a leitura em Kotlin, que exigem `/code-review` e auditoria de acessibilidade.
- Saída da etapa: piloto no harness, medida de tamanho e tempo de abertura e o texto do método.

## Melhoria incorporada ao desenho (arestas compartilhadas)
Em vez de cada forma guardar seu contorno inteiro, os contornos são guardados como **arestas compartilhadas** (estilo TopoJSON): a fronteira entre dois Estados vizinhos é uma só linha usada pelos dois. Evita frestas e sobreposições entre vizinhos (hoje a fonte de pedaços soltos e "slivers") e permite marcar a **certeza por aresta**, que é o que desenha a linha solta só no trecho incerto. O piloto mede se isso é mais leve e mais fiel que contornos independentes; se não for, volta a contornos independentes com a regra de "snap" nas junções.

## Ajustes adicionais (de `docs/etapa1-formato.md`, mesma etapa)
- Cada forma tem `dono` (vassalo, colônia, protetorado) e `controle` (de fato ou disputado): "Disputado (controlado por X)" vira atributo, não forma duplicada.
- Quando a fronteira muda nasce uma forma nova ligada à anterior por `predecessor`, para nome, bandeira, líderes e religião acompanharem (etapa 7).
- Este documento e `etapa1-formato.md` descrevem a mesma etapa; em caso de divergência vale este, e o outro deve ser fundido aqui antes de começar.

(Fusão feita em 22/dez: o conteúdo de `etapa1-formato.md` já está acima e o arquivo foi removido.)

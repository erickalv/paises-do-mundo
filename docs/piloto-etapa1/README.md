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

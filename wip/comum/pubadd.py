p='/home/user/paises-do-mundo/tools/formato2/README.md'; L=open(p).read().split('\n')
i=next(k for k,l in enumerate(L) if l.startswith('`nasce.txt` diz'))
if not any('guardado.py' in l for l in L):
    L[i+1:i+1]=['','`pedacos.py bNN ANO…` lista cada pedaço solto de cada território, com os anos: ache nele a terra que ficou com o dono errado.','','`guardado.py` guarda as contas de geometria já feitas (`guardado.db`, fora do repositório). `finaliza.py` só refaz o que mudou; sem o arquivo, refaz tudo e dá o mesmo resultado. `vigia.sh PASTA COMANDO` encerra o comando antes de faltar memória, para outra etapa em curso não morrer.']
    open(p,'w').write('\n'.join(L))

L=open(p).read().split('\n')
if not any('compara.py' in l for l in L):
    i=next(k for k,l in enumerate(L) if l.startswith('`pedacos.py'))
    L[i+1:i+1]=['','`compara.py bAA bBB ANO…` mostra tudo o que mudou de dono entre as montagens de dois blocos, num ponto a cada 0,2°. Rode depois de cada emenda, com anos já publicados: só pode aparecer o que foi mudado de propósito. `formas_em.py bNN LON LAT ANO…` lista as formas empilhadas num ponto, com a origem de cada uma; `pontos_em.py bNN lon,lat,ano…` diz quem governa cada ponto.']
    open(p,'w').write('\n'.join(L))

L=open(p).read().split('\n')
if not any('nomesdobro.py' in l for l in L):
    i=next(k for k,l in enumerate(L) if l.startswith('`compara.py'))
    L[i+1:i+1]=['','`antes.py NN ANO` (antes da emenda) e `fundacao.py bNN ANO1 ANO2` (depois da montagem) apontam nomes que aparecem antes do ano de fundação que o artigo dá na ficha: confira um a um e escreva a regra em `nasce.txt` (a terra passa ao vizinho) ou `funda.txt` (muda o nome). `nomesdobro.py bNN ANO1 ANO2` aponta o mesmo governo com dois governantes no mesmo ano. `prepara.sh` prepara e ensaia uma sequência de blocos.']
    open(p,'w').write('\n'.join(L))

L=open(p).read().split('\n')
if not any('anacro.py' in l for l in L):
    i=next(k for k,l in enumerate(L) if l.startswith('`antes.py NN ANO`'))
    L[i+1:i+1]=['','`anacro.py bNN ANO bMM ANO2` faz a mesma busca logo depois da emenda, com os nomes que o app mostraria, e lista o que entrou e o que saiu em relação ao bloco mais novo: leia inteiro antes de montar.','','`ducados.py` desenha a Alemanha por ducados até 1137 e tira de lá os condados ainda não fundados; é chamado por `remenda.py`. `lintadm.py arq.py…` confere os nomes de província antes da divisão.']
    open(p,'w').write('\n'.join(L))

L=open(p).read().split('\n')
if not any('soltos.py' in l for l in L):
    i=next(k for k,l in enumerate(L) if l.startswith('`pedacos.py'))
    L[i+1:i+1]=['','`soltos.py bNN ANO…` faz o mesmo para os pedaços menores que a grade de `pedacos.py`. Rode os dois em toda emenda, no primeiro ano do bloco e em anos já publicados. `norte.py` traz o traçado da Finlândia, da Lapônia, da Carélia e da Irlanda gaélica. `formas_json.py bNN lon lat ANO…` diz que formas cobrem um ponto na montagem pronta, com pouca memória. `semficha.py bNN bMM` aponta nome sem ficha antes da emenda, e `faixa_prim.sh BLOCO…` faz a divisão de vários blocos em fila.']
    open(p,'w').write('\n'.join(L))

L=open(p).read().split('\n')
if not any('faixas.py' in l for l in L):
    i=next(k for k,l in enumerate(L) if l.startswith('`soltos.py'))
    L[i+1:i+1]=['','`faixas.py bNN` aplica `faixas.txt` no arquivo de fichas, depois da montagem: a descrição que cita um governante ou um fato de poucos anos só aparece nesses anos. Território novo com descrição assim ganha uma linha em `faixas.txt`.']
    open(p,'w').write('\n'.join(L))

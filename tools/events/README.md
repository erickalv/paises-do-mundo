# Eventos da História (assets/events.json)

Campos: `n` nome, `y` ano (negativo = a.C.), `lat`/`lon`, `k` tipo (pol, mil, dip, soc, dis), `w` artigo da Wikipedia
(`pt:Título` ou `en:Title`, aberto no cartão do evento), `p` em quantas Wikipedias o evento tem artigo (importância), `pl` lugar.

Eventos locais vêm do Wikidata (critério conservador, ver `process.py`): um só ano com precisão de ano ou melhor,
nome em português, lugar próprio (P625) ou do local (P276; país = capital); capital do país só para eventos políticos;
pontos grosseiros (0,1° ou pior) ficam de fora.

    python3 fetch.py Q178561 35 battle    # classe do Wikidata, mínimo de Wikipedias, nome -> raw_battle.json (WDQS: 1 consulta/min)
    python3 ents.py                       # baixa as entidades (cache em ents/)
    python3 process.py                    # -> local.json (junta-se depois aos 126 eventos gerais conferidos à mão)

Classes usadas: golpe Q45382 (10), impeachment Q480498 (5), eleição geral Q1076105 (30), eleição presidencial Q858439 (25),
referendo Q43109 (15), batalha Q178561 (35), revolução Q10931 (15), tratado Q131569 (25), massacre Q3199915 (35),
atentado Q2223653 (25), terremoto Q7944 (25), assassinato Q3882219 (12), declaração de independência Q1464916 (8),
protesto Q273120 (25), genocídio Q41207 (25), cerco Q188055 (45), rebelião Q124734 (25), desastre Q8065 (30),
pandemia Q12184 (15), erupção Q7692360 (25), ciclone Q8092 (30).

## Batalhas do HCED (17/dez/2026)
+515 eventos "mil" (events.json: 1268 -> 1783). Fonte: HCED (Harvard Dataverse, doi:10.7910/DVN/6ZFC0V, CC0) casada com Wikidata (batalhas com >=8 Wikipedias, consulta em wd-batalhas-query.py, CC0): mesmo nome (en), ano +-1 ano e <=1,5 grau; só entram as com artigo na Wikipedia em português; sem duplicar eventos "mil" a <1 grau e +-1 ano. Faltam ~100 itens que levaram 429 na busca de títulos e batalhas sem página em pt.

## Marcos nacionais (regra do Erick, 18/dez)
Detalhe baixo = só eventos de impacto internacional (p alto). Marcos nacionais ou regionais (Inconfidência Mineira etc.) ficam na faixa de detalhe alto: p entre 18 e 24 (aparecem nos níveis "Muitos" e "Todos"), sem sobrecarregar. Eventos do Brasil conferidos pelo título do artigo na pt.wikipedia (Wikidata). Listas por país: seguir a mesma regra.

## Cartões em português (#59)

Depois de gerar events.json ou routes.json, rode `python3 tools/events/apply_pt.py`: troca o link em inglês pelo artigo em português
quando existe (`pt-titles.json`, do Wikidata) e, quando não existe, grava em `t` o resumo em português escrito a partir do artigo
em inglês (`resumos-pt.json`). O cartão do app nunca mostra o texto em inglês.

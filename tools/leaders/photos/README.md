# Fotos e artigos dos líderes

Liga cada trecho de líder de `leaders.json` ("l" líder de fato, "h" chefe de Estado) a uma pessoa do Wikidata,
de forma conservadora, e grava em `../people.json` ("Nome|ano0|ano1" -> "arquivo do Commons|pt:Título ou en:Title|Qid").
`../add_photos.py` (chamado no fim de `gen-hist-leaders.py`) copia isso para `leaders.json` como "lp"/"hp".

Rodar numa pasta de trabalho (cria `cand/` e `cand2/` ali); o WDQS aceita ~1 consulta por minuto, por isso cada lote espera:

    python3 tools/leaders/photos/sparqlmatch.py   # nomes exatos (rótulo/alias em pt, en, es, fr, de, it) -> cand/
    python3 tools/leaders/photos/decide.py        # 1ª decisão -> people.json
    python3 tools/leaders/photos/pass2.py         # quem sobrou: "Nome de/do/da País" (ex. "Pedro II do Brasil") -> cand2/
    python3 tools/leaders/photos/decide.py        # decisão final
    python3 tools/leaders/add_photos.py

Regra (decide.py): só vale se houver exatamente UM humano com esse nome que estava vivo no início do trecho, tinha
no máximo 90 anos e ocupou algum cargo ou título nobre (P39/P97) em datas que cruzam o trecho (±1 ano). Ambíguo ou
sem candidato fica vazio. add_photos.py descarta imagens que não são retrato (moedas, selos, túmulos, assinaturas...).
A action API da Wikimedia dá 429 nesta rede; por isso tudo passa pelo WDQS (POST).

Terceira passada (11/dez/2026, issue #12): `pass3.py` (cand3/) e `decide3.py LEADERS.json` para os trechos ainda sem retrato.
Aceita quem tem cargo ou título (P39/P97) mesmo sem datas, e na Antiguidade quem só tem morte ou floruit (P1317) compatível
com o trecho; continua exigindo um único candidato. Só acrescenta ao people.json.

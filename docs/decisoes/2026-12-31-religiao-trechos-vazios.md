# 2026-12-31: religião dos trechos que estavam vazios no mapa novo (1000–2026)
**Pedido:** preencher os 248 trechos sem religião só com fonte segura e deixar o resto vazio.

**Regra do app:** a religião do Estado (oficial ou do governante; a da maioria, se laico). Terra governada de fora: a maioria local, e nas Américas a da metrópole. Terra ocupada: a do país a que pertencia. As regras, uma por linha, estão no fim de `tools/religion/rules-novo.txt`; `python3 tools/formato2/relgap.py --grava` as aplica.

## Preenchido (113 trechos de ano e nome)
- **Ocupações, guarnições e revoltas** (a maior parte): a religião do país a que a terra pertencia, já registrada no app.
- **Sacro Império na Reforma:** católico até o ano em que o governante ou a cidade muda. Rothenburg 1544, Brunsvique 1528, Oettingen 1522 (divisão), Hohenlohe 1551–1556, Palatinado 1556, Minden 1582, Três Ligas 1526 (artigos de Ilanz).
- **Ghúridas:** religião antiga até 1010, islã sunita desde 1011. **Baltistão:** budista até 1373. **Bastar:** hinduísta de 1023 a 1323 (Chindaka Naga). **Cachar:** religiões tradicionais até 1519, hinduísta desde a conversão de 1790. **Cherokees e vizinhos:** religiões tradicionais até 1837 (cerca de 800 membros de igrejas em 1838).
- **Estado dos Alauítas:** xiita (173 mil alauítas em cerca de 246 mil habitantes em 1923). **Trácia Ocidental** em 1919–1920: ortodoxa.

## Vazio de propósito
- **Religião sem categoria no app:** Bargauatas, drusos, jainas (Ganga Ocidental), Igreja do Oriente (Naimanes), Chan Santa Cruz, Taiping.
- **Conversão em curso, data incerta, ou governante de uma religião e povo de outra:** Jolof, Nupe, Kénédougou, Ternate antes do sultanato, Jambi, Palembang, Pagaruyung, Ennarea, Cachar de 1520 a 1789, Noruega dos jarls (Érico batizado, povo não).
- **Bósnia e Albânia medievais:** entre Roma, Constantinopla e a Igreja Bósnia.
- **Reforma em curso ou população dividida:** Estrasburgo, Lingen, condados da Frísia, Orange, Osnabrück.
- **África colonial, bantustões e revoltas:** o app deixa a África colonial inteira sem religião; seguem a mesma regra. **Colônia dos Estreitos:** nenhuma maioria (chineses 49% em 1901). **Mengjiang, Rio Vermelho, Cabo Bretão:** sem dado.
- **Sem moradores:** Nova Zelândia antes dos maoris, São Tomás e São João.

## Erro achado no caminho
**América Russa** aparecia como protestante, porque a regra das colônias inglesas a pegava. Passa a religiões tradicionais: em toda a história da colônia houve de 500 a 812 russos, contra cerca de 40 mil nativos (Wikipedia, "Russian America").

**Pendente do Erick?** Não.

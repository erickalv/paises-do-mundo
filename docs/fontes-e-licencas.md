# Fontes de dados e licenças (Etapa 0 da Grande Revisão)

Registro vivo. Regra: **nenhum traçado entra no app sem a fonte e a licença anotadas aqui**. "A confirmar" = ainda não conferido na página oficial; só passa a "ok" depois da conferência, com data.

| Fonte | Uso no projeto | Licença | Estado |
|---|---|---|---|
| Cliopatria (Seshat) | Formas de Estados 3400 a.C.–2024 | CC BY 4.0 (Zenodo 13363121) | ok (16/dez), crédito na tela Sobre |
| historical-basemaps (aourednik) | Mapas por época até -123.000 | **GPL-3.0** (LICENSE do repositório; o README não dá licença separada para os dados). Copyleft forte: redistribuir as geometrias no app pode obrigar a distribuir o app sob GPL-3.0 | **RISCO, conferido 19/dez.** Decidir antes do open source: app em GPL-3.0, só usar como conferência, ou pedir licença dupla ao autor |
| OpenHistoricalMap | Formas e datas editadas pela comunidade | **CC0** por padrão; itens com tag `license=*` podem ser CC BY ou CC BY-SA (página de copyright do site, 19/dez) | ok; filtrar itens `license=CC BY-SA`; atribuição pedida |
| Natural Earth | Costas e base moderna | Domínio público | ok |
| Wikipedia, mapas detalhados de guerra (módulos "detailed map") | Quem controla cada cidade, bloco 2000–2026 | CC BY-SA 4.0 (compatível com GPL-3.0) | ok (22/dez); versões exatas em `docs/bloco2000/revisoes-wikipedia.json` |
| Wikimedia Commons, "South Africa & South West Africa Bantustans Map.svg", de DrRandomFactor | Contornos de Transkei, Bophuthatswana, Venda e Ciskei, bloco 1975–1999 | CC BY-SA 4.0 (compatível com GPL-3.0) | ok (22/dez); medidas em `tools/formato2/bloco1975/bantustoes.py` |
| Wikipedia (artigos) e Wikidata | Datas de controle e coordenadas das cidades, bloco 1975–1999 | fatos; textos não copiados; Wikidata CC0 | ok (22/dez); versões em `docs/bloco1975/artigos-wikipedia.json` |
| Wikipedia (artigos) e Wikidata | Datas de controle e coordenadas das cidades, bloco 1946–1974 | fatos; textos não copiados; Wikidata CC0 | ok (22/dez); versões em `docs/bloco1946/artigos-wikipedia.json` |
| OpenHistoricalMap, 51 relações | Zonas de ocupação, protetorados e fronteiras antigas, bloco 1946–1974 | CC0 (nenhuma tem `license=*`) | ok (22/dez); ids e formas em `tools/formato2/bloco1946/ohm-formas.json` |
| OpenHistoricalMap, 476 relações | Fronteiras do bloco 1919–1945 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); ids em `docs/bloco1919/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades das zonas de guerra, bloco 1919–1945 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1919/gaz/cidades.csv`; crédito a pôr na tela Sobre |
| Wikipedia (artigos) | Datas de tomada e libertação das cidades, líderes e situação dos territórios, bloco 1919–1945 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 356 relações | Fronteiras do bloco 1900–1918 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); ids em `docs/bloco1900/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades das zonas de guerra, bloco 1900–1918 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1900/gaz/cidades.csv`; crédito a pôr na tela Sobre |
| Cliopatria | Bali, Wadai, Bukhara e Négede, bloco 1900–1918 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Datas de ocupação das cidades, líderes e situação dos territórios, bloco 1900–1918 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 413 relações | Fronteiras do bloco 1870–1899 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1870/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1870–1899 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1870/gaz/` |
| Cliopatria | Négede, Jabal Shammar, Reino Merina e Bulgária de 1878–1884, bloco 1870–1899 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1870–1899 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 437 relações | Fronteiras do bloco 1840–1869 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1840/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1840–1869 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1840/gaz/` |
| Cliopatria | Négede, Jabal Shammar, Reino Merina, Império Sikh e imamato do Cáucaso, bloco 1840–1869 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1840–1869 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 534 relações | Fronteiras do bloco 1815–1839 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1815/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1815–1839 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1815/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes35.py` e `africa35.py`), bloco 1815–1839 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1815–1839 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 631 relações | Fronteiras do bloco 1800–1814 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1800/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1800–1814 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1800/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes36.py` e `africa36.py`), bloco 1800–1814 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1800–1814 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 484 relações | Fronteiras do bloco 1789–1799 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1789/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1789–1799 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1789/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes37.py` e `africa37.py`), bloco 1789–1799 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1789–1799 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 481 relações | Fronteiras do bloco 1763–1788 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1763/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1763–1788 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1763/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes38.py` e `africa38.py`), bloco 1763–1788 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1763–1788 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 477 relações | Fronteiras do bloco 1750–1762 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1750/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1750–1762 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1750/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes39.py` e `africa39.py`), bloco 1750–1762 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1750–1762 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 331 relações | Fronteiras do bloco 1733–1749 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (22/dez); lista em `docs/bloco1733/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1733–1749 | CC BY 4.0 | ok (22/dez); só as usadas, em `tools/formato2/bloco1733/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes40.py` e `africa40.py`), bloco 1733–1749 | CC BY 4.0 | ok (22/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1733–1749 | fatos; textos não copiados | ok (22/dez) |
| OpenHistoricalMap, 331 relações | Fronteiras do bloco 1715–1732 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1715/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1715–1732 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1715/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes41.py` e `africa41.py`), bloco 1715–1732 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1715–1732 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 332 relações | Fronteiras do bloco 1700–1714 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1700/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1700–1714 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1700/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes42.py` e `africa42.py`), bloco 1700–1714 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1700–1714 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 300 relações | Fronteiras do bloco 1683–1699 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1683/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1683–1699 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1683/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes43.py` e `africa43.py`), bloco 1683–1699 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1683–1699 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 336 relações | Fronteiras do bloco 1660–1682 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1660/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1660–1682 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1660/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes44.py` e `africa44.py`), bloco 1660–1682 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1660–1682 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 335 relações | Fronteiras do bloco 1650–1659 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1650/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1650–1659 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1650/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes45.py` e `africa45.py`), bloco 1650–1659 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1650–1659 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 280 relações | Fronteiras do bloco 1635–1649 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1635/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1635–1649 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1635/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes46.py` e `africa46.py`), bloco 1635–1649 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1635–1649 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 280 relações | Fronteiras do bloco 1618–1634 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1618/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1618–1634 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1618/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes47.py` e `africa47.py`), bloco 1618–1634 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1618–1634 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 280 relações | Fronteiras do bloco 1600–1617 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1600/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1600–1617 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1600/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes48.py` e `africa48.py`), bloco 1600–1617 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1600–1617 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 337 relações | Fronteiras do bloco 1575–1599 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1575/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1575–1599 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1575/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes49.py` e `africa49.py`), bloco 1575–1599 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1575–1599 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 337 relações | Fronteiras do bloco 1550–1574 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1550/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1550–1574 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1550/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes50.py` e `africa50.py`), bloco 1550–1574 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1550–1574 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 338 relações | Fronteiras do bloco 1525–1549 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1525/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1525–1549 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1525/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes51.py` e `africa51.py`), bloco 1525–1549 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1525–1549 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 338 relações | Fronteiras do bloco 1500–1524 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1500/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1500–1524 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1500/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes52.py` e `africa52.py`), bloco 1500–1524 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1500–1524 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 276 relações | Fronteiras do bloco 1475–1499 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1475/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1475–1499 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1475/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes53.py` e `africa53.py`), bloco 1475–1499 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1475–1499 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 276 relações | Fronteiras do bloco 1450–1474 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1450/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1450–1474 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1450/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes54.py` e `africa54.py`), bloco 1450–1474 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1450–1474 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 276 relações | Fronteiras do bloco 1425–1449 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1425/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1425–1449 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1425/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes55.py` e `africa55.py`), bloco 1425–1449 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1425–1449 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 276 relações | Fronteiras do bloco 1400–1424 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1400/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1400–1424 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1400/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes56.py` e `africa56.py`), bloco 1400–1424 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1400–1424 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 195 relações | Fronteiras do bloco 1375–1399 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1375/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1375–1399 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1375/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes57.py` e `africa57.py`), bloco 1375–1399 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1375–1399 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 195 relações | Fronteiras do bloco 1350–1374 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1350/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1350–1374 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1350/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes58.py` e `africa58.py`), bloco 1350–1374 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1350–1374 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 195 relações | Fronteiras do bloco 1325–1349 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1325/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1325–1349 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1325/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes59.py` e `africa59.py`), bloco 1325–1349 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1325–1349 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 195 relações | Fronteiras do bloco 1300–1324 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1300/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1300–1324 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1300/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes60.py` e `africa60.py`), bloco 1300–1324 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1300–1324 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 204 relações | Fronteiras do bloco 1275–1299 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1275/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1275–1299 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1275/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes61.py` e `africa61.py`), bloco 1275–1299 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1275–1299 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 204 relações | Fronteiras do bloco 1250–1274 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1250/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1250–1274 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1250/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes62.py` e `africa62.py`), bloco 1250–1274 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1250–1274 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 204 relações | Fronteiras do bloco 1225–1249 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1225/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1225–1249 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1225/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes63.py` e `africa63.py`), bloco 1225–1249 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1225–1249 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 204 relações | Fronteiras do bloco 1200–1224 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1200/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1200–1224 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1200/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes64.py` e `africa64.py`), bloco 1200–1224 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1200–1224 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 138 relações | Fronteiras do bloco 1175–1199 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1175/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1175–1199 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1175/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes65.py` e `africa65.py`), bloco 1175–1199 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1175–1199 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 138 relações | Fronteiras do bloco 1150–1174 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1150/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1150–1174 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1150/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes66.py` e `africa66.py`), bloco 1150–1174 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1150–1174 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 138 relações | Fronteiras do bloco 1125–1149 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1125/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1125–1149 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1125/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes67.py` e `africa67.py`), bloco 1125–1149 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1125–1149 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 138 relações | Fronteiras do bloco 1100–1124 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1100/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1100–1124 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1100/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes68.py` e `africa68.py`), bloco 1100–1124 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1100–1124 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 136 relações | Fronteiras do bloco 1075–1099 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1075/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1075–1099 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1075/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes69.py` e `africa69.py`), bloco 1075–1099 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1075–1099 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 136 relações | Fronteiras do bloco 1050–1074 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1050/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1050–1074 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1050/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes70.py` e `africa70.py`), bloco 1050–1074 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1050–1074 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 136 relações | Fronteiras do bloco 1025–1049 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1025/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1025–1049 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1025/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes71.py` e `africa71.py`), bloco 1025–1049 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1025–1049 | fatos; textos não copiados | ok (23/dez) |
| OpenHistoricalMap, 136 relações | Fronteiras do bloco 1000–1024 onde a linha da época não é a de hoje | CC0 (nenhuma tem outra `license=*`) | ok (23/dez); lista em `docs/bloco1000/ohm-usadas.json` |
| GeoNames (cities1000) | Coordenadas das cidades dos reinos e das zonas de guerra, bloco 1000–1024 | CC BY 4.0 | ok (23/dez); só as usadas, em `tools/formato2/bloco1000/gaz/` |
| Cliopatria | Reinos sem fronteira no OpenHistoricalMap (os nomes estão nas chamadas `cl(...)` de `nomes72.py` e `africa72.py`), bloco 1000–1024 | CC BY 4.0 | ok (23/dez) |
| Wikipedia (artigos) | Cidades de cada reino, datas, líderes e situação dos territórios, bloco 1000–1024 | fatos; textos não copiados | ok (23/dez) |
| Cliopatria | Três Distritos (China, 1946–1948) | CC BY 4.0 | ok (22/dez) |
| Wikipedia / Wikidata | Datas, nomes, governo, religião, líderes | CC BY-SA / CC0 | ok, créditos |
| REIGN | Líderes modernos | **sem licença nos dados** (o MIT do repo é do template do site; sem atualização desde ago/2021) | uso arriscado: só conferência; fatos confirmados em Wikipedia/Wikidata; pedir permissão ao OEF |
| Archigos | Líderes 1875–2004 | sem licença formal; autor pede citação (Goemans, Gleditsch & Chiozza, JPR 46(2), 2009) | só conferência e citação; escrever aos autores |
| HCED (Harvard Dataverse) | Batalhas | CC0 | ok (16/dez) |
| Pleiades | Lugares antigos | CC BY | ok (16/dez), não conferido em detalhe |
| GPlates / EarthByte | Continentes pré-históricos | CC BY 3.0 | confirmar por conjunto |
| CShapes 2.0 | Só conferência | CC BY-NC 4.0 | **não embutir** se houver monetização |
| David Rumsey, OldMapsOnline, TimeMap, Geacron | Só conferência visual | restritas | **nunca embutir** |
| CBDB, UNESCO whc001, Chronas, PastVu | — | restritas ou sem licença clara | **fora** |

Detalhes da pesquisa de 16/dez: `docs/` do projeto e `fontes-licencas-apps-inspiracao.md`.

## Pendências desta etapa
1. ~~Confirmar licença do hb, OHM, REIGN e Archigos~~ feito em 19/dez pelo laptop (leitura dos textos oficiais, não é parecer jurídico). Resta decidir o caso do hb (GPL-3.0).
2. Registrar, **por traçado**, a fonte e a licença (tabela por arquivo em `tools/hist-shapes/`).
3. Escolher a licença do app (LICENSE) levando em conta licenças com "compartilhar igual" (CC BY-SA, GPL).

## Decisão de licença do app (Erick, 19/dez/2026)
App **gratuito e aberto**, licenciado em **GPL-3.0** (arquivo `LICENSE` na raiz). Isso permite embutir as geometrias do historical-basemaps (GPL-3.0).
Consequências a cuidar na revisão:
- Só entram dados compatíveis com GPL-3.0: CC0, domínio público, CC BY 4.0, CC BY-SA 4.0. **Não** CC BY-NC (CShapes, Rumsey, CBDB) nem CC BY-SA 3.0.
- O README cita o OHM como ODbL, e o site dele diz CC0 por padrão (itens com `license=` próprio): conferir qual vale por elemento antes de publicar.
- Tela "Sobre" do app deve avisar a licença e apontar o repositório (a fazer, mudança em Kotlin).

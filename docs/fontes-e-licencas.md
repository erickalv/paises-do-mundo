# Fontes de dados e licenças (Etapa 0 da Grande Revisão)

Registro vivo. Regra: **nenhum traçado entra no app sem a fonte e a licença anotadas aqui**. "A confirmar" = ainda não conferido na página oficial; só passa a "ok" depois da conferência, com data.

| Fonte | Uso no projeto | Licença | Estado |
|---|---|---|---|
| Cliopatria (Seshat) | Formas de Estados 3400 a.C.–2024 | CC BY 4.0 (Zenodo 13363121) | ok (16/dez), crédito na tela Sobre |
| historical-basemaps (aourednik) | Mapas por época até -123.000 | a confirmar (o repositório não pôde ser lido da nuvem em 19/dez; a memória do projeto indica GPL-3.0) | **a confirmar antes do open source** |
| OpenHistoricalMap | Formas e datas editadas pela comunidade | a confirmar (o site do OHM diz CC0, mas a página oficial não pôde ser lida em 19/dez) | a confirmar |
| Natural Earth | Costas e base moderna | Domínio público | ok |
| Wikipedia / Wikidata | Datas, nomes, governo, religião, líderes | CC BY-SA / CC0 | ok, créditos |
| REIGN / Archigos | Líderes modernos | a confirmar por conjunto | a confirmar |
| HCED (Harvard Dataverse) | Batalhas | CC0 | ok (16/dez) |
| Pleiades | Lugares antigos | CC BY | ok (16/dez), não conferido em detalhe |
| GPlates / EarthByte | Continentes pré-históricos | CC BY 3.0 | confirmar por conjunto |
| CShapes 2.0 | Só conferência | CC BY-NC 4.0 | **não embutir** se houver monetização |
| David Rumsey, OldMapsOnline, TimeMap, Geacron | Só conferência visual | restritas | **nunca embutir** |
| CBDB, UNESCO whc001, Chronas, PastVu | — | restritas ou sem licença clara | **fora** |

Detalhes da pesquisa de 16/dez: `docs/` do projeto e `fontes-licencas-apps-inspiracao.md`.

## Pendências desta etapa
1. Confirmar licença do historical-basemaps, OHM, REIGN e Archigos (precisa da tetis ou do laptop; a nuvem bloqueia alguns hosts).
2. Registrar, **por traçado**, a fonte e a licença (tabela por arquivo em `tools/hist-shapes/`).
3. Escolher a licença do app (LICENSE) levando em conta licenças com "compartilhar igual" (CC BY-SA, GPL).

# Plano da Grande Revisão da História

Status: **Etapa 1 e tamanhos dos blocos aprovados pelo Erick (19/dez). Etapas 0 e 1 em andamento.**
Escrito em 19/dez/2026.

## 1. O que é e o que o Erick pediu

Uma única tarefa, a maior do app: revisar a História **ano a ano, de toda a história, do período mais antigo possível até 2026**, refazendo o **mapa base** (o desenho das fronteiras), e não só trocando o nome da nação em cada província de hoje.

Regras que valem para tudo:

- O mapa de cada ano pode ter **qualquer forma**, solta das províncias atuais.
- **Maior verdade possível**: só dado conferido; quando as fontes discordam, vale o que tiver fontes independentes a favor, e a decisão fica registrada.
- Cruzar **todas** as fontes e os dados de **todos os apps de inspiração**.
- Cada ano é a situação em 31/dez. Governo de fato; disputado = "Disputado (controlado por X)".
- **Fronteira incerta** aparece como **linha mais solta** (tracejada ou difusa).
- Passos da régua: ano a ano até 1000 a.C.; de 10 em 10 até 3000 a.C.; de 100 em 100 até 10.000 a.C.; antes disso por épocas.
- Do ~2500 a.C. para trás, o mapa é **construído de novo** com esses passos.
- No fim o app vira **open source**: tudo reproduzível e documentado no repositório.

## 2. Por que é grande (o problema de hoje)

Hoje o pipeline pega o mapa de cada ano das fontes e o **refaz sobre as províncias atuais** (`hist_overlay`). Resultado: o formato dos países de hoje vaza para o passado. Ajustamos isso em lotes (Gales, Toulouse, Sicília, Líbia etc.), cortando províncias com formas da Cliopatria, mas é um remendo: cada lote exige um build de ~2 h e não resolve a causa.

A revisão troca a base: o mapa de cada ano passa a ser **geometria própria do ano**, vinda das fontes, e as províncias atuais deixam de ser a unidade de desenho.

## 3. Fontes (todas entram)

| Fonte | Papel | Cobertura | Licença (a confirmar na Etapa 0) |
|---|---|---|---|
| Cliopatria (Seshat) | Formas por Estado e período | ~-3400 a hoje | a confirmar |
| historical-basemaps (aourednik) | Mapas por época, cobre o mais antigo | -123.000 a hoje | a confirmar |
| OpenHistoricalMap (OHM) | Formas editadas pela comunidade | variável | ODbL (confirmar) |
| Natural Earth | Costas e base moderna | atual | domínio público |
| Wikipedia/Wikidata | Datas, nomes, governo, religião, líderes | tudo | CC BY-SA / CC0 |
| Geacron, OldMapsOnline/TimeMap | Só conferência visual (sem dados abertos) | variável | não copiar; só comparar |
| Apps de inspiração (HistorIQly, Geographic History, Chronas etc.) | Conferência e ideias; dados só se a licença permitir | variável | checar uma a uma |
| Pleiades, HCED, CShapes, Archigos, REIGN | Lugares antigos, batalhas, fronteiras e líderes modernos | variável | checar; alguns bloqueados na nuvem |

Regra: **nenhum dado entra sem licença registrada**. Apps de inspiração: usamos como segunda opinião, nunca copiamos arte, código ou dados proprietários.

## 4. Etapas

Cada etapa termina com algo conferível e publicado (ou claramente marcado como rascunho). Ordem pensada para dar valor cedo e reduzir risco.

### Etapa 0. Fundamentos (sem mudar o mapa)
- **O que muda:** nada no app. Cria-se o registro de fontes e licenças (`docs/fontes-e-licencas.md`), a lista de decisões de divergência (`docs/decisoes/`) e o "livro do build" com o passo a passo do zero.
- **Medição:** quanto do mapa de cada ano depende hoje das províncias atuais (a outra tarefa já mede; usamos o resultado).
- **Conferência:** um colaborador novo consegue ler e entender de onde vem cada traçado.
- **Saída:** o método da etapa 1 fica definido e **o Erick aprova antes de continuar**.

### Etapa 1. Novo formato de mapa por ano
- **O que muda:** o dado histórico passa a guardar, para cada ano, polígonos próprios (por Estado/território) em vez de atribuições sobre províncias atuais. Costas e rios modernos servem só de base de recorte.
- **Cuidados:** tamanho do app (pacote compacto), tempo de abertura, e o app Kotlin precisa ler o novo formato (isso exige teste no celular físico, ver seção 6).
- **Conferência:** um recorte piloto (ex.: Europa 1000–1300) rodando no app antes de generalizar.

### Etapas 2 a 6: blocos pequenos (v2, a pedido do Erick)

Cada bloco é uma entrega **própria**: traçado novo, varredura contra as fontes, conferência, build, CI e publicação. Dentro de cada bloco o trabalho é dividido **por região** (Europa, Oriente Médio e Norte da África, África subsaariana, Ásia Central e Sul, Leste e Sudeste Asiático, Américas, Oceania), e um bloco só é dado como pronto quando todas as regiões passam. Períodos densos (muitos Estados e mudanças) usam blocos menores.

**Etapa 2, mundo moderno (do mais fácil, fontes fortes)**
- 2.1: 2000–2026
- 2.2: 1975–1999
- 2.3: 1946–1974

**Etapa 3, 1500–1945**
- 3.1: 1919–1945 (entre guerras e 2ª Guerra)
- 3.2: 1900–1918 (1ª Guerra)
- 3.3: 1870–1899 (partilha da África)
- 3.4: 1840–1869
- 3.5: 1800–1839 (Napoleão e independências), em duas partes: 3.5a 1815–1839 e 3.5b 1800–1814
- 3.6: 1750–1799, em três partes: 3.6a 1789–1799 (Revolução Francesa e fim da Polônia), 3.6b 1763–1788 (independência dos Estados Unidos, partilha da Polônia, Índia) e 3.6c 1750–1762 (Guerra dos Sete Anos)
- 3.7: 1700–1749, em três partes: 3.7a 1733–1749 (sucessões da Polônia e da Áustria, Nader Xá), 3.7b 1715–1732 (fim da Grande Guerra do Norte, queda dos safávidas, Decão) e 3.7c 1700–1714 (Sucessão Espanhola e Grande Guerra do Norte)
- 3.8: 1650–1699, em três partes: 3.8a 1683–1699 (guerra da Santa Liga, Nove Anos, conquista mogol do Decão), 3.8b 1660–1682 (guerras de Luís XIV, Três Feudatários, Creta e Podólia) e 3.8c 1650–1659 (Dilúvio polonês, Commonwealth, conquista Qing do sul da China)
- 3.9: 1600–1649, em três partes: 3.9a 1635–1649 (fim da Guerra dos Trinta Anos, Portugal e Catalunha, queda dos Ming, Khmelnytsky), 3.9b 1618–1634 (revolta da Boêmia, Palatinado, intervenção sueca, Bagdá safávida) e 3.9c 1600–1617 (Tempo das Dificuldades, começo das companhias das Índias, unificação da Manchúria)
- 3.10: 1550–1599, em duas partes: 3.10a 1575–1599 (revolta dos Países Baixos, Liga Católica, União Ibérica, Akbar, unificação do Japão) e 3.10b 1550–1574 (fim da Livônia, Cazã e Astracã, União de Lublin, fim das guerras da Itália, Bayinnaung)
- 3.11: 1500–1549, em duas partes: 3.11a 1525–1549 (Mohács e a guerra dos dois reis da Hungria, chegada dos mogóis à Índia e troca pelos Suri, queda do Império Inca, Adal na Etiópia, guerras de Francisco I e Carlos V) e 3.11b 1500–1524 (guerras da Itália, ascensão safávida, fim dos mamelucos, queda dos astecas, canatos uzbeques)

**Etapa 4, 840–1499 (blocos de 50 anos; Idade Média é a mais difícil)**
- Desde 23/dez/2026 a etapa vai em partes de 25 anos (4.1a 1475–1499, 4.1b 1450–1474 e assim por diante).
- 4.1 a 4.13: 1450–1499, 1400–1449, 1350–1399, 1300–1349, 1250–1299, 1200–1249, 1150–1199, 1100–1149, 1050–1099, 1000–1049, 950–999, 900–949, 840–899
- Reaproveita os lotes já publicados (Gales, Toulouse, Flandres, Sicília, Castela etc.) e os revisa dentro do bloco.

**Etapa 5, ~2500 a.C. até 839**
- 5.1: 750–839
- 5.2: 650–749
- 5.3: 550–649
- 5.4: 450–549
- 5.5: 350–449
- 5.6: 250–349
- 5.7: 150–249
- 5.8: 50–149
- 5.9: 50 a.C.–49 d.C.
- 5.10 a 5.15: blocos de 100 anos de 1000 a.C. a 51 a.C. (ano a ano), seguidos de 10 em 10 anos de 1000 a.C. a 2500 a.C., em blocos de 500 anos

**Etapa 6, antes de ~2500 a.C. até o mais antigo possível**
- 6.1: 2500–3000 a.C. (10 em 10)
- 6.2 em diante: blocos de 1.000 anos de 3000 a.C. a 10.000 a.C. (100 em 100)
- Depois: uma etapa por época do hb até 123.000 a.C., com aviso de data aproximada e fronteiras como linha solta.

Se um bloco se mostrar grande demais na prática, ele é dividido de novo antes de começar, e o plano é atualizado. **Regra do Erick (19/dez, tamanhos de bloco aprovados):** se houver uma grande quebra de territórios (guerra, colapso, partilha, unificação) em período menor que o bloco, o bloco é quebrado em partes menores (até ano a ano) para o mapa ficar fiel.

### Etapa 7. Camadas ligadas ao mapa
- Nomes, bandeiras, governo, líderes, religião e classificações reconferidos ao novo traçado (as regras existentes são mantidas; só o que mudar de território é refeito).

### Etapa 8. Varredura final e open source
- Varredura automática de saltos, vazios, pedaços soltos e piscas em **todos** os anos; conferência visual com o harness WebGL; issues para o que sobrar.
- Pacote open source: LICENSE, README, CONTRIBUTING, guia "como contribuir com um traçado", tabela de fonte+licença por traçado, scripts e build reproduzíveis por qualquer pessoa.

## 5. Como cada etapa é conferida
1. Varredura automática (`tools/varredura.py` e `compare3.py`) mostra onde 2+ fontes discordam de nós.
2. Cada divergência vira decisão escrita (fontes a favor e contra).
3. Conferência visual por amostra (e todos os anos por varredura).
4. Erro encontrado = issue com label "revisão", fechada ao publicar.
5. Cada publicação: build, CI verde, só então avisamos.

## 6. Trabalho sozinho enquanto o Erick está fora (a partir de quarta)

O que **dá** para fazer sem ele: toda a parte de dados na nuvem (fontes, scripts, builds, varreduras, publicação, issues), usando o laptop conectado só quando preciso.

O que **precisa** dele (por segurança, não vou decidir sozinho): aprovar a Etapa 0→1 (formato novo), qualquer coisa irreversível fora do repositório, e **teste no celular** que exija abrir o app. Se o laptop/Xiaomi estiver ligado, testes por Remote Control podem rodar com a aprovação dele pelo app Claude.

Decisões automáticas que posso tomar para proteger a qualidade:
- Divergência entre fontes (regra do Erick, 19/dez): a revisão decide **sozinha**. Primeiro busca mais dados que confirmem um lado; se nada resolver, **fica com a opção mais conservadora** (a que afirma menos: vazio, linha solta ou o traçado menor) e **registra o motivo** em `docs/decisoes/`. Decisões que precisem esperar o Erick ficam marcadas como pendentes, e ele responde quando quiser.
- Dúvida de nome, religião, governo: deixa em branco (não conferido), como já é a regra.
- Qualquer mudança ambígua: registra em `docs/decisoes/` e segue; nada é apagado sem registro.

Limites honestos: cada build leva ~2 h e processos em segundo plano morrem quando o turno acaba, então o avanço é em lotes; se o limite acabar, retomo do ponto documentado na memória e no repositório. Não prometo terminar tudo num único limite; é um projeto de várias semanas.

## 7. O que preciso que o Erick aprove
1. Este plano e a ordem das etapas (a etapa 1 define o novo formato).
2. Se começo pela Etapa 0 (sem risco, só documentação) assim que ele aprovar.
3. Que testes no celular fiquem para quando ele puder liberar.

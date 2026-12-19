# Plano da Grande Revisão da História

Status: **PROPOSTA, aguardando aprovação do Erick. Nada deste plano foi iniciado.**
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

### Etapa 2. 1946–2026 (mais fácil, fontes boas)
- Fronteiras recentes têm dados fortes. Passa para o formato novo e confere ano a ano contra fontes.

### Etapa 3. 1500–1945
- Impérios coloniais, guerras mundiais, Europa e Ásia. Cliopatria + hb + OHM cruzados; divergências decididas e registradas.

### Etapa 4. 840–1499
- A Idade Média, a mais difícil de cruzar: Estados pequenos, fronteiras incertas (linha solta). Aproveita os lotes já feitos (Gales, Toulouse, Sicília, Castela, etc.).

### Etapa 5. ~2500 a.C. até 839
- Mapa novo no ritmo combinado (ano a ano até 1000 a.C.; 10 em 10 até 2500 a.C. e 3000 a.C.).

### Etapa 6. Antes de ~2500 a.C. até o mais antigo possível
- 10 em 10 até 3000 a.C.; 100 em 100 até 10.000 a.C.; depois por épocas (hb vai até 123.000 a.C.). Aviso de data aproximada. Fronteiras quase todas incertas: linha solta.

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
- Divergência entre fontes: vale a que tiver 2+ fontes independentes; sem consenso, deixa **vazio ou linha solta** (nunca inventa).
- Dúvida de nome, religião, governo: deixa em branco (não conferido), como já é a regra.
- Qualquer mudança ambígua: registra em `docs/decisoes/` e segue; nada é apagado sem registro.

Limites honestos: cada build leva ~2 h e processos em segundo plano morrem quando o turno acaba, então o avanço é em lotes; se o limite acabar, retomo do ponto documentado na memória e no repositório. Não prometo terminar tudo num único limite; é um projeto de várias semanas.

## 7. O que preciso que o Erick aprove
1. Este plano e a ordem das etapas (a etapa 1 define o novo formato).
2. Se começo pela Etapa 0 (sem risco, só documentação) assim que ele aprovar.
3. Que testes no celular fiquem para quando ele puder liberar.

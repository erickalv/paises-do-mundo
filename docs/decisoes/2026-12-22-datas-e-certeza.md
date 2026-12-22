# Decisão: datas das mudanças, linha solta e preenchimento (Europa 1000–1300)

## Datas
- **Problema:** a Cliopatria só muda em 38 dos 301 anos (retratos a cada ~8 anos). As datas dela são as do retrato, não as do fato.
- **Decisão:** para cada troca de dono de 3 mil km² ou mais, procurar o ano em que o mapa atual (conferido à mão) ou o OHM fazem a mesma troca naquele lugar, entre o retrato anterior e o seguinte. Achando, a forma muda nesse ano; com as duas fontes, vale o mapa atual.
- **Resultado:** 636 trocas, 137 com data achada. Com as duas fontes presentes elas quase sempre concordam (22 de 31 dentro de 1 ano). As outras 499 ficam na data do retrato. Registro de cada uma: `docs/piloto-etapa1/datas.json` (retrato, de, para, mil km², ano e parte da área por fonte).
- **Limite:** nas trocas sem data achada, o ano pode estar errado em até ~8 anos (17 no pior intervalo).

## Linha firme ou solta
- Cada trecho do contorno é **firme** se fica a até 30 km da mesma fronteira em outra fonte ou a até 8 km da costa; senão é **solto** (tracejado). Trechos com menos de 40 km não trocam o estilo.
- Resultado: 75% do comprimento é firme. 1.577 das 1.877 formas têm a posse confirmada por outra fonte em pelo menos metade da área.

## Preenchimento do que a Cliopatria deixa vazio
- Entra o historical-basemaps, com o retrato (anterior ou seguinte) que mais concorda com o mapa atual naquele ano.
- O nome só vale enquanto o Estado existiu (`VIDA` em `monta.py`: por exemplo, cumanos 1055–1240) e no lugar certo (`LUGAR`: alanos só a leste de 37° E, porque o mapa de 1100 também os põe na Moldávia).
- Se só ele nomeia a área, a certeza é baixa. Se outra fonte dá um membro mais específico, vale o membro.
- O mesmo Estado com uma parte da Cliopatria e outra do historical-basemaps encostada vira uma forma só, sem linha no meio. Na parte que veio do historical-basemaps, ele não conta como confirmação.
- A costa da Cliopatria é grossa: a terra que nenhuma forma cobre em ano nenhum, até 0,35° de distância, vai para o vizinho.

- **Pendente do Erick?** Não.

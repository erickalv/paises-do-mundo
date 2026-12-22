# Emenda da janela do piloto

**Problema.** O piloto cobre 12°O–45°E e 34°N–72°N. No app, os Estados que passam dessa janela apareciam cortados em linha reta (estepe, Pérsia, Ifríquia), achado no segundo teste no celular.

**Decisão.** Cada forma que encosta na beira da janela, sobre terra, vai até a fronteira dela (`tools/formato2/emenda.py`), nesta ordem:

1. Cliopatria do mesmo ano;
2. historical-basemaps do retrato vigente e, depois, do seguinte;
3. Cliopatria do ano mais próximo em que o Estado existe, até 60 anos;
4. mapa atual do app, só até 1,5° além da beira. Ele segue os países de hoje: inteiro, daria ao Reino Hamádida o contorno da Argélia atual.

Fora da janela há uma fonte só, então a linha é tracejada, menos na costa. Estados inteiramente de fora continuam no mapa atual até a vez do bloco deles.

**Resultado.** 325 formas completadas. Sobra um trecho reto curto (até 4°) no leste da Anatólia entre 1152 e 1201, onde nenhuma fonte tem os emirados além de 45°E.

**Para os próximos blocos.** Montar o mundo todo de uma vez por período: assim não há emenda.

# Etapa 1: novo formato do mapa por ano

Status: **aprovado pelo Erick em 19/dez/2026** (com os três ajustes da seção 3). Piloto: Europa 1000–1300.

## 1. Problema

Hoje cada ano é "províncias atuais pintadas por dono" (`hist_overlay.py`, `hist/f<ano>.bin`). A forma dos países de hoje vaza para o passado. O formato novo guarda **formas próprias de cada ano**.

## 2. Fluxo

```
FONTES (Cliopatria, OHM, historical-basemaps, Natural Earth)
   -> 1. traçado por Estado e período     tools/hist-shapes/<estado>/<periodo>.geojson
                                          (fonte, licença, certeza; decisões em docs/decisoes/)
   -> 2. recorte na costa (Natural Earth), uma vez
   -> 3. TOPOLOGIA: fronteiras viram arcos compartilhados entre vizinhos
   -> 4. formas únicas: id, y0..y1, nome, tipo, dono, certeza por arco
   -> 5. ano = lista de ids de formas ativas em 31/dez
   -> 6. triangulação -> hist2/shapes.bin + índice por ano
   -> APP: Data.kt lê o índice; GlobeRenderer desenha as formas ativas;
           arco de certeza baixa = linha tracejada
```

## 3. Ajustes sobre o primeiro desenho

1. **Topologia com arcos compartilhados (passo 3).** Formas desenhadas uma a uma deixam frestas e sobreposições entre vizinhos, e um arco compartilhado garante que dois Estados vizinhos usam exatamente a mesma linha. Assim a incerteza (tracejado) também fica por arco, não por forma.
2. **Hierarquia e tipo de controle.** Cada forma tem `dono` (a quem pertence: vassalo, colônia, protetorado) e `controle` (de fato / disputado). "Disputado (controlado por X)" é um atributo, não uma forma duplicada.
3. **Chaves e mudanças graduais.** Uma forma vale de `y0` a `y1`. Se a fronteira muda, nasce uma forma nova com id novo, ligada à anterior por `predecessor`, para o app ligar nome, bandeira, líderes e religião sem refazer à mão (etapa 7).

## 4. Pontos de decisão do piloto

- **Tamanho:** cada forma é guardada uma vez; o ano só lista ids. Medir no piloto o tamanho e o tempo de abertura.
- **Coexistência:** anos ainda não revisados continuam no formato antigo; o app lê os dois lado a lado até a etapa 8.
- **Validação:** harness WebGL com os mesmos shaders. Teste no celular físico só quando o Erick voltar.
- **Revisão:** mudanças em `Data.kt`/`GlobeRenderer.kt` passam por /code-review e auditoria de acessibilidade antes do push.

## 5. Saída da etapa

Piloto Europa 1000–1300 rodando no harness, medidas de tamanho/tempo, e este método atualizado com o que o piloto ensinar.

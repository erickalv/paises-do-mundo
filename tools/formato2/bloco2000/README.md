# Bloco 2.1: 2000–2026, mundo inteiro

O mapa de países de hoje (Natural Earth) já tem as fronteiras reais destes anos e continua por baixo. Aqui entram só os territórios em que, em 31/dez, quem governava não era o país daquele mapa.
Decisões: `docs/decisoes/2026-12-22-bloco-2000-2026.md`. Lista com fontes: `docs/bloco2000/territorios.md`. Formas prontas: `docs/bloco2000/formas.json`.

Rode numa pasta de trabalho (padrão `/home/user/b21`) com os arquivos daqui copiados, `ne/` com `ne_10m_admin_0_countries.geojson` e `ne_10m_admin_0_disputed_areas.geojson` do Natural Earth, e `/home/user/work/dl/admin1.geojson` (de `tools/fontes.sh`).

| Passo | Comando | O que faz |
|---|---|---|
| 1 | `python3 lote.py siria iraque ...` | baixa a versão de 31/dez de cada ano dos mapas de guerra da Wikipedia (poucas chamadas, porque o site limita). As versões usadas estão em `docs/bloco2000/revisoes-wikipedia.json` |
| 2 | `python3 marcas.py siria:2015` | mostra quem tem cada cidade naquele ano |
| 3 | `python3 coords.py`, depois `coords-wd.py` | coordenadas das cidades de `pontos-extra.txt` (já prontas em `coords.json`) |
| 4 | `python3 bloco.py` | monta as formas (`bloco.pkl`, ~40 s) e lista as áreas para comparar com números conhecidos |
| 5 | `python3 finaliza.py PILOTO.json PILOTO-hist2.json SAIDA.json SAIDA-hist2.json` | junta com o piloto, marca linha firme ou solta e escreve as fichas |
| 6 | `python3 cidades.py b21-formas.json` | prova: quem governa em 68 cidades e anos de resposta conhecida |
| 7 | `node ../pack-tri.mjs SAIDA.json hist2.bin` | empacota para o app |
| 8 | `python3 ver.py`, depois `./olha.sh 2015@40,33,2300` | imagem com os shaders do app (ano@longitude,latitude,raio) |

Zona de guerra (`zonas.py`): cada pedaço de chão vai para quem tem as 3 cidades mais próximas, com o peso caindo pela distância; manchas pequenas somem, e grupos com poucas cidades têm alcance limitado para não pintar deserto vazio.

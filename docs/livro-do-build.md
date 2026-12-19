# Livro do build: reproduzir os dados da História do zero

Para qualquer pessoa (ou sessão nova) refazer o mapa e os dados a partir das fontes. Detalhes por script em `tools/README.md`.

## Requisitos
- Linux com Python 3 (shapely **2.0.6**, rasterio, scipy, Pillow), Node 20+, 12 GB de RAM livres, ~20 GB de disco. Java/Android SDK só para compilar o APK (o CI faz isso).
- Acesso a github.com (release "fontes"). Algumas fontes (FOTW, Wikimedia Commons, Zenodo) podem estar bloqueadas em ambientes restritos; nesses casos baixar de uma máquina com acesso comum.

## Passo a passo
1. `bash tools/fontes.sh` (~20 s): instala programas, fixa pacotes npm, cria a pasta de trabalho `/home/user/work` com links para `tools/` e baixa as fontes do release "fontes" (historical-basemaps no commit 4b5039e, Natural Earth admin-1, Cliopatria, OHM, REIGN).
2. Variáveis: `export NODE_OPTIONS="--preserve-symlinks --preserve-symlinks-main --max-old-space-size=12288"`; `mkdir -p data/android scratch`.
3. Na pasta de trabalho, em ordem:
   1. `python3 split_regions.py`
   2. `ANDROID=1 node build-data.mjs`
   3. `python3 hist_overlay.py` (~7 min)
   4. `python3 fill_overlay.py` (~10 min)
   5. `node gen-hist-flags.mjs`
   6. `node build-data.mjs` (sem ANDROID) e `data/flags.json`
   7. `node build-android-assets.mjs PASTA_DE_SAIDA` (~70 min no total; **sempre passe a pasta**, sem argumento ele grava fora do projeto). O erro final sobre `data/flags.json` é esperado.
4. Copiar para `android/app/src/main/assets/`: apagar `hist/` e copiar a nova; copiar `history.json` e, se mudaram peças modernas, `globe.bin` e `pieces.json`.
5. `python3 religion/gen-religion.py` (~5 min; use `--report` para listar territórios sem regra).
6. Conferir (ver "Conferências").
7. Publicar: trava, commit, push, CI.

## Conferências antes de publicar
- `tools/varredura-fronteiras/` (varredura, comparação com hb/Cliopatria/OHM, `trace.py` para ver o dono de um ponto ano a ano).
- `gen-religion.py --report`: 0 territórios sem regra.
- Nomes por ano lidos de `history.json` nos pontos alterados.
- Imagens do harness WebGL2 (Chrome headless) com os mesmos shaders e assets.

## Publicar sem atropelar outras frentes
`bash tools/trava.sh pegar "frente"` antes do build que será publicado; `soltar` depois do CI verde. A trava vence em 3 h; se perdê-la, rebase e rebuild. Commit com o autor do projeto e `git push -c push.negotiate=true`. O GitHub Actions "App Android (APK)" compila o APK a cada push em `android/`.

## Armadilhas conhecidas
- Processos longos em segundo plano morrem quando a sessão termina: manter a sessão viva até o fim.
- Nunca mexer em `hist-overrides.json` com um build em andamento.
- Arquivos do trabalho devem ser links simbólicos para `tools/` (um `sed -i` em link troca por cópia e o build usa versão velha).
- Mudar peças modernas exige refazer `split_regions` → `build-data` → `hist_overlay` de todos os anos.

# Países do Mundo

App Android com um globo 3D interativo para aprender os 255 países e territórios do mundo e ver como as fronteiras mudaram ao longo da história.

**Baixar o APK:** https://github.com/erickalv/paises-do-mundo/releases/download/apk/paises-do-mundo.apk

## O app

### Jogar
- Escolha as regiões (Europa, Ásia, África, Oceania, América do Norte, América do Sul, Antártida, Sete Mares ou todas) e toque em **INICIAR**.
- Digite o nome de um país na barra de baixo e confirme: ele fica dourado no globo e mostra a bandeira e o nome por um instante.
- O placar mostra quantos foram encontrados e o cronômetro.
- **Treino:** sem cronômetro; o botão do olho revela todos (os que faltaram em salmão) e, tocado de novo, recomeça do zero.
- Tocar num país já encontrado mostra o nome dele por alguns segundos.

### História
- Régua de anos embaixo (cada ano mostra a situação em 31 de dezembro), indo da Idade Média até 2026, com setas para andar de 1 em 1 ou de 100 em 100 anos.
- Mudam as fronteiras, os nomes e as bandeiras; as fronteiras de hoje aparecem bem fracas por baixo.
- Tocar num lugar pinta a unidade de amarelo e mostra bandeira, nome, tipo de território, sistema de governo, a quem pertence, chefe de Estado e chefe de governo. O destaque acompanha a troca de ano.
- A barra lateral **Territórios** tem busca por todos os territórios de toda a história e filtros por categoria (forma de Estado, sistema de governo, etc.) que destacam no mapa os territórios de cada uma.
- Territórios disputados aparecem como "Disputado (controlado por X)". Os dados seguem o governo de fato de cada ano e são conferidos em fontes como Wikipedia e Flags of the World.

## Estrutura do repositório

| Pasta | O que tem |
|---|---|
| `android/` | Projeto do app (Gradle). Código em `app/src/main/java/br/erick/paises`, dados gerados em `app/src/main/assets`. |
| `tools/` | Scripts que geram os dados do app (mapas, história, bandeiras, líderes). Ver [tools/README.md](tools/README.md). |
| `docs/` | Documentação e referências dos dados históricos. |
| `.github/workflows/android.yml` | Compila o APK a cada push em `android/` e publica no release `apk`. |

### Código (`android/app/src/main/java/br/erick/paises`)
- **Data.kt**: lê os assets (países, peças, história, formas de preenchimento, líderes) e responde o que existe em cada ano.
- **GlobeRenderer.kt**: desenho do globo em OpenGL ES 3.0 (terra, fronteiras, pontos para lugares pequenos, destaque amarelo da História).
- **Globe.kt**: câmera, gestos, animação e rótulos.
- **AppModel.kt**: estado do jogo e da História, estilo do globo, rótulos, toques e filtros.
- **MainActivity.kt**: interface em Jetpack Compose.

Kotlin 2.1, AGP 8.7, minSdk 26, compileSdk 35. O APK é assinado com `android/app/app.keystore`.

## Compilar

O GitHub Actions compila e publica o APK sozinho a cada push. Localmente, com o Android SDK instalado:

```
cd android
./gradlew assembleRelease
```

## Créditos

- Mapa atual: [Natural Earth](https://www.naturalearthdata.com/) (via world-atlas e admin-1 10m).
- Mapas históricos: [historical-basemaps](https://github.com/aourednik/historical-basemaps) (GPL-3.0).
- Bandeiras atuais: [flag-icons](https://github.com/lipis/flag-icons). Dados dos países: [world-countries](https://github.com/mledoze/countries).
- Líderes: Archigos 4.1, REIGN (OEF Research) e Wikipedia.

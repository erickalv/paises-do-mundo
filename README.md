<div align="center">

# 🌍 Países do Mundo

**Aprenda os países num globo 3D e viaje pela história das fronteiras, de 2500 a.C. até 2026.**

[![Baixar APK](https://img.shields.io/badge/Baixar-APK-3DDC84?logo=android&logoColor=white&style=for-the-badge)](https://github.com/erickalv/paises-do-mundo/releases/download/apk/paises-do-mundo.apk)
[![Build](https://github.com/erickalv/paises-do-mundo/actions/workflows/android.yml/badge.svg)](https://github.com/erickalv/paises-do-mundo/actions/workflows/android.yml)
![Android 8+](https://img.shields.io/badge/Android-8.0%2B-3DDC84?logo=android&logoColor=white)
![Kotlin](https://img.shields.io/badge/Kotlin-2.1-7F52FF?logo=kotlin&logoColor=white)
![OpenGL ES 3.0](https://img.shields.io/badge/OpenGL%20ES-3.0-5586A4)

<img src="docs/img/telas.jpg" alt="Telas do app: cartão do país, ano antigo, opções e jogo" width="900">

</div>

## Instalar

1. No celular Android (8.0 ou mais novo), abra o [APK](https://github.com/erickalv/paises-do-mundo/releases/download/apk/paises-do-mundo.apk).
2. Permita a instalação de apps desta fonte, se o Android pedir.

O APK é recompilado automaticamente a cada mudança no app e fica sempre no mesmo endereço.

## Jogar

Escolha as regiões (Europa, Ásia, África, Oceania, América do Norte, América do Sul, Antártida, Sete Mares ou Todas), um modo e toque em **INICIAR**. São 255 países e territórios.

| Modo | O que fazer |
|---|---|
| **Nomes** | Digite o nome do país que você vê no globo. |
| **Bandeiras** | Descubra o país a partir da bandeira. |
| **Capitais** | Descubra o país a partir da capital. |
| **Contornos** | Descubra o país a partir do formato. |

- Acertou? O país fica dourado no globo e mostra bandeira e nome.
- **Treino:** sem cronômetro; o olho revela os que faltam (em salmão).
- Tocar num país já encontrado mostra o nome dele.

## História

Uma régua de **~2500 a.C. a 2026**, com a situação de cada ano em 31 de dezembro: ano a ano desde ~1000 a.C. e em passos maiores (10, 100 anos) mais para trás. Mudam fronteiras, nomes e bandeiras.

- ▶ **Play:** passa os anos sozinho, com velocidade ajustável.
- **Tocar num lugar** mostra bandeira, nome, tipo de território, governo, a quem pertence, líderes e religião, com a linha do tempo de quem governou ali.
- **Botões laterais:**
  - **Buscar**: acha qualquer território de toda a história.
  - **Camadas**: liga e desliga nomes, cidades, eventos, líderes e bandeiras.
  - **Categorias**: colore o mapa por forma de Estado, sistema de governo, religião e outras.
  - **Comparar**: dois anos lado a lado.
  - Você escolhe quais botões aparecem em *Opções → Botões laterais*.
- Cores: neutras, por território ou por potência.
- Fronteiras incertas aparecem tracejadas (aproximadas) e disputados como "Disputado (controlado por X)".

## Temas

<img src="docs/img/temas.jpg" alt="Os cinco temas: Atlas, Oceano, Satélite, Marinho e Pergaminho" width="900">

**Atlas** (padrão), **Oceano**, **Satélite**, **Marinho** e **Pergaminho**, em *Opções → Tema*.

## Reportar um erro

Achou algo errado num mapa, nome ou bandeira? Use o botão **Reportar** (balão "!"): ele envia a tela e os dados e abre uma issue aqui no GitHub. Se o app travar, ele oferece enviar o relatório na próxima abertura.

## Sobre os dados

- **Super conservador:** só entra o que foi conferido em fontes citadas (Wikipedia, Flags of the World, historical-basemaps, Cliopatria, OpenHistoricalMap). Sem fonte, fica um nome genérico.
- Mostra o governo **de fato** de cada ano.
- As fronteiras antigas são **aproximadas**: mapas históricos interpretados e ajustados às províncias de hoje.
- Erros achados viram [issues com o rótulo `revisão`](https://github.com/erickalv/paises-do-mundo/labels/revis%C3%A3o), fechadas quando a correção é publicada.

## Para desenvolvedores

| Pasta | O que tem |
|---|---|
| `android/` | Projeto do app (Gradle). Código em `app/src/main/java/br/erick/paises`, dados gerados em `app/src/main/assets`. |
| `tools/` | Scripts que geram os dados (mapas, história, bandeiras, líderes). Guia em [tools/README.md](tools/README.md). |
| `docs/` | Referências, fontes e varreduras dos dados históricos. |
| `.github/workflows/` | `android.yml` compila e publica o APK; `fontes.yml` publica as fontes dos dados. |

**Código** (`br/erick/paises`): `Data.kt` (assets), `GlobeRenderer.kt` (OpenGL), `Globe.kt` (câmera, gestos, rótulos), `AppModel.kt` (estado), `Quiz.kt` (modos de jogo), `Themes.kt` e `Design.kt` (temas e design system), `Ux.kt` e `Panels.kt` (interface em Compose), `Report.kt` (Reportar).

Kotlin 2.1, AGP 8.7, minSdk 26, compileSdk 35, OpenGL ES 3.0 e Jetpack Compose. O APK é assinado com `android/app/app.keystore`.

**Compilar** (precisa do Android SDK e JDK 17):

```
cd android
./gradlew assembleRelease
```

Os dados são gerados por `tools/` (veja o guia lá); o GitHub Actions faz o resto.

## Fontes e licenças

- Mapa atual: [Natural Earth](https://www.naturalearthdata.com/) (domínio público; via world-atlas e admin-1 10m).
- Mapas históricos: [historical-basemaps](https://github.com/aourednik/historical-basemaps) (GPL-3.0), [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) e [OpenHistoricalMap](https://www.openhistoricalmap.org/) (ODbL).
- Bandeiras atuais: [flag-icons](https://github.com/lipis/flag-icons); bandeiras históricas conforme [Flags of the World](https://www.crwflags.com/fotw/flags/) e Wikimedia Commons.
- Dados dos países: [world-countries](https://github.com/mledoze/countries).
- Líderes: Archigos 4.1, REIGN (OEF Research) e Wikipedia.
- Foto de satélite do tema Satélite: Blue Marble, NASA Earth Observatory.
- Lista completa de páginas consultadas: [docs/referencias.md](docs/referencias.md).

Os mapas históricos derivados do historical-basemaps seguem a GPL-3.0.

## Licença do app

O código e os dados deste repositório são distribuídos sob a **GNU GPL v3.0** (arquivo [LICENSE](LICENSE)): uso, cópia e modificação livres; quem distribuir uma versão modificada deve manter a mesma licença e abrir o código. O app é gratuito. As licenças de cada fonte de dados ficam em [docs/fontes-e-licencas.md](docs/fontes-e-licencas.md).

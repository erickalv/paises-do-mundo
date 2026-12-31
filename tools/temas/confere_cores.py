#!/usr/bin/env python3
"""Confere em Themes.kt que o território tocado (pick) e os que dependem dele (sub) não se confundem com nenhuma outra cor do mapa.

python3 tools/temas/confere_cores.py      (numpy e pillow; termina com erro se alguma cor ficar perto demais)

Distância CIEDE2000: abaixo de ~10 duas cores separadas no mapa já parecem a mesma. No Satélite as cores são transparentes, então a
conta é feita sobre quatro fundos da foto (floresta, estepe, deserto, gelo). Na História o Satélite mostra a foto sem cor nenhuma por cima:
pick e sub também são comparados com todas as cores de terra dela (earth.jpg). As misturas 72/28 são as dos territórios de dentro de um
Estado maior (AppModel.style, formas "n2:m:"), e os tons são os dos Estados agrupados num império."""
import pathlib, re, sys
import numpy as np

MINIMO = 16        # pick e sub contra todas as outras cores do mapa
ENTRE_OS_DOIS = 14 # pick contra sub: são a mesma família, mas têm de se distinguir
KT = pathlib.Path(__file__).resolve().parents[2] / "android/app/src/main/java/br/erick/paises/Themes.kt"
FOTO = [(60, 80, 40), (150, 130, 90), (200, 180, 140), (225, 225, 225)]


def lab(c):
    c = np.asarray(c, float) / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    x = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]]) @ c / np.array([.95047, 1, 1.08883])
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])


def ciede2000(p, q):
    (L1, a1, b1), (L2, a2, b2) = lab(p), lab(q)
    C = (np.hypot(a1, b1) + np.hypot(a2, b2)) / 2
    G = .5 * (1 - np.sqrt(C**7 / (C**7 + 25**7)))
    a1, a2 = a1 * (1 + G), a2 * (1 + G)
    c1, c2 = np.hypot(a1, b1), np.hypot(a2, b2)
    h1, h2 = np.degrees(np.arctan2(b1, a1)) % 360, np.degrees(np.arctan2(b2, a2)) % 360
    dh = (h2 - h1 + 180) % 360 - 180
    dH = 2 * np.sqrt(c1 * c2) * np.sin(np.radians(dh / 2))
    L, C, H = (L1 + L2) / 2, (c1 + c2) / 2, (h1 + dh / 2) % 360
    T = 1 - .17 * np.cos(np.radians(H - 30)) + .24 * np.cos(np.radians(2 * H)) + .32 * np.cos(np.radians(3 * H + 6)) - .2 * np.cos(np.radians(4 * H - 63))
    l = (L2 - L1) / (1 + .015 * (L - 50) ** 2 / np.sqrt(20 + (L - 50) ** 2))
    c = (c2 - c1) / (1 + .045 * C)
    h = dH / (1 + .015 * C * T)
    r = -2 * np.sqrt(C**7 / (C**7 + 25**7)) * np.sin(np.radians(60 * np.exp(-(((H - 275) / 25) ** 2))))
    return float(np.sqrt(l * l + c * c + h * h + r * c * h))


def rgba(v):
    return np.array([v >> 16 & 255, v >> 8 & 255, v & 255], float), (v >> 24) / 255


def tom(c, k):
    """os cinco tons dos Estados de dentro de um império (AppModel.kt, tone)"""
    k *= .09
    return c[0] + (255 - c[0]) * k if k >= 0 else c[0] * (1 + k), c[1]


def distancia(p, q, fundos):
    """a menor, entre os fundos; p e q = (rgb, alfa)"""
    return min(ciede2000(*(c * a + np.array(f) * (1 - a) for c, a in (p, q))) for f in fundos)


def terra_da_foto():
    """as cores de terra da foto do Satélite, em passos de 12, sem as que quase não aparecem"""
    from PIL import Image
    px = np.array(Image.open(KT.parents[4] / "assets/earth.jpg").convert("RGB").resize((720, 360), Image.BOX)).reshape(-1, 3).astype(float)
    cores, n = np.unique(px[px[:, 0] >= px[:, 2] * .95] // 12, axis=0, return_counts=True)
    return [tuple(c * 12 + 6) for c in cores[n >= 8]]


def temas():
    for b in re.split(r"\n    Theme\(\n", KT.read_text())[1:]:
        t = {k: [int(v, 16)] for k, v in re.findall(r"\b(\w+) = c\(0x(\w{8})\)", b)}
        t |= {k: [int(v, 16) for v in re.findall(r"0x(\w{8})", l)] for k, l in re.findall(r"\b(\w+) = cs\(([^)]*)\)", b)}
        yield re.search(r'"(\w+)"', b)[1], "photo = " in b, float((re.search(r"fillAlpha = ([\d.]+)f", b) or [0, 1])[1]), t


def main():
    ruins = 0
    for nome, foto, alfa, t in temas():
        fundos = FOTO if foto else [(0, 0, 0)]
        outras = {f"{k} {v:08X}": rgba(v) for k in ("land", "lo", "neutral", "dim", "sea0", "sea1") for v in t[k]}
        outras |= {f"cats {v:08X}": (rgba(v)[0], alfa) for v in t["cats"]}
        outras |= {f"mistura {a:08X}/{b:08X}": tuple(.72 * x + .28 * y for x, y in zip(rgba(a), rgba(b))) for a in t["land"] for b in t["land"] if a != b}
        outras |= {f"tom {k:+} de {v:08X}": tom(rgba(v), k) for v in t["land"] for k in (-2, -1, 1, 2)}
        for q in ("pick", "sub"):
            d = sorted((distancia(rgba(t[q][0]), c, fundos), k) for k, c in outras.items())
            print(f"{nome:10} {q:4} mais perto: {d[0][0]:4.1f} {d[0][1]}")
            for x, k in d:
                if x < MINIMO:
                    ruins += 1
                    print(f"   PERTO DEMAIS {x:4.1f} {k}")
            if foto:
                c, a = rgba(t[q][0])
                x, k = min((ciede2000(c * a + np.array(f) * (1 - a), f), f) for f in terra_da_foto())
                print(f"{nome:10} {q:4} na foto:    {x:4.1f} {tuple(map(int, k))}")
                if x < MINIMO:
                    ruins += 1
                    print(f"   PERTO DEMAIS {x:4.1f} da foto")
        x = distancia(rgba(t["pick"][0]), rgba(t["sub"][0]), fundos)
        if x < ENTRE_OS_DOIS:
            ruins += 1
            print(f"   {nome}: pick e sub se confundem ({x:.1f})")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""assets/flags-big/x_<code>.png (and h_<key>.png): today's flags in 320x240, for the "Bandeiras" mode.

The small flags/ (72x54) are enough on the globe. Source: flag-icons (MIT), the version pinned in package.json,
plus the two flags that differ from it (see TODAY_FLAG in Data.kt and gen-hist-flags.mjs). Needs Google Chrome
(to draw the SVGs) and Pillow.

Run: python3 tools/gen-flags-big.py PATH_TO_flag-icons/flags/4x3
"""
import base64, json, pathlib, subprocess, sys, tempfile
from PIL import Image

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "android/app/src/main/assets"
W, H, COLS = 320, 240, 10
src = pathlib.Path(sys.argv[1])

def star(cx, cy, r, fill):
    import math
    pts = " ".join(f"{cx + (r if i % 2 == 0 else r * 0.382) * math.sin(i * math.pi / 5):.1f},{cy - (r if i % 2 == 0 else r * 0.382) * math.cos(i * math.pi / 5):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}"/>'

def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="480" viewBox="0 0 640 480">{body}</svg>'

EXTRA = {
    "h_af21": svg('<rect width="640" height="480" fill="#fff"/><g font-family="DejaVu Sans" font-weight="bold" font-size="70" text-anchor="middle" direction="rtl"><text x="320" y="225">لا إله إلا الله</text><text x="320" y="305">محمد رسول الله</text></g>'),
    "h_hn26": svg("".join(f'<rect y="{i * 160}" width="640" height="160" fill="{c}"/>' for i, c in enumerate(("#0F2D69", "#fff", "#0F2D69")))
                  + "".join(star(x, y, 26, "#0F2D69") for x, y in ((320, 240), (220, 195), (420, 195), (220, 285), (420, 285)))),
}

flags = {}
for e in json.load(open(ASSETS / "entities.json", encoding="utf-8")):
    if e["c2"]:
        code = e["c2"].lower()
        flags["x_" + code] = (src / f"{code}.svg").read_bytes()
flags.update({k: v.encode() for k, v in EXTRA.items()})
names = sorted(flags)
rows = (len(names) + COLS - 1) // COLS
page = "".join(
    f'<img style="position:absolute;left:{i % COLS * W}px;top:{i // COLS * H}px;width:{W}px;height:{H}px" '
    f'src="data:image/svg+xml;base64,{base64.b64encode(flags[n]).decode()}">' for i, n in enumerate(names))
out = ASSETS / "flags-big"
out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    (tmp / "p.html").write_text(f'<meta charset="utf-8"><body style="margin:0">{page}', encoding="utf-8")
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",  # Nepal is not a rectangle
                    "--force-device-scale-factor=1",
                    f"--window-size={COLS * W},{rows * H}", f"--screenshot={tmp / 'p.png'}", (tmp / "p.html").as_uri()],
                   check=True, timeout=180, capture_output=True)
    sheet = Image.open(tmp / "p.png").convert("RGBA")
    assert sheet.size == (COLS * W, rows * H), sheet.size
    for i, n in enumerate(names):
        flag = sheet.crop((i % COLS * W, i // COLS * H, i % COLS * W + W, i // COLS * H + H))
        flag.quantize(128, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out / f"{n}.png", optimize=True)
print(len(names), "flags")

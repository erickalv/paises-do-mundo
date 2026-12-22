"""Empacota eu-named.json no formato binário "PDM2" (big-endian), lido por Shapes2.kt.
Cabeçalho: "PDM2", u32 nFormas. Por forma: i16 y0, i16 y1, u8 certeza, str nome (u16 bytes + UTF-8),
u16 nPolígonos; por polígono u16 nAnéis; por anel u32 nPontos e pares i16 (lon, lat) em 1/100 de grau.
Uso: python3 pack2.py ENTRADA.json SAIDA.bin"""
import json, struct, sys

def pack(shapes):
    out = [b"PDM2", struct.pack(">I", len(shapes))]
    for s in shapes:
        name = s.get("pt", s["n"]).encode("utf-8")
        out.append(struct.pack(">hhBH", s["y0"], s["y1"], s["c"], len(name)) + name)
        out.append(struct.pack(">H", len(s["p"])))
        for poly in s["p"]:
            out.append(struct.pack(">H", len(poly)))
            for ring in poly:
                out.append(struct.pack(">I", len(ring)))
                out.append(struct.pack(f">{2 * len(ring)}h", *[v for pt in ring for v in pt]))
    return b"".join(out)

def unpack(b):
    assert b[:4] == b"PDM2"
    o = 4
    def rd(f):
        nonlocal o
        v = struct.unpack_from(f, b, o); o += struct.calcsize(f); return v
    res = []
    for _ in range(rd(">I")[0]):
        y0, y1, c, ln = rd(">hhBH"); name = b[o:o + ln].decode(); o += ln
        polys = []
        for _ in range(rd(">H")[0]):
            rings = []
            for _ in range(rd(">H")[0]):
                n = rd(">I")[0]; v = rd(f">{2 * n}h")
                rings.append([[v[2 * i], v[2 * i + 1]] for i in range(n)])
            polys.append(rings)
        res.append({"y0": y0, "y1": y1, "c": c, "pt": name, "p": polys})
    assert o == len(b)
    return res

if __name__ == "__main__":
    shapes = json.load(open(sys.argv[1], encoding="utf-8"))
    data = pack(shapes)
    back = unpack(data)
    assert [x["p"] for x in back] == [x["p"] for x in shapes], "ida e volta diferente"
    open(sys.argv[2], "wb").write(data)
    print(len(shapes), "formas,", len(data), "bytes")

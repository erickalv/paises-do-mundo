"""Rebuilds each historical map on today's provinces (Natural Earth admin-1).

Every province goes to the historical unit that covers most of it; a province shared by several
units is cut along the historical border. The result is an exact partition of today's land, so the
borders of a year always close, follow the real coastline and never run over the sea.
Output: data/android/frag_<year>.geojson with properties u (unit index, same order as hist-old.mjs;
land no unit covers goes to an extra last unit "_none").
"""
import json, math, shapely, os, re, sys, time
from shapely.geometry import shape, mapping, Polygon, MultiPolygon
from shapely.strtree import STRtree
from shapely.validation import make_valid
from shapely.ops import unary_union
from shapely import prepared

ANCIENT = [-123000, -10000, -8000, -5000, -4000, -3000, -2000, -1500, -1000, -700, -500, -400, -323, -300, -200, -100, -1, 100, 200, 300, 400, 500, 600, 700, 800]
def hbfile(y):  # world_bc500.geojson = 500 a.C.
    return f"bc{-y}" if y < 0 else str(y)
def hbkey(raw, subj, year, i):
    """unit key of a feature: its NAME; in the old maps a blank NAME takes SUBJECTO (same rule as hist-old.mjs)"""
    if raw and raw.strip() and not (year < 840 and raw.strip() == "?"):
        return raw
    if year < 840 and subj and re.search(r"[A-Za-z]{2}", subj):
        return subj.strip()
    if year < 840:
        return "_null_old"  # all unnamed land of an old map is one unit, so no border runs between unnamed areas
    return "__UKNL" if raw and year == 1815 else f"_null_{i}"
YEARS = [int(a) for a in sys.argv[1:]] or ANCIENT + [1600, 1650, 1700, 1715, 1783, 1800, 1815, 1880, 1900, 1914, 1920, 1930, 1938, 1945]

def polys_only(g):
    g = make_valid(g)
    if g.is_empty:
        return None
    if g.geom_type in ("Polygon", "MultiPolygon"):
        return g
    parts = [p for p in getattr(g, "geoms", []) if p.geom_type in ("Polygon", "MultiPolygon")]
    return unary_union(parts) if parts else None

def drop_slivers(g):
    """Drops the zero-area parts and holes that the cuts leave behind (area ~1e-15 but up to 13 deg long): the app draws
    their outline as a loose border line inside one unit (issues #8, #11). A part also goes when it is a hair-thin strip
    (area < 1e-6 and 4*pi*area/length^2 < 0.001)."""
    def ok(p):
        a = p.area
        return a >= 1e-9 and not (a < 1e-6 and 4 * math.pi * a / p.length ** 2 < 0.001)
    keep = []
    for p in getattr(g, "geoms", [g]):
        if p.geom_type != "Polygon" or not ok(p): continue
        holes = [r for r in p.interiors if Polygon(r).area >= 1e-9]
        keep.append(Polygon(p.exterior, holes) if len(holes) != len(p.interiors) else p)
    if not keep: return None
    return keep[0] if len(keep) == 1 else MultiPolygon(keep)

def split_parts(out, keys, NONE):
    """Each separate land piece of a unit that borders another unit becomes its own key "KEY#ISO" (ISO = province of today holding most of it) (the biggest piece keeps
    KEY), appended after the other keys. hist-old.mjs joins the parts back to KEY, so nothing changes by itself; it lets
    hist-enclaves.json give a stray piece to the unit around it in the years when the piece did not belong with KEY."""
    from collections import defaultdict
    geoms = [g for g, _, _, _ in out]
    tree = STRtree(geoms)
    nb = defaultdict(set)  # fragment -> touching fragments
    for i, g in enumerate(geoms):
        for j in tree.query(g.buffer(1e-6), predicate="intersects"):
            # pieces that only touch at a corner are not neighbours
            if j != i and j not in nb[i] and g.buffer(1e-6).intersection(geoms[j].buffer(1e-6)).area > 1e-8:
                nb[i].add(int(j)); nb[int(j)].add(i)
    by_u = defaultdict(list)
    for i, (_, u, _, _) in enumerate(out):
        by_u[u].append(i)
    n_parts = 0
    for u in sorted(by_u):
        if u == NONE: continue
        frs = set(by_u[u]); seen, comps = set(), []
        for s in by_u[u]:
            if s in seen: continue
            comp, stack = [], [s]; seen.add(s)
            while stack:
                a = stack.pop(); comp.append(a)
                for b in nb[a]:
                    if b in frs and b not in seen: seen.add(b); stack.append(b)
            comps.append(comp)
        if len(comps) < 2: continue
        comps.sort(key=lambda c: -sum(geoms[i].area for i in c))
        used = set()
        for comp in comps[1:]:
            if not any(out[b][1] != u for a in comp for b in nb[a]):
                continue  # an island of its own: stays with KEY
            n_parts += 1
            # named after the province of today that holds most of it, so the name stays when other pieces change
            big = max(comp, key=lambda i: geoms[i].area)
            nm = f"{keys[u]}#{out[big][3] or out[big][2]}"
            k = 2
            while nm in used:
                nm = f"{keys[u]}#{out[big][3] or out[big][2]}-{k}"; k += 1
            used.add(nm)
            pk = len(keys); keys.append(nm)
            for i in comp:
                g, _, a3, iso = out[i]; out[i] = (g, pk, a3, iso)
    print("  parts", n_parts, flush=True)
    return out

t0 = time.time()
adm = json.load(open("dl/admin1.geojson"))
OVR = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hist-overrides.json")))
provinces = []
REGION = {}
HB_CACHE = {}  # old maps read by "cut"
for f in adm["features"]:
    g = polys_only(shape(f["geometry"]))
    if g is None or g.area <= 0:
        continue
    # islands and other separate parts are assigned one by one
    for part in (g.geoms if g.geom_type == "MultiPolygon" else [g]):
        if part.area > 0:
            pr = f["properties"]
            provinces.append((part, pr["adm0_a3"], pr["iso_3166_2"], pr["region"] or ""))
            REGION[pr["iso_3166_2"]] = pr["adm0_a3"] + "/" + (pr["region"] or "")
print("provinces", len(provinces), round(time.time() - t0, 1), "s", flush=True)

for year in YEARS:
    t1 = time.time()
    hb = json.load(open(f"dl/hb/world_{hbfile(year)}.geojson"))
    keys, key_index, unit_of_feat, geoms = [], {}, [], []
    for i, f in enumerate(hb["features"]):
        key = hbkey(f["properties"].get("NAME"), f["properties"].get("SUBJECTO"), year, i)
        if key not in key_index:
            key_index[key] = len(keys)
            keys.append(key)
        g = polys_only(shape(f["geometry"])) if f.get("geometry") else None
        if g is None:
            continue
        unit_of_feat.append(key_index[key])
        geoms.append(g)
    tree = STRtree(geoms)
    prep = [prepared.prep(g) for g in geoms]
    out = []
    split_count = 0
    # units the old map lacks: whole provinces of today go to them (hist-overrides.json)
    for o in OVR.get(str(year), []):
        if o["key"] not in key_index:  # a key the map already has just gets more provinces
            key_index[o["key"]] = len(keys)
            keys.append(o["key"])

    def override(a3, iso, region):
        for o in OVR.get(str(year), []):
            if iso in o.get("iso", []) or a3 in o.get("adm0", []) or (a3 + "/" + region) in o.get("region", []):
                return key_index[o["key"]]
        return None
    NONE = len(keys)  # land that no unit of the old map covers
    for A, a3, iso, region in provinces:
        ov = override(a3, iso, region)
        if ov is not None:
            out.append((A, ov, a3, iso))
            continue
        cand = tree.query(A, predicate="intersects")
        if len(cand) == 0:
            out.append((A, NONE, a3, iso))  # not covered by the old map (no owner)
            continue
        whole = next((c for c in cand if prep[c].contains(A)), None)
        if whole is not None:
            out.append((A, unit_of_feat[whole], a3, iso))
            continue
        share = {}
        for c in cand:
            try:
                a = A.intersection(geoms[c]).area
            except Exception:
                continue
            if a > 0:
                u = unit_of_feat[c]
                share[u] = share.get(u, 0.0) + a
        if not share:
            out.append((A, NONE, a3, iso))
            continue
        total = A.area
        order = sorted(share.items(), key=lambda kv: -kv[1])
        big_u = order[0][0]
        # only cut a province for a real share of it, not for slivers left by coarse old coastlines
        minors = [u for u, a in order[1:] if a / total >= 0.08 or a >= 0.3]
        if not minors:
            out.append((A, big_u, a3, iso))
            continue
        split_count += 1
        taken = None
        for u in minors:
            part_geom = unary_union([geoms[c] for c in cand if unit_of_feat[c] == u])
            piece = polys_only(A.intersection(part_geom))
            if piece is None:
                continue
            if taken is not None:
                piece = polys_only(piece.difference(taken))
                if piece is None:
                    continue
            out.append((piece, u, a3, iso))
            taken = piece if taken is None else unary_union([taken, piece])
        rest = polys_only(A.difference(taken)) if taken is not None else A
        if rest is not None:
            out.append((rest, big_u, a3, iso))
    # land the old map leaves blank (mostly islands its coarse coastline missed) goes to the unit that holds
    # most of the same province today, else most of the same country; Antarctica, Svalbard and the high Arctic stay blank
    by_iso, by_a3 = {}, {}
    for g, u, a3, iso in out:
        if u != NONE:
            by_iso.setdefault(iso, {}).setdefault(u, 0.0); by_iso[iso][u] += g.area
            by_a3.setdefault(a3, {}).setdefault(u, 0.0); by_a3[a3][u] += g.area
    for k, (g, u, a3, iso) in enumerate(out):
        if u != NONE or a3 == "ATA":
            continue
        lat = g.representative_point().y
        if (a3 == "RUS" and lat > 77.5) or (a3 == "CAN" and lat > 66) or (a3 == "NOR" and (lat > 74 or g.representative_point().x < 0)):
            continue  # Svalbard and Jan Mayen were no-man's-land until the 1920s
        pool = by_iso.get(iso)
        if not pool:  # whole province blank: only when one unit clearly holds the country
            pool = by_a3.get(a3)
            if not pool or max(pool.values()) < 0.75 * sum(pool.values()):
                continue
        out[k] = (g, max(pool, key=pool.get), a3, iso)
    for o in OVR.get(str(year), []):
        if "take" in o:
            t = o["take"]
            src, (x0, y0, x1, y1) = {NONE if k == "_none" else key_index[k] for k in ([t["from"]] if isinstance(t["from"], str) else t["from"]) if k in key_index or k == "_none"}, t.get("bbox", [-180, -90, 180, 90])
            for k, (g, u, a3, iso) in enumerate(out):
                if u not in src or ("adm0" in t and a3 not in t["adm0"]) or ("iso" in t and iso not in t["iso"]) or ("region" in t and REGION.get(iso) not in t["region"]):
                    continue
                c = g.representative_point()
                if x0 <= c.x <= x1 and y0 <= c.y <= y1:
                    out[k] = (g, key_index[o["key"]], a3, iso)
    # a unit smaller than today's provinces, cut out with its shape from one of the old maps ("cut": {"map": year, "name": NAME, "buffer": degrees to widen it} or {"bbox": [x0, y0, x1, y1]} or {"cell": ID of hist-cells.json} or {"file": outline in hist-shapes/, "outside": true}, "adm0": [only these countries of today], "iso": [only these provinces], "iso_not": [provinces left alone], "from": [only land of these units]})
    for o in OVR.get(str(year), []):
        if "cut" in o:
            c = o["cut"]
            if "bbox" in c:
                from shapely.geometry import box
                shp = box(*c["bbox"])
            elif "file" in c:  # a sourced outline kept in hist-shapes/ ("outside": true takes the land outside it)
                shp = polys_only(shape(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), c["file"])))["geometry"]).buffer(0))
                if c.get("outside"):
                    from shapely.geometry import box
                    shp = polys_only(box(-180, -90, 180, 90).difference(shp))
            elif "cell" in c:  # a cell of the overlay of several old maps (hist-cells.json, written by gen-hbgaps.py)
                if "cells" not in HB_CACHE:
                    HB_CACHE["cells"] = {}
                    for fn in ("hist-cells.json", "hist-cells-clio.json"):  # células "k..." = gen-cliogaps.py
                        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), fn)
                        if os.path.exists(fp): HB_CACHE["cells"].update({k: polys_only(shape(g)) for k, g in json.load(open(fp)).items()})
                shp = HB_CACHE["cells"][c["cell"]]
            else:
              if c["map"] not in HB_CACHE:
                  HB_CACHE[c["map"]] = json.load(open(f"dl/hb/world_{hbfile(c['map'])}.geojson"))
              src = HB_CACHE[c["map"]]
              shp = unary_union([shape(f["geometry"]).buffer(0) for f in src["features"] if f["properties"].get("NAME") == c["name"]]).buffer(0)
              shp = polys_only(shp)  # some old-map shapes stay invalid after buffer(0)
              if "buffer" in c: shp = polys_only(shp.buffer(c["buffer"]))  # widen a coarse old-map shape (degrees)
            new = []
            for g, u, a3, iso in out:
                if ("adm0" in c and a3 not in c["adm0"]) or ("iso" in c and iso not in c["iso"]) or iso in c.get("iso_not", []) or ("from" in c and (keys[u] if u < len(keys) else "_none") not in c["from"]):
                    new.append((g, u, a3, iso)); continue
                if not g.is_valid: g = polys_only(g)  # an earlier cut can leave a self-touching ring
                if g is None: continue
                try:
                    hit = g.intersects(shp)
                except Exception:  # GEOS topology conflict: snap both to a fine grid and try again
                    g, shp = polys_only(shapely.set_precision(g, 1e-7)), polys_only(shapely.set_precision(shp, 1e-7))
                    if g is None: continue
                    hit = shp is not None and g.intersects(shp)
                if not hit:
                    new.append((g, u, a3, iso)); continue
                inside = polys_only(g.intersection(shp)); rest = polys_only(g.difference(shp))
                if inside is not None: new.append((inside, key_index[o["key"]], a3, iso))
                if rest is not None: new.append((rest, u, a3, iso))
            out = new
    if any(u == NONE for _, u, _, _ in out):
        keys.append("_none")
    out = [(g2, u, a3, iso) for g, u, a3, iso in out for g2 in [drop_slivers(g)] if g2 is not None]
    if year >= 840:
        out = split_parts(out, keys, NONE)
    feats = [{"type": "Feature", "properties": {"u": u}, "geometry": mapping(g)} for g, u, _, _ in out]
    json.dump({"type": "FeatureCollection", "keys": keys, "features": feats}, open(f"data/android/frag_{year}.geojson", "w"))
    print(year, "units", len(keys), "fragments", len(feats), "split provinces", split_count, round(time.time() - t1, 1), "s", flush=True)

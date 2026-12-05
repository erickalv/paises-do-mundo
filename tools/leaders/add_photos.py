"""Adds to leaders.json the portrait and article of each leader ("lp" for "l", "hp" for "h"): [year0, year1, "Commons file|lang:Title"],
from leaders/people.json ("Name|year0|year1" -> "Commons file|lang:Title|Wikidata id"). people.json links a leader span to one
Wikidata person only when that person is the single human whose label or alias is the name, was alive and at most 90 years old
at the start of the span and held a post or noble title (P39/P97) in those years (see leaders/photos/README.md).
Pictures that are coins, seals, stamps, tombs or signatures are left out (the card then shows a silhouette)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
NOT_PORTRAIT = re.compile(r"coin|dinar|dirham|denier|denar|solidus|tetradrachm|drachm|stamp|seal|sigil|signature|signatur|tomb|grave|mausole|sarcoph|coat of arms|wappen|blason|monogram|tughra|map\b|mapa|cenotaph|türbe|turbe|gravestone|epitaph", re.I)

def add(path):
    L = json.load(open(path))
    P = json.load(open(os.path.join(HERE, "people.json")))
    for key, pk in (("l", "lp"), ("h", "hp")):
        out = {}
        for unit, sp in L[key].items():
            rows = []
            for y0, y1, nm in sp:
                v = P.get(f"{nm}|{y0}|{y1}")
                if not v: continue
                f, w, _q = v.split("|")
                if NOT_PORTRAIT.search(f): f = ""
                if f or w: rows.append([y0, y1, f + "|" + w])
            if rows: out[unit] = rows
        L[pk] = out
    json.dump(L, open(path, "w"), ensure_ascii=False, separators=(",", ":"))
    print("fotos de líderes:", sum(1 for k in ("lp", "hp") for v in L[k].values() for r in v if not r[2].startswith("|")))

if __name__ == "__main__":
    import sys
    add(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "../../android/app/src/main/assets/leaders.json"))

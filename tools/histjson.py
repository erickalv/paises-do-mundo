"""Reads history.json and expands the compact eras to the full form: each era with "u" as a list of unit rows and "m"
as the unit index of every unit of its snapshot map (see hist-compact.mjs). Also reads the older "u"/"md" form."""
import json


def load_history(path):
    h = json.load(open(path, encoding="utf-8"))
    if "U" in h:
        U, last = h.pop("U"), {}
        for e in h["eras"]:
            if "g" in e or "gd" in e:
                if "g" in e:
                    g = e.pop("g")
                else:
                    g = list(last[e["s"]]); gd = e.pop("gd")
                    for i in range(0, len(gd), 2): g[gd[i]] = gd[i + 1]
                last[e["s"]] = g
                code, u = {}, []
                for r in g:
                    if r not in code: code[r] = len(u); u.append(U[r])
                e["u"], e["m"] = u, [code[r] for r in g]
                continue
            e["u"] = [U[i] for i in e["u"]]
            if "md" in e:
                m = list(last[e["s"]]); md = e.pop("md")
                for i in range(0, len(md), 2): m[md[i]] = md[i + 1]
                e["m"] = m
            last[e["s"]] = e["m"]
    return h

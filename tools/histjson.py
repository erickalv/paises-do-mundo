"""Reads history.json and expands the compact eras (U table and "md" changes) to the full form: each era with "u" as a
list of unit rows and "m" as the full list (see build-android-assets.mjs)."""
import json


def load_history(path):
    h = json.load(open(path, encoding="utf-8"))
    if "U" in h:
        U, last = h.pop("U"), {}
        for e in h["eras"]:
            e["u"] = [U[i] for i in e["u"]]
            if "md" in e:
                m = list(last[e["s"]]); md = e.pop("md")
                for i in range(0, len(md), 2): m[md[i]] = md[i + 1]
                e["m"] = m
            last[e["s"]] = e["m"]
    return h

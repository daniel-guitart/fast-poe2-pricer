"""Reference pricer for the poe2-fastsell data files.

This is the logic Exiled Exchange 2 should run (ported to TypeScript). It reads
data/common.json and data/classes/*.json and turns one parsed item into a fast-sale
listing price per league tranche.

Usage:
    python3 pricer/pricer.py item.json [--day N] [--rate EX_PER_DIV]
    python3 pricer/pricer.py --examples

Item format: see docs/data-format.md ("Pricer input").
"""
import argparse
import glob
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
EXPLICIT_TYPES = {"explicit", "fractured", "desecrated", "crafted"}


# ------------------------------------------------------------------ loading
def load_db(data_dir=DATA):
    common = json.load(open(os.path.join(data_dir, "common.json"), encoding="utf-8"))
    classes = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob(os.path.join(data_dir, "classes", "*.json")))]
    return common, classes


def find_class(classes, item):
    cat, base = item.get("category"), item.get("base", "")
    for c in classes:
        if cat not in c["ee2Categories"]:
            continue
        if "appliesToBases" in c and base not in c["appliesToBases"]:
            continue
        return c
    return None


def resolve_variant(cls, item):
    """Apply per-category overrides (martial and caster weapons)."""
    pseudo = dict(cls["pseudo"])
    weights_add, confidence, note = {}, None, None
    v = cls.get("variants", {}).get(item.get("category"))
    if v:
        pseudo.update(v.get("pseudo", {}))
        weights_add = v.get("weightsAdd", {})
        confidence, note = v.get("confidence"), v.get("note")
    return pseudo, weights_add, confidence, note


# ------------------------------------------------------------------ scoring
def stat_value(values):
    if not values:
        return 0.0
    return sum(values) / len(values) if len(values) == 2 else values[0]


def pseudo_values(cls, pseudo_cfg, item, counted_types):
    acc = {}
    for s in item.get("stats", []):
        if s.get("type", "explicit") not in counted_types:
            continue
        cfg = cls["stats"].get(s["ref"])
        if not cfg:
            continue
        key = cfg["pseudo"]
        v = stat_value(s.get("values", []))
        if "normalize" in cfg:  # roll quality of this one mod, 0..1 (jewels)
            lo, hi = cfg["normalize"]
            v = max(0.0, min(1.0, (v - lo) / (hi - lo))) if hi > lo else 1.0
        v *= cfg.get("factor", 1)
        if pseudo_cfg.get(key, {}).get("agg") == "max":
            acc[key] = max(acc.get(key, 0), v)
        else:
            acc[key] = acc.get(key, 0) + v
    return acc


def quality(pseudo_cfg, key, p):
    cfg = pseudo_cfg.get(key)
    if cfg is None:
        return 0.0
    if cfg.get("derived") == "max":
        return max(quality(pseudo_cfg, k, p) for k in cfg["of"])
    if key not in p:
        return 0.0
    span = cfg["cap"] - cfg["floor"]
    return max(0.0, min(1.0, (p[key] - cfg["floor"]) / span)) if span else (1.0 if p[key] >= cfg["cap"] else 0.0)


def gate_ok(pseudo_cfg, gate, p):
    def one(c):
        if "minQ" in c:
            return quality(pseudo_cfg, c["pseudo"], p) >= c["minQ"]
        return p.get(c["pseudo"], 0) >= c["minValue"]
    ok = True
    if "allOf" in gate:
        ok = ok and all(one(c) for c in gate["allOf"])
    if "anyOf" in gate:
        ok = ok and any(one(c) for c in gate["anyOf"])
    return ok


def archetype_scores(cls, pseudo_cfg, weights_add, p, exponent, base_cfg):
    out = []
    for a in cls["archetypes"]:
        if not gate_ok(pseudo_cfg, a["gate"], p):
            continue
        w = dict(a["weights"])
        for k, dv in weights_add.items():
            w[k] = max(0, w.get(k, 0) + dv)
        total = sum(w.values()) or 1
        s = 100 * sum(wt * quality(pseudo_cfg, k, p) ** exponent for k, wt in w.items()) / total
        s += base_cfg.get("bonusPoints", {}).get(a["id"], 0)
        out.append((min(s, 100), a))
    return out


def band_price(bands, score, tranche):
    for i, b in enumerate(bands):
        nxt = bands[i + 1] if i + 1 < len(bands) else None
        if nxt is None or score < nxt["minScore"]:
            lo = b["fair"][tranche]
            if nxt is None:
                return lo, b
            t = (score - b["minScore"]) / (nxt["minScore"] - b["minScore"])
            return lo + (nxt["fair"][tranche] - lo) * t, b
    raise ValueError("bands must start at minScore 0")


# ------------------------------------------------------------------ listing
def listing_text(common, fair_div, tranche, rate, manual):
    lst = common["listing"]
    if manual or fair_div >= lst["manualAboveDiv"]:
        return f"CHECK TRADE (estimate {fair_div:.0f} div)"
    div = fair_div * (1 - lst["discount"][tranche])
    rd = lst["roundDown"]
    if div < lst["convertBelowDiv"]:
        ex = div * rate
        steps = [s for s in rd["exSteps"] if s <= ex]
        if not steps or steps[-1] < lst["minListEx"]:
            return "vendor"
        return f"{steps[-1]} ex"
    step = rd["divStepBelow5"] if div < 5 else rd["divStepBelow20"] if div < 20 else rd["divStepAbove20"]
    return f"{math.floor(div / step) * step:g} div"


def tranche_for_day(common, day):
    for t in common["tranches"]:
        if day >= t["fromDay"] and (t["toDay"] is None or day <= t["toDay"]):
            return t["id"]
    return common["tranches"][-1]["id"]


# ------------------------------------------------------------------ main entry
def price_item(common, classes, item, rate=150):
    """Return a dict with the listing per tranche and the reasons behind it."""
    res = {"tranches": {}, "reasons": []}
    tranches = [t["id"] for t in common["tranches"]]
    mods = common["modifiers"]

    def every(text):
        res["tranches"] = {t: text for t in tranches}
        return res

    rarity = item.get("rarity", "rare")
    if item.get("unidentified"):
        res["reasons"].append("unidentified")
        return every("IDENTIFY FIRST")
    if rarity == "unique":
        res["reasons"].append("unique: use EE2 trade / poe.ninja lookup")
        return every("USE TRADE LOOKUP")

    cls = find_class(classes, item)
    if not cls:
        res["reasons"].append("no class file for this item type")
        return every("NO DATA")
    res["class"] = cls["id"]
    base_cfg = cls.get("bases", {}).get(item.get("base"), {})
    exceptional = bool(item.get("sockets")) and item["sockets"].get("current", 0) > item["sockets"].get("normal", 0)

    if base_cfg.get("manual"):
        res["reasons"].append(base_cfg.get("note", "base flagged for manual pricing"))
        return every("CHECK TRADE")
    pattern = cls.get("manualIfTextMatches")
    if pattern and re.search(pattern, item.get("rawText", "")):
        res["reasons"].append("special mod present: " + cls.get("manualIfTextMatchesNote", pattern))
        return every("CHECK TRADE")

    # ---- white items: only bases listed in whiteBases are worth anything
    if rarity == "normal":
        wb = cls.get("whiteBases", {})
        ok_base = wb.get("bases") == "any" or item.get("base") in (wb.get("bases") or [])
        ok_ilvl = wb.get("anyIlvl") or item.get("ilvl", 0) >= wb.get("minIlvl", 0)
        ok_exc = wb.get("requires") != "exceptional" or exceptional
        if not (ok_base and ok_ilvl and ok_exc):
            res["reasons"].append("white base not on the class whiteBases list")
            return every("vendor")
        for t in tranches:
            fair = wb["fair"][t]
            res["tranches"][t] = listing_text(common, fair, t, rate, False) if fair > 0 else "vendor"
        res["reasons"].append(wb.get("note", "listed white base"))
        return res

    # ---- magic and rare
    pseudo_cfg, weights_add, v_conf, v_note = resolve_variant(cls, item)
    if v_conf == "none":
        res["reasons"].append(v_note or "item type not in the drop pool")
        return every("CHECK TRADE")
    counted = set(common["scoring"]["statTypesCounted"])
    p = pseudo_values(cls, pseudo_cfg, item, counted)
    res["pseudo"] = {k: round(v, 1) for k, v in p.items()}
    exponent = cls.get("exponent", common["scoring"]["exponent"])
    scored = archetype_scores(cls, pseudo_cfg, weights_add, p, exponent, base_cfg)
    res["scores"] = {a["id"]: round(s, 1) for s, a in scored}
    if not scored:
        res["reasons"].append("no archetype gate passed (missing the slot's key mod)")
        return every("vendor")

    if item.get("fractured") and max(s for s, _ in scored) >= 35:
        res["reasons"].append(mods["fractured"]["why"])
        return every("CHECK TRADE")

    limits = base_cfg.get("affixLimits", cls["affixLimits"])
    n_explicit = item.get("explicitModCount")
    if n_explicit is None:
        n_explicit = sum(1 for s in item.get("stats", []) if s.get("type", "explicit") in EXPLICIT_TYPES)
    open_aff = max(0, limits["prefix"] + limits["suffix"] - n_explicit)
    res["openAffixes"] = open_aff

    bands = cls.get("priceBands", common["priceBands"])
    for t in tranches:
        best = None
        for s, a in scored:
            fair, band = band_price(bands, s, t)
            fair *= a["priceMult"] * cls["classMult"][t] * base_cfg.get("baseMult", 1.0)
            if best is None or fair > best[0]:
                best = (fair, band, a, s)
        fair, band, a, s = best
        if item.get("corrupted"):
            fair *= mods["corrupted"]["mult"]
        elif cls.get("openAffixBonus", True) and not item.get("mirrored") and open_aff and s >= 35:
            oa = mods["openAffix"]
            f = next(x["factor"] for x in oa["ilvlFactor"] if item.get("ilvl", 0) >= x["minIlvl"])
            fair *= 1 + oa["bonus"][t] * min(open_aff, 2) / 2 * f
        if exceptional:
            fair *= mods["exceptional"]["mult"]
        res["tranches"][t] = listing_text(common, fair, t, rate, band.get("manual", False))
        res.setdefault("fair", {})[t] = round(fair, 3)
        res.setdefault("best", {})[t] = f"{a['id']} {s:.0f} ({band['id']})"
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("item", nargs="?")
    ap.add_argument("--day", type=int, help="league day; prints only that tranche")
    ap.add_argument("--rate", type=float, default=150, help="exalts per divine (EE2 supplies the live rate)")
    ap.add_argument("--examples", action="store_true")
    args = ap.parse_args()
    common, classes = load_db()
    if args.examples:
        items = json.load(open(os.path.join(HERE, "examples.json"), encoding="utf-8"))
    elif args.item:
        items = [json.load(open(args.item, encoding="utf-8"))]
    else:
        ap.print_help()
        return
    for it in items:
        r = price_item(common, classes, it, args.rate)
        print(f"== {it.get('name', it.get('base'))} [{it.get('category')}, {it.get('rarity')}, ilvl {it.get('ilvl')}]")
        if "scores" in r:
            print(f"   scores {r['scores']}  open affixes {r.get('openAffixes')}")
        if r["reasons"]:
            print(f"   note: {'; '.join(r['reasons'])}")
        tids = [tranche_for_day(common, args.day)] if args.day else list(r["tranches"])
        print("   " + " | ".join(f"{t}: {r['tranches'][t]}" for t in tids))


if __name__ == "__main__":
    main()

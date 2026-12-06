"""Download the mod tier tables from poe2db.tw and save them as JSON.

Run this after every patch (first: when 1.0 launches on 2026-12-11), then compare the
new top tiers with the floor/cap values in data/classes/*.json.

Usage:
    python3 tools/fetch_poe2db_tiers.py                 # all pages below
    python3 tools/fetch_poe2db_tiers.py Rings Amulets   # only some pages
    python3 tools/fetch_poe2db_tiers.py --from-cache    # parse HTML saved in tools/cache/<Page>.html

How it works: every poe2db item-class page embeds its full mod list as JSON in a
`new ModsView({...})` call. This script cuts that JSON out and keeps the normal
(craftable/droppable) mods plus desecrated mods, with item level, weight and ranges.

If poe2db blocks the script (HTTP 403 / Cloudflare), open the page in a browser,
save it as tools/cache/<Page>.html and use --from-cache.

Only uses the Python standard library. Status: the parsing logic was checked in a
browser against the live pages on 2026-12-06; this Python port was not run against
the live site from the machine that wrote it.
"""
import html
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "tiers")
CACHE = os.path.join(HERE, "cache")
BASE_URL = "https://poe2db.tw/us/"

PAGES = [
    "Rings", "Amulets", "Belts",
    "Boots_str", "Boots_dex", "Boots_int", "Gloves_str", "Gloves_dex", "Gloves_int",
    "Helmets_str", "Helmets_dex", "Helmets_int",
    "Body_Armours_str", "Body_Armours_dex", "Body_Armours_int", "Body_Armours_str_dex",
    "Shields_str", "Shields_str_dex", "Shields_str_int", "Bucklers", "Foci", "Quivers",
    "Bows", "Crossbows", "Quarterstaves", "Talismans", "Spears", "One_Hand_Maces", "Two_Hand_Maces",
    "Flails", "Daggers", "One_Hand_Swords", "Two_Hand_Swords", "One_Hand_Axes",
    "Wands", "Staves", "Sceptres",
    "Ruby", "Emerald", "Sapphire", "Diamond", "Time-Lost_Ruby", "Time-Lost_Emerald", "Time-Lost_Sapphire",
]
NUM = re.compile(r"\(?-?[\d.]+—-?[\d.]+\)?|-?[\d.]+")
TAG = re.compile(r"<[^>]+>")


def fetch(page):
    if "--from-cache" in sys.argv:
        with open(os.path.join(CACHE, page + ".html"), encoding="utf-8") as f:
            return f.read()
    req = urllib.request.Request(BASE_URL + page, headers={
        "User-Agent": "Mozilla/5.0 (poe2-fastsell tier fetcher; contact via GitHub)",
        "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def extract_modsview(text):
    """Return the JSON object passed to `new ModsView(...)`, or None."""
    i = text.find("new ModsView(")
    if i < 0:
        return None
    j = text[i + len("new ModsView("):]
    depth, in_str, esc = 0, False, False
    for k, c in enumerate(j):
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return json.loads(j[:k + 1])
    return None


def clean(text_html):
    return re.sub(r"\s+", " ", html.unescape(TAG.sub("", text_html))).strip()


def ranges(text):
    out = []
    for m in NUM.findall(text):
        m = m.strip("()")
        if "—" in m:
            lo, hi = m.split("—")
            out.append([float(lo), float(hi)])
        else:
            out.append([float(m), float(m)])
    return out


def convert(mv, group):
    mods = []
    for m in mv.get(group) or []:
        text = clean(m.get("str", ""))
        gen = m.get("ModGenerationTypeID")
        mods.append({
            "name": m.get("Name"),
            "family": m.get("ModFamilyList", []),
            "side": "prefix" if gen == "1" else "suffix" if gen == "2" else gen,
            "ilvl": int(m.get("Level", 0)),
            "weight": int(m["DropChance"]) if str(m.get("DropChance", "")).isdigit() else None,
            "text": text,
            "template": NUM.sub("#", text),
            "ranges": ranges(text),
        })
    mods.sort(key=lambda x: (x["template"], x["ilvl"]))
    return mods


def main():
    pages = [a for a in sys.argv[1:] if not a.startswith("--")] or PAGES
    os.makedirs(OUT, exist_ok=True)
    for page in pages:
        try:
            mv = extract_modsview(fetch(page))
        except Exception as e:  # network or parse problem: report and continue
            print(f"{page}: FAILED ({e})")
            continue
        if not mv:
            print(f"{page}: no ModsView data on the page")
            continue
        data = {"page": BASE_URL + page, "fetched": time.strftime("%Y-%m-%d"),
                "normal": convert(mv, "normal"), "desecrated": convert(mv, "desecrated")}
        with open(os.path.join(OUT, page + ".json"), "w", encoding="utf-8") as f:
            json.dump(data, f, indent=1, ensure_ascii=False)
        print(f"{page}: {len(data['normal'])} normal, {len(data['desecrated'])} desecrated mods")
        time.sleep(1.5)  # be polite to poe2db


if __name__ == "__main__":
    main()

"""Check every stat used in data/classes/*.json against Exiled Exchange 2's stat list,
and write data/stat_index.json (stat text -> EE2 stat id + trade ids).

Usage:
    python3 tools/validate_refs.py path/to/exiled-exchange-2

Run it after every EE2 update or after editing a class file. Exit code 1 if a stat is unknown.
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ee2 = sys.argv[1]
    stats_file = os.path.join(ee2, "renderer", "public", "data", "en", "stats.ndjson")
    refs = {}
    with open(stats_file, encoding="utf-8") as f:
        for line in f:
            d = json.loads(line)
            refs[d["ref"]] = d

    index, missing = {}, []
    for path in sorted(glob.glob(os.path.join(DATA, "classes", "*.json"))):
        cls = json.load(open(path, encoding="utf-8"))
        for ref in cls["stats"]:
            if ref not in refs:
                missing.append((os.path.basename(path), ref))
                continue
            d = refs[ref]
            index[ref] = {"ee2Id": d.get("id"), "tradeIds": d["trade"]["ids"]}

    out = os.path.join(DATA, "stat_index.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(index.items())), f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"{len(index)} stats matched, written to data/stat_index.json")
    for file, ref in missing:
        print(f"UNKNOWN in {file}: {ref!r}")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()

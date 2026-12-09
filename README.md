# poe2-fastsell

Item value data for Path of Exile 2, built to be plugged into [Exiled Exchange 2](https://github.com/Kvan7/Exiled-Exchange-2) (the PoE2 fork of Awakened PoE Trade). When you price-check an item, the tool should instantly show a **fast-sale listing price** for fixed-price stash tabs, based on the item's mods, item level, rarity and open affixes, for the current point in the league.

Status (9 Dec 2026): data model, data for every gear class and jewels, a reference pricer in Python and tests are done. **Not done:** the EE2 integration (TypeScript) and price calibration against live trade data. Mod data is from patch 0.5, adjusted where the 1.0 patch notes (9 Dec 2026) give new numbers; re-check everything with poe2db after 1.0 launches on 11 Dec 2026.

## What is in the repo

| Path | What it is |
| --- | --- |
| `docs/valuation-guide.md` | The knowledge base: what makes PoE2 items valuable, synthesised from 10 videos and checked against poe2db. Start here. |
| `docs/pricing-model.md` | How the guide became a pricing model: archetypes, scores, bands, tranches, underpricing, confidence, calibration plan. |
| `docs/data-format.md` | Field-by-field reference for the JSON files and the pricer's input and output. |
| `data/common.json` | Shared settings: tranches, discounts, rounding, default price bands, modifiers. |
| `data/classes/*.json` | One file per item class: rings, amulets, belts, boots, gloves, helmets, body armours, shields (and bucklers), foci, quivers, martial weapons, caster weapons, jewels, Time-Lost jewels. |
| `data/stat_index.json` | Generated: stat text -> EE2 stat id and trade ids. |
| `pricer/pricer.py` | Reference implementation of the pricing logic (standard-library Python). Port this to TypeScript inside EE2. |
| `pricer/examples.json`, `pricer/examples_output.txt` | 26 example items across all classes and what the pricer says about them. |
| `tests/test_pricer.py` | Basic checks (`python3 -m unittest discover tests`). |
| `tools/validate_refs.py` | Checks every stat in the class files exists in EE2's stat list; regenerates `data/stat_index.json`. |
| `tools/fetch_poe2db_tiers.py` | Downloads mod tier tables from poe2db into `data/tiers/` (run after each patch). |

## Quick start

```bash
python3 pricer/pricer.py --examples            # price the 26 example items
python3 pricer/pricer.py my_item.json --day 5  # price one item for league day 5
python3 -m unittest discover tests

git clone https://github.com/Kvan7/Exiled-Exchange-2 ../exiled-exchange-2
python3 tools/validate_refs.py ../exiled-exchange-2   # after editing class files or updating EE2
python3 tools/fetch_poe2db_tiers.py                   # after a patch; writes data/tiers/
```

No dependencies beyond Python 3.9+.

## The model in one paragraph

Each item class has a few **archetypes** (buyer types, for example "attack ring" or "+minion helmet"). An archetype only applies if the slot's **key mod** is present (movement speed on boots, flat damage on rings). Mods are summed into trade-style **pseudo stats** (total resistance, best flat damage), each scored 0-1 between a floor and the top roll, and weighted into a 0-100 score. The score maps to a **price band** with a fair price for each **tranche** (league days 1-3, 4-10, 11+). Multipliers adjust for class, base, exceptional sockets, corruption and open affixes. The listing price is the fair price minus 15%, 20% or 30% so it sells fast. Strong items (score 80+ or 10+ divines) are never auto-priced; the tool says "check trade".

## Next steps for whoever continues

1. **Calibrate prices before trusting them.** Gear band prices are estimates, not market data (only the jewel bands come from real listings). At 1.0 launch, sample trade listings per class and band and adjust `priceBands` and `classMult`. See `docs/pricing-model.md`.
2. **Re-check the data at 1.0.** Run `tools/fetch_poe2db_tiers.py`, compare top tiers with `floor`/`cap` in the class files, run `tools/validate_refs.py` against the 1.0 version of EE2.
3. **Integrate into EE2.** Port `pricer/pricer.py` to TypeScript and feed it EE2's `ParsedItem` (`renderer/src/parser/ParsedItem.ts`: category, rarity, itemLevel, isCorrupted, isFractured, isUnidentified, statsByType, augmentSockets). A natural place for the result is next to the existing price prediction in `renderer/src/web/price-check/` (checked at EE2 commit cca30662, Sep 2026). The data files can ship as JSON under `renderer/public/data/`.
4. **League day.** The pricer needs the league start date to pick the tranche; make it a setting.
5. **Upgrades.** DPS-based weapon scoring (EE2 already computes DPS), more classes (charms, flasks, sceptres), and per-league chance-base lists.

## Sources and caveats

All sources are listed in `docs/valuation-guide.md`. Mod numbers come from [poe2db](https://poe2db.tw/us/) (patch 0.5). Video knowledge is from creators' public YouTube videos; their prices are snapshots from mid-2026.

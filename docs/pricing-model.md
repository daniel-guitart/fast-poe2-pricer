# Pricing model

Every item gets a fast-sale listing price from its mods, item level, rarity and open affixes, in three league-day tranches. The price is what the item's best buyer would pay, minus a discount so it sells in minutes.

## How a price is computed

1. **Find the class file** for the item's EE2 category (`data/classes/*.json`, field `ee2Categories`; jewels also match on base name).
2. **Short-cuts first.** Unidentified: "identify first". Unique: use EE2's existing trade lookup. White items: only the bases in the class's `whiteBases` list have a price. A fractured item with a decent score, a base flagged `manual`, or an item type that is not in the drop pool gets "check trade".
3. **Pseudo stats.** Each mod line is mapped (by EE2's stat text) to a pseudo stat such as total elemental resistance, best flat elemental damage or movement speed. Implicits count, as they do on the trade site. Two-number mods ("Adds 10 to 20") count as their average.
4. **Archetypes = buyer types.** Each class has 1 to 7 archetypes (for rings: attack, defence, rarity, caster). An archetype only applies if its gate passes: the slot's key mod must be there (an attack ring needs a decent flat damage roll; boots need 25%+ movement speed for the main archetype).
5. **Score 0 to 100 per archetype.** For each pseudo stat, quality `q = (value - floor) / (cap - floor)`, clamped to 0-1. Score = weighted average of `q^1.3` (jewels use exponent 1.0 and per-mod roll quality instead of floor/cap totals).
6. **Band price.** The score falls into a band (vendor, low, decent, good, great, top) with a fair price per tranche, interpolated inside the band. Jewels have their own bands, anchored to prices seen in the videos.
7. **Multipliers.** fair = band price x archetype `priceMult` x class `classMult[tranche]` x base `baseMult`, then x1.25 for exceptional bases, x0.85 if corrupted, or + an open-affix bonus (30/20/10% by tranche, scaled by item level: full at 75+, 60% at 65-74).
8. **Listing price.** fair x (1 - discount), rounded down. Anything at score 80+ (top band) or with a fair value of 10+ divines shows "check trade" instead of an auto price.

## Tranches

| Tranche | Days | Market |
| --- | --- | --- |
| d1_3 | 1 to 3 | Few listings, most players still levelling; anything usable sells |
| d4_10 | 4 to 10 | Atlas progression; supply grows fast; mid items lose value daily |
| d11p | 11+ | Saturated; only strong items hold value; top items keep or gain value with inflation |

Low and mid bands fall over the league; the top band holds, because inflation lifts top items (Viking0071).

## Underpricing

| Tranche | Discount | Why |
| --- | --- | --- |
| d1_3 | 15% | Few competing listings and demand above supply; prices are rising, so a deeper cut gives away more than it gains |
| d4_10 | 20% | Supply grows daily and comparable listings appear; you need to be clearly cheaper |
| d11p | 30% | Many near-identical listings and price fixers; only the cheapest few sell quickly |

Buyers filter by mods and sort by price, so the first few matching listings sell. To sell in minutes, an item has to sit at or below the cheapest real comparable listing, which is usually under the typical price because sellers undercut each other. The discount also absorbs part of the model's own error. The percentages are a judgement, not measured.

Relisting: if an item listed by the tool is still unsold after 6 hours, the overlay should suggest the next lower step (`listing.relist`; XTheFarmerX lowers unsold items every few hours).

Rounding: exalt steps of about 10% below 2 divines (prices under 2 div are shown in exalts using EE2's live rate), then 0.25 div steps to 5, 1 div to 20, 5 div above. Under 2 exalts: vendor.

## Class multipliers

Relative price level of each class against rings (the baseline), per tranche.

| Class file | d1_3 | d4_10 | d11p | Reason |
| --- | --- | --- | --- | --- |
| rings | 1.0 | 1.0 | 1.0 | Baseline |
| amulets | 1.3 | 1.3 | 1.4 | +3 skills give the highest jewellery ceiling |
| belts | 1.5 | 0.6 | 0.2 | Peak in the first days, then uniques take the slot |
| boots | 1.4 | 1.0 | 0.8 | Movement speed sells from day one |
| gloves | 1.0 | 0.8 | 0.8 | Tier 2 slot |
| helmets | 0.8 | 0.7 | 0.6 | Needs 4-5 good lines |
| body_armours | 0.9 | 0.8 | 0.7 | Needs 4-5 good lines, high ceilings |
| shields | 0.6 | 0.5 | 0.4 | Tier 3 |
| foci | 0.6 | 0.5 | 0.5 | Tier 3, not covered in detail |
| quivers | 0.7 | 0.6 | 0.5 | Bow builds only |
| martial_weapons | 1.5 | 1.5 | 1.5 | Tier 1, highest ceiling |
| caster_weapons | 1.5 | 1.5 | 1.5 | Tier 1, + levels are huge |
| jewels | own bands | | | Anchored to Conner Converse's prices |
| timelost_jewels | own bands x0.8 | | | Anchored to Zen_M's 0.5 prices; x0.8 for the 30% radius cut in 1.0 (estimate) |

## Confidence

- **Structure, gates, floors and caps:** based on the guide and poe2db 0.5 data. Medium to high confidence.
- **Band prices and class multipliers:** estimates. None of the gear videos priced specific rares, so these are starting guesses. Jewel bands are the exception (anchored to real listings).
- **Each archetype has a `confidence` field.** "low" means the guide barely covers it; "none" (some weapon types) means the item type does not seem to drop in 0.5 and always shows "check trade".

## Calibration plan

1. In the first hours of a league, and again on days 4 and 11, sample live trade listings for each class, archetype and band (EE2 already runs trade searches) and fit `priceBands` and `classMult` to them. Search the way buyers do: only valued stats, pseudo totals such as total elemental resistance, minimums about 10% below the item's rolls (XTheFarmerX).
2. Log how long items listed at each discount take to sell, and tune `listing.discount`.
3. Re-pull mod tiers with `tools/fetch_poe2db_tiers.py` after each patch and update `floor`/`cap` values where top tiers moved.

## Patch 1.0

Where the 1.0 patch notes give numbers, the class files use them (caster + levels and caps, martial crit as % increased with a conversion factor, two-hand flat damage -9%, body life 250, amulet and ring damage, quiver and cast speed tiers, the new belt flask prefix, gloves crit chance). Each changed class file has a `patch10` list. Mods whose new wording or values aren't published (caster "more damage" prefixes, 18 new weapon suffixes, new jewel and Time-Lost mods, new caster suffixes, Traps) are not in the data yet: add them after launch and re-run `tools/validate_refs.py`.

## Known gaps

- Martial weapons are scored on mods, not DPS. EE2 already computes DPS (`ParsedItem.weaponPHYSICAL`, `weaponELEMENTAL`, `weaponAS`, `weaponCRIT`); a DPS-based score per base would be better.
- Charms, flasks, sceptres, waystones, tablets, gems and currency are not covered by the guide and have no class file.
- One crafted (essence) mod and one desecrated mod are allowed per item; the open-affix bonus does not yet check whether those are already used.
- Open affixes are counted from mod lines; hybrid mods (two lines, one mod) overcount unless the caller passes `explicitModCount`.
- Zen_M saw double crit chance Time-Lost jewels listed far above crit chance + crit damage at similar rolls; the model treats them the same.

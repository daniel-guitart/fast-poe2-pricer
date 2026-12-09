# PoE2 Item Valuation Guide (step 1: video synthesis)

As of 9 Dec 2026. Exported from the project's Claude Doc; the doc is the original.

## Scope and source weighting

This guide turns ten videos (six on gear, four on jewels) into valuation rules for a price-highlight tool. All mod numbers are checked against poe2db, and they are patch 0.5 values. PoE2 1.0 launches on 11 Dec 2026 with a new league (Conquerors of Wraeclast). Its patch notes (published 9 Dec) are summarised in the next section; numbers they don't mention stay at 0.5 values until poe2db updates.

| # | Video | Creator | Date / patch | Weight | What it adds |
| --- | --- | --- | --- | --- | --- |
| 1 | [How Top Players Get Fully Geared On League Start](https://www.youtube.com/watch?v=I0dD-5I_xlw) | Mirror Tier (Viking0071) | 27 May 2026, written just before 0.5 | Main | Map tier and item level breakpoints per slot, the "good stat" formula, cheap crafting, investment ladder |
| 2 | [Simple Methods For MASSIVE Divines](https://www.youtube.com/watch?v=N1JwMhKnJxk) | Mirror Tier (Viking0071) | 2 Jun 2026, 0.5 live | Main | Real craft-and-sell evidence with prices, exceptional bases, rarity demand, fracture trick |
| 3 | [The Beginner's Guide to Evaluating Loot](https://www.youtube.com/watch?v=L03sZP_NoX0) | MisoxShiru | 0.5 era (date not captured) | Main | The most systematic pickup framework: slot value tiers, item level 75 vs 82 per slot, exceptional and chanceable bases |
| 4 | [How to Determine "Good" Items](https://www.youtube.com/watch?v=Ei8LHjIGL9Q) | Woolie | 18 Dec 2024, patch 0.1 | Low | General principles only; its tier numbering and some meta are outdated |
| 5 | [How To Get Rich Selling Items](https://www.youtube.com/watch?v=0Q_GKHmvpic) | Dopamine Hunter | 4 Jun 2026, 0.5 | Low | Glove prefix and suffix priorities, a simple appraisal method |
| 6 | [Complete beginner's guide to crafting: how to use your currency](https://www.youtube.com/watch?v=DupyxfXshrw) | XTheFarmerX | 9 Dec 2026, end of 0.5 | Main | Every crafting currency and when to use it, what makes each item type valuable, how to search trade for comparables and undercut |

Video 1 is the spine, with video 3 next to it as a main source. Video 1 explains what to farm and craft, while video 3 is closest to what the tool must do: judge one dropped item at a time. Video 2 is the best evidence of real sale prices. Viking0071 also wrote video 1 up as a [Mobalytics guide](https://mobalytics.gg/poe-2/guides/league-start-gearing-guide), used to confirm details.

Jewel sources, all used for the Jewels section: [Conner Converse](https://www.youtube.com/watch?v=7L9vNqEvr4s) (6 Jun 2026, high-end jewel crafting), [Zen_M](https://www.youtube.com/watch?v=IKC9DquM7GM) (9 Sep 2026, Time-Lost profit crafting with real sale prices), [Scorpius](https://www.youtube.com/watch?v=W4RuaAJYoZc) (25 Jun 2026, Time-Lost crafting steps and costs) and [GamerNemy](https://www.youtube.com/watch?v=lMqGYwx1ujA) (7 Jan 2026, patch 0.4, overview of jewel types and uniques). Zen_M carries the most weight for pricing because he shows actual listings and sales.

## Patch 1.0 changes (live 11 Dec 2026)

The [1.0 patch notes](https://pathofexile2.com/community/post/683) change several rules in this guide. The biggest: caster weapons lose + levels and move them to prefixes, crit chance leaves jewels, radius jewels shrink by 30%, martial crit mods become % increased, and two-handed flat damage drops by about 9%. Values the notes leave open (new weapon suffixes, new jewel mods, the new caster "more damage" prefixes) are not final; re-pull poe2db after launch.

| Area | 1.0 change | What it means for value |
| --- | --- | --- |
| Wands, staves, foci | + levels are now prefixes. Max: staff +4 all spells / +5 one type, wand +3 / +4, focus +1. Damage prefixes become "more damage" of a type, with lower values (not final). New suffixes are coming. Cast speed T1: wand and focus 28-30%, staff 43-48% | + levels stay the key mod but compete with damage for the 3 prefix slots. A +3/+4 wand or +4/+5 staff is now top; XTheFarmerX's "+6 to +7" bar no longer applies |
| Martial weapons | Crit chance mods become % increased local crit chance (T1 57-66%, was +4.41-5%). Two-handers deal about 1.3x a one-hander (was 1.4x) and their flat added damage mods are about 9% lower. 18 new weapon suffixes. Many base attack speeds, crit chances and damages changed. Gemini/Dyad/Twin Crossbow implicit is now "Rain skills fire an additional projectile"; Construct/Bleak/Desolate Crossbow now load an extra bolt | Old and new crit lines both exist (old items keep theirs). Two-hander caps drop. Base rankings need a fresh look |
| New weapon classes | One- and two-hand Swords (20+ bases each), Daggers (20+), Traps (new class), for the Duelist and Shadow | Not obtainable in 0.5: no price history at all |
| Gloves | Crit damage bonus can no longer roll; crit chance can | Attack gloves: crit chance replaces crit damage |
| Body armours | T1 max life 225-250 (was 200-214) | Higher life ceiling |
| Amulets, rings | Amulet % spell damage T1 39-45% (was 27-30); ring % elemental/chaos damage T1 35-40% (was 27-30); jewellery cast speed T1 21-24% (was 25-28) | Caster jewellery gains value |
| Quivers | Flat fire, cold and lightning to attacks removed; projectile speed T1 36-40%; bow damage T1 41-45% | Only physical flat damage remains |
| Belts | New prefix: flasks gain up to +0.56-0.62 charges per second; implicit charm slots now +1-2; up to 6 charm slots; flask investment buffed | A new valuable belt prefix for flask builds |
| Shields | Split into Tower Shields, Crest Shields and Targes (Targes grant Parry), plus Bucklers | Class names change on trade and in EE2 |
| Jewels | Crit chance can no longer roll on jewels; weapon- and skill-specific crit damage gone; generic crit damage and crit ailment effect roll on all jewel types; weapon-specific attack speed gone; most ranges narrower; 16 new jewel mods | 0.5 crit jewels become legacy items. New crit jewels revolve around crit damage, and narrower ranges shrink the gap between mid and max rolls. Not stated: whether Time-Lost notable crit chance lines are affected |
| Radius jewels | Radius of every radius jewel -30%, existing items included. Ancient Potent Liquid Melancholy now gives Large (was Very Large) with 25% reduced effect of small passives. Liquid Contempt's +1 prefix/suffix mods are now fractured. 14 new Time-Lost mods | Time-Lost jewels lose value and Very Large gets harder. Conner Converse's 5-mod method likely stops working, because the +1 suffix mod can no longer be removed |
| Fracturing | Fracturing Orb needs 4 fracturable mods; desecrated mods can't be fractured; Essence of the Breach adds +20% max quality as a fractured mod; a new league material reforges unwanted mods into random fractured ones | Viking0071's fracture setup (desecrate one mod for 1-in-3 odds) no longer works |
| Abyss and Ritual | Abyssal omens become chance drops that scale with quantity, at a lower base chance; four Chaotic Ritual omens removed | Omens of Abyssal Echoes and Light are likely to get scarcer (Viking0071's savings ladder) |
| Quality and uniques | Item quality hard cap 50% (was 40%). Many uniques reworked; Headhunter's attributes halved, with a new corruption outcome | Heavy Belt keeps its chance value; unique prices need fresh lookups |
| Market UI | Quick search turns off filters that are rarely useful; filters can be toggled; Waystones show their monster level | In-game comparables now follow XTheFarmerX's search advice by default |

Not mentioned in the notes: movement speed and resistance tiers, the item level breakpoints and map tier to monster level mapping. The guide keeps the 0.5 values for these until poe2db shows otherwise.

## The core value model

An item is worth money when it combines several in-demand mods, at high tiers, on the slot where those mods matter most. One good mod rarely sells an item; the exceptions are slot-exclusive mods at top rolls. All six gear videos agree on this, and they differ only in detail.

XTheFarmerX puts it as three factors that multiply: the base type, the right mods, and high tiers of those mods. If any one is weak (good mods on a bad base, or the right mods at low tiers), the item can be worthless.

The value drivers, in the order the tool should check them:

1. **Slot-exclusive "key" mod.** The mod a buyer shops that slot for: movement speed on boots, + skill levels on amulets and weapons, flat added damage on rings and gloves, +2 minion skills and crit chance on helmets. Without it, many slots are worth little (Woolie: life and two resistances on boots without movement speed is not valuable).
2. **Resistances.** Every build needs them. Viking0071 counts a resistance as useful from about 30% (in 0.5 that is the third-best tier, 31 to 35%). Chaos resistance is worth more than elemental, and poe2db confirms it is 4 times rarer (weight 250 vs 1000).
3. **Life and the defence that matches the base.** Strength bases want armour, dexterity bases evasion, intelligence bases energy shield. Viking0071's rule: "big number equals good". Attributes also sell in PoE2, more than in PoE1 (Woolie).
4. **Mod tier and roll.** The higher the tier, the rarer and more valuable. On poe2db, top-tier damage mods have weights of 25 to 200 against 1000 for ordinary mods, so they appear 5 to 40 times less often.
5. **Item level.** It caps which tiers an item can roll (next section). It matters most for white and magic bases that will be crafted.
6. **Base type.** Exceptional bases with extra sockets, chanceable bases and bases with strong implicits (section on bases).
7. **Open affixes and crafting potential.** An item can hold 3 prefixes and 3 suffixes. An item with two good mods and free slots is a crafting base and has value even before it is finished.
8. **Meta and timing.** Demand follows popular builds (check poe.ninja ladders) and the league stage: in 0.5 rarity was in demand, belts are worth most in the first days, and exceptional bases lost value as they flooded in.

## Item level and map tier breakpoints

Three item levels decide most of an item's ceiling: 65, 71 and 75, with 82 needed for the very top of some slots. Map tier sets monster level (tier 1 = 65, +1 per tier, tier 15 = 79), and monster level sets the item level of drops. Item level 82 needs a tier 16 map with an irradiated tablet in a corrupted or cleansed area with +1 to maps (MisoxShiru). Every number below was checked against poe2db's 0.5 mod tables.

| Item level | Where it drops (0.5) | What unlocks |
| --- | --- | --- |
| 65 | Tier 1 (Ancient Waystone) | Boots 30% movement speed. Top life on belts and helmets (150 to 174). Helmet +2 minion skills and top crit chance (30 to 34%). Gloves +2 melee skills, top attack speed (14 to 16%) and top crit damage (30 to 34%; crit damage leaves gloves in 1.0). Second-best flat damage on rings, gloves and quivers. |
| 71 | Tier 7 (Refined Waystone) | Second-best resistance tier (36 to 40%) on every slot. Viking0071: from here belts and body armours roll the same life and resistances as tier 15. |
| 75 | Tier 11 (Pristine Waystone) | Top flat added damage on rings, gloves and quivers (physical 12-19 to 22-32). Amulet +3 to spell, minion, melee or projectile skills, 7 to 8% life and top spell damage. Near-max flat physical on bows and other martial weapons. |
| 78 to 81 | Tier 15 and 16 | Wand +4 to all spells (78; +3 max in 1.0). Body armour 200 to 214 life (80; 225 to 250 in 1.0). Top chaos resistance 24 to 27% (81). Top elemental flat damage on bows, +5 element spell skills on wands and +7 on staves (81; +4 and +5 in 1.0). |
| 82 | Tier 16 with the setup above | Top resistance tier (41 to 45%). Boots 35% movement speed. Top % physical damage on bows (170 to 179%) and top surpassing chance for an extra arrow (175 to 200%). |

Which slots need 82 (MisoxShiru): weapons, boots, body armours, helmets and off-hands, because their best mods or resistances need it. Rings, gloves and amulets are just as good at 75, because their key mods top out there and buyers care less about their resistances.

Viking0071's farming rule follows from this: stay in the highest of these breakpoint tiers your build farms comfortably. A build that clears tier 10 but not tier 11 earns more in tier 7, because tiers 8 to 10 add little.

## Slot-by-slot rules

Jewellery and weapons sell on one or two strong mods; armour pieces need four or five good lines. MisoxShiru sorts slots into three pickup tiers by how easily a few rolls make them valuable, and the other sources fit inside his ranking.

| Slot | Pickup tier | Check first | Then | Notes |
| --- | --- | --- | --- | --- |
| Amulets | 1 | +skill levels (spell, minion, melee, projectile; +3 at ilvl 75, weight 100 vs 500 for +1) | % life, spirit, crit chance and damage, resistances, all attributes | Crimson and Azure amulets are weaker bases (poor implicits). + skills are mandatory; without them an amulet sells for little (XTheFarmerX). |
| Rings | 1 | Flat added damage to attacks (physical, fire, cold, lightning) | Resistances (implicit plus explicit), life, chaos res, attributes, rarity | Iron and Lazuli rings are weaker bases; Breach rings worth more at equal rolls. Rings are the easiest resistance item to sell (Woolie). |
| Martial weapons | 1 | % physical + flat physical (DPS), crit chance | Attack speed, flat elemental, + projectile or melee levels | Crit is the main scaling stat for most martial weapons (MisoxShiru). Two-handed maces value hit size over attack speed (Woolie). Two high elemental flats plus attack speed also sell on bows. Prefixes come first: flat and % physical multiply, so three physical rolls beat three elemental rolls of the same tier; accuracy and elemental damage with attacks are weak; suffixes only add value once the prefixes are good (XTheFarmerX). |
| Wands and staves | 1 | + level of skills (all spells or the base's element) | % spell or element damage, cast speed, spell crit | An elemental base only rolls its element's lines; neutral bases roll any (see Bases). A low + level ruins a high-damage staff (+1 vs +6). XTheFarmerX: +4 to +5 needed early in a league, +6 to +7 later; without them caster weapons are nearly worthless (0.5 values: in 1.0 + levels become prefixes capped at +3/+4 on wands and +4/+5 on staves). |
| Jewels | 1 | Crit suffixes; on Time-Lost jewels, radius first | | Different rules from gear: see Jewels. |
| Boots | 2 | Movement speed: 35% (ilvl 82) is the real target, 30% (ilvl 65) still sells early | Resistances, life, matching defence, rarity | Life and resistances without movement speed are not valuable (Woolie). |
| Gloves | 2 | Flat added damage to attacks, +2 melee skills | Attack speed, crit damage (crit chance instead from 1.0), life, resistances, rarity | Dopamine Hunter's prefix list: life, flat damages, armour/ES; suffixes: +melee, rarity, crit damage, resistances, attack speed. |
| Belts | 1 early, 3 later | Life + resistances | Armour, flask/charm mods | Top tier in the first days of a league, nearly worthless after a few weeks because uniques take the slot (Headhunter, Mageblood and others). |
| Helmets | 3 | +2 minion skills, crit chance | Life, resistances, defence, rarity | Viking0071 crafted a top evasion helmet around 2 resistances + rarity, preferring % or flat evasion over hybrid so rarity fits. |
| Body armours | 3 | Life (top 200 to 214; 225 to 250 in 1.0) + resistances | High defence, spirit (top 57 to 61), armour applying to elemental damage | Base implicit can beat raw defence (Warlord Cuirass: armour also applies to elemental damage). Best prefixes: one solo flat defence + one solo % defence (they multiply) + life; hybrid defence rolls are smaller. Body armours cannot roll rarity (XTheFarmerX). |
| Shields and foci | 3 | Bigger defence number | Life, resistances | MisoxShiru: "bigger number equals better" for all armour, focus and shield bases at ilvl 65+. |
| Quivers | not ranked | Flat added damage to attacks | + projectile, crit, attack speed, bow damage | Last of Viking0071's five putrefaction targets (boots, rings, body armours, gloves, quivers). |

All campaign rares and magic items below level 65 are worth nothing after the first day of a league (MisoxShiru). Wands and staves are the exception to the level rule: their required level comes from the granted skill's level.

## Bases

The base can be worth more than the mods: an exceptional base with extra sockets, a chanceable belt or a base with a sought-after implicit sells even when white.

- **Required level.** For armour and martial weapons, a higher required level means higher base defence or damage, unless the lower base trades stats for a useful implicit (XTheFarmerX). Martial bases also differ in base crit chance and attack speed, and builds value those differently.
- **Exceptional bases.** Only exceptionals with an extra socket matter; the quality variant (over 20% quality) is worth almost nothing (MisoxShiru). Best is ilvl 82 + extra socket. Viking0071 buys double-socket exceptional boots under about 1 divine to craft, and priced one finished pair at 40 to over 100 divines. Mid-league they flooded the market, so he advised crafting exceptionals rather than "baby bases".
- **Chanceable bases.** A Chance Orb on a white item can make a unique. Heavy Belt (chances into Headhunter) and Utility Belt (Mageblood, new in 0.5) are always worth picking up, to sell or to chance. Chancing them yourself loses money on average (XTheFarmerX's rough odds: about 1 in 512), so selling the base and the Chance Orbs is usually better. Other chance targets change every league (MisoxShiru's examples: Constricting Command, Vertex), so they need a market lookup.
- **Implicits that beat raw numbers.** Warlord Cuirass (armour also applies to elemental damage), Gemini Bow, Dualstring Bow and Twin Bow (50% surpassing chance to fire an extra arrow), Breach ring over Iron ring. Weak bases: Iron Ring, Lazuli Ring, Crimson Amulet, Azure Amulet.
- **Neutral caster bases.** Dueling Wand and Chiming Staff can roll lines of every element, and their granted skills (Spellslinger, Sigil of Power) are wanted even by builds that don't use the weapon. Reaping Staff (grants Reap) is a lesser case. XTheFarmerX: the staff base matters little because its skill can be weapon-swapped, while Dueling Wand is clearly the best wand.
- **Disenchant value.** Superior (quality) flasks, armours and weapons disenchant into Glassblower's Baubles, Armourer's Scraps and Blacksmith's Whetstones; worth it only in the first days. Uniques disenchant into chance shards, worth collecting all league.

## Jewels

Jewel value follows different rules from gear: each jewel mod has a single tier with no item level gate, so value comes only from which mods it has and where each one rolled in its range. poe2db's 0.5 tables list every Ruby, Emerald, Sapphire, Diamond and Time-Lost mod at item level 1 with one range. Critical strike mods are where the money is.

1.0 changes much of this section (no crit chance on jewels, radius -30%, narrower ranges; see Patch 1.0 changes). The prices below are 0.5 prices for 0.5 jewels.

| Type | How it works | What drives the price |
| --- | --- | --- |
| Regular (Ruby = strength, Emerald = dexterity, Sapphire = intelligence; Diamond rolls from all three pools) | Global stats, up to 2 prefixes + 2 suffixes | Crit suffixes (crit chance, crit damage bonus, spell crit, minion crit), then damage prefixes that popular builds use; roll position |
| Time-Lost (Ruby, Emerald, Sapphire) | Mods are granted by small or notable passives inside the jewel's radius | Radius first (very large, then large; medium is close to worthless). Then the "big four" suffixes: notable crit chance, notable crit damage bonus, increased effect of small passives, increased effect of notables (15 to 25%). Minion crit versions sell highest |
| Uniques | Fixed effect with a random variant | The variant: From Nothing's keystone, Controlled Metamorphosis's ring size, Prism of Belief's skill and level (+1 to +3), Megalomaniac's two notables, Flesh Crucible's keystone |

Prices reported in the videos (0.5 unless noted):

| Jewel | Price | Source |
| --- | --- | --- |
| Time-Lost Sapphire, very large radius, crit damage + crit chance, mid rolls (4 to 5%) | 7 to 8 divines | Zen_M |
| Same, max rolls (10% crit damage, 7% crit chance) | 25 to 35 divines | Zen_M |
| Time-Lost, notable effect + crit damage | about 10 divines | Zen_M |
| Time-Lost, two minion crit mods | about 45 divines | Zen_M |
| Time-Lost with a good suffix but only large radius | about 5 divines | Zen_M |
| Time-Lost Sapphire base with large radius, no useful suffix | 25 to 40 exalts | Scorpius |
| Time-Lost Sapphire with an elemental damage hit | listed around 55 divines | Scorpius |
| Regular 4-mod crit jewel | about 5 divines; perfect ones 30 to 50 | Conner Converse |
| 5-mod jewel: 3 suffixes + a 40 to 60% "increased effect of suffixes" mod | 100 to 300 divines | Conner Converse |
| Prism of Belief, +3 to Entangle skills | about 700 divines (patch 0.4) | GamerNemy |

Rules for the tool:

1. Score jewel mods by roll position inside their single range, not by tier. On Time-Lost jewels, max rolls priced 3 to 4 times higher than mid rolls with the same mods (Zen_M).
2. Suffixes carry the value; most prefixes are filler. On Time-Lost Sapphires a maximum energy shield prefix is wanted (Scorpius).
3. Gate Time-Lost jewels on radius: medium radius caps the value low whatever the suffixes.
4. The "increased effect of prefixes or suffixes" mod multiplies the other mods and marks a top-tier jewel (Conner Converse). The item names involved are garbled in the transcript.
5. Price uniques by variant through trade lookups, not by mod scoring.

## Unidentified tier indicator and pickup rules

Items drop with a tier indicator from none to 5, and it is a quick filter: tier 5 means the item dropped with at least one high-tier mod, no tier means none (MisoxShiru). It says nothing about whether that mod is a useful one, and mods added later by crafting are random. MisoxShiru notes the rule is simplified and works slightly differently for magic and rare items. In the late game he only picks up tier-5 rares; early in the league he is less strict.

Pickup rules that combine all sources:

1. All currency.
2. All jewellery, then judge it after identifying.
3. Heavy and Utility Belts, always.
4. White bases at ilvl 65+ in the slots you craft, and every exceptional base with an extra socket.
5. Armour, shields and foci at ilvl 65+ with a high defence number; martial weapons with high damage or crit.
6. Uniques worth little: disenchant for chance shards.
7. Superior items only in the first days, for disenchanting.
8. Anything below ilvl 65 after the first day: leave it.

## Crafting potential as value

An "almost good" item is worth money because cheap crafts finish it: two good mods plus open affixes on the right base is a sellable craft base. Viking0071's economics: most crafts break even and a few hit big ("break even, break even, break even, hit big"). These are the cheap methods the sources used in 0.5, and they tell the tool which unfinished items to flag.

| Method | What it does | When the sources use it |
| --- | --- | --- |
| Transmutation + Augmentation, then Regal | Magic item with 1 then 2 mods, Regal adds a third and makes it rare | Spam on every relevant base; Regal only when both magic mods are good. A greater essence usually replaces the Regal (XTheFarmerX) |
| Greater and Perfect Transmutation / Augmentation | Same, but only mods of level 35+ (greater) or 70+ (perfect) can roll; the top tier of every mod stays in the pool | Fishing for top mods on ilvl 82 bases. On boots a perfect prefix can only be one of 6 top-tier mods instead of 1 of 44, so 35% movement speed is far more likely (XTheFarmerX). Greater about 1 exalt and perfect about 10 exalts in the first days |
| Alchemy Orb | Normal or magic item straight to a 4-mod rare | Campaign and early maps; lets you re-roll a base after a failed transmute/augment attempt |
| Resistance essences (Thawing, Insulation, Grounding, Ruin) | Add a cold, fire, lightning or chaos resistance (greater: 31 to 35%) | Belts with life + one resistance of 30%+; boots with 30% movement speed + one resistance |
| Perfect Essence of Sorcery / Battle | +skill levels on wands and staves / on martial weapons | Only on bases that already rolled high damage |
| Essence of rarity | Adds rarity | Viking0071's 0.5 helmet craft, because buyers wanted rarity |
| Omen of Greater Exaltation | Next Exalted Orb adds 2 mods | After an essence gives 3 good mods; cheaper per mod than Greater or Perfect Exalts |
| Abyssal bones (jawbone for weapons and quivers, rib for armour, collarbone for jewellery; ancient = top version) | Add one desecrated mod, revealed at the Well of Souls with 3 choices | A better Exalted Orb for the last slots. Omen of Abyssal Echoes allows one re-roll (6 choices); Omen of Light + Annulment removes only the desecrated mod; Sinistral / Dextral Necromancy force a prefix / suffix (XTheFarmerX) |
| Omen of Putrefaction + preserved bone | 6 unrevealed desecrated mods, each revealed with 3 choices; corrupts the item | Boots, rings, body armours, gloves, quivers (bad results on weapons and belts). Add quality and sockets first. Pick the key mod, then resistances, then the highest defence |
| Fracture setup | Reduce to 4 mods, turn one into an unrevealed desecrated mod, so the fracture lands on the wanted mod 1 time in 3 instead of 1 in 4 (0.5 only: in 1.0 desecrated mods can't be fractured and the orb needs 4 fracturable mods) | Locking a rare top mod (+3 skills on an amulet) and then Chaos-spamming the rest |

Two limits decide how much crafting an item still allows: one crafted (essence) mod and one desecrated (abyssal) mod per item (XTheFarmerX). An item that already has both has less crafting potential than its open slots suggest.

Two real examples: a vendor quarterstaff with 119% increased physical damage became a ~5 divine staff for about 20 exalts of crafting (Dopamine Hunter); a double-socket exceptional ilvl 82 pair of boots became 35% movement speed + top resistances, which Viking0071 priced at 40 to over 100 divines.

## Pricing and selling practice

Volume of fairly priced items beats waiting on overpriced ones. Viking0071 sells everything from a few exalts to 500 divines and credits the small sales for scaling ("rats and mice make the alley cat fat"). Woolie's advice is the same from the other side: an item listed at 5 exalts that is worth 1 will not sell.

1. **Appraise by comparables.** Search the trade site with the item's mods, delete the maximum values and keep only the minimums (Dopamine Hunter). For weapons with no matches, drop the stat filters and search on DPS alone.
2. **Search only what buyers pay for.** Leave out useless stats (reduced attribute requirements): each extra filter shrinks the comparable pool for no reason. Use pseudo totals (total elemental resistance instead of one element) and set minimums about 10% below your rolls, because 31% and 34% resistance sell alike (XTheFarmerX). Movement speed is the exception: 25, 30 and 35% are different products.
3. **Use the built-in check.** Since 0.5, Shift + Alt + click on an item in town or a hideout opens a trade search pre-filled with its mods ([Timesaver guide](https://timesaver.gg/blog/poe2-trade-guide); not covered in the videos).
4. **Prefer mods that match more searches.** Choosing between two equal mods, Viking0071 took lightning resistance "because it shows up on more filters": common search terms make an item sell faster.
5. **Undercut, then lower over time.** XTheFarmerX lists one denomination under the comparables (9 exalts when they sit at 10) and lowers the price every few hours if it doesn't sell. Dopamine Hunter's correctly priced items sold within about 2 minutes. Go through full stash tabs; the value sits in them.
6. **No comparables means judgment.** For a top craft with nothing similar listed, Viking0071 priced from experience (40 to 100+ divines). The tool should flag these as "rare, check manually" rather than guess.

## Market timing, inflation and the investment ladder

Prices in divines rise all league, so any value threshold in the tool must be stored in a relative unit and refreshed, never fixed. Viking0071's explanation: the Mirror of Kalandra is the top currency and everything is priced against it, so when mirrors climb, divines, omens and gear climb with them. His illustration: a mirror at 100 divines on day one can cost 10,000 divines days later.

What changes with league stage:

- **Days 1 to 7:** belts at their peak; superior items worth disenchanting; basic currencies (Augmentations and the like) still worth selling for. Dopamine Hunter notes these lose value once more divines circulate.
- **First weeks:** putrefaction materials jump when creators promote them, then fall back to profitable. Rare belts fade as uniques take the slot.
- **Mid-league:** exceptional bases flood in, so plain bases lose value and Viking0071 switches to crafting exceptionals.

Viking0071's savings ladder for idle currency, climbing as the stack grows: Omen of Abyssal Echoes, then Omen of Whittling or Omen of Light (where most savings should sit), then Hinekora's Lock, then a Mirror. In 1.0 abyssal omens become chance drops, so Echoes and Light may get scarcer. Whittling and Light are used in every mid- and high-end craft and hoarded by mirror-crafting groups, which keeps their price up. He bought Whittlings at 2.5 and 1.5 (the currency unit was not stated) and held 264 of them.

## What this means for the price-highlight database

The guide reduces to a scoring model: a demand weight per slot and mod family, a tier score computed from poe2db's item level tables, base flags, and a value band as output. docs/pricing-model.md describes the model as built.

| Table | Contents | Source |
| --- | --- | --- |
| Mod tiers | Family, prefix/suffix, slot tags, required ilvl, min-max, weight | poe2db: each item class page embeds its full mod list as JSON (tools/fetch_poe2db_tiers.py) |
| Slot demand | Key mod per slot, secondary mods, good-line threshold per slot | This guide (slot-by-slot rules), tuned by trade data |
| Base flags | Exceptional + sockets, chanceable targets, strong and weak implicits, neutral caster bases | This guide (bases) plus poe2db base lists |
| Market context | Divine-to-exalt rate, league day, current meta mods | poe.ninja / EE2's own rate |

The program to modify is [Exiled Exchange 2](https://github.com/Kvan7/Exiled-Exchange-2), the PoE2 fork of Awakened PoE Trade.

## Conflicts, outdated claims and open questions

The sources agree on the model; the conflicts are about numbering, thresholds and patch changes.

- **Tier numbering flipped.** Woolie (patch 0.1) says a higher tier number is better. The 0.5 sources use T1 as the best tier ("T1 resistance at ilvl 82"). The database computes quality from values, not displayed tier numbers.
- **Movement speed threshold.** Viking0071 accepts 30% early in a league; MisoxShiru and Viking0071's own later craft treat 35% as the real target. The tool treats 30% as "sellable early" and 35% as premium.
- **Lower item level for boot crafting.** The Mobalytics write-up claims lower-ilvl boots give better odds of movement speed + three resistances. Not verified; it depends on how tier weights add up, which can be computed from the poe2db tier files.
- **Slot tiers inferred.** MisoxShiru's chart was on screen; the transcript names belts as tier 3 but not every other slot. Helmets, body armours, shields and foci are placed in tier 3 from context.
- **Jewels.** Zen_M's video (9 Sep 2026) describes a league start, but 0.5 started in June; it may refer to a later event league. Its prices are used but should be treated as approximate. GamerNemy's unique jewel prices are from patch 0.4.
- **Garbled details.** The Omen of Greater Exaltation cost comparison and the Whittling purchase prices are unclear in the auto-transcripts.
- **Patch 1.0 (11 Dec 2026).** The patch notes are summarised in Patch 1.0 changes. Values they leave open (new suffixes, new jewel mods, caster "more damage" prefixes) and everything they don't mention stay at 0.5 data until poe2db updates.
- **Not from the videos.** The Shift + Alt price check comes from third-party guides, not the videos.
- **Chaos resistance.** Woolie (0.1) says chaos resistance is worth more than elemental; XTheFarmerX (end of 0.5) says elemental is more valuable because elemental damage is far more common. The pricing data weights elemental resistance higher.
- **Staff bases.** MisoxShiru values Chiming Staff for Sigil of Power; XTheFarmerX says staff bases matter little because the skill can be weapon-swapped.
- **How deep to undercut.** XTheFarmerX undercuts by one denomination (about 10%) and lowers later; the pricing model cuts 15 to 30% up front because its goal is a sale within minutes.

## Sources

- Grinding Gear Games, [Content Update 1.0.0: Path of Exile 2 Full Release patch notes](https://pathofexile2.com/community/post/683)
- Viking0071 (Mirror Tier), [How Top Players Get Fully Geared On League Start](https://www.youtube.com/watch?v=I0dD-5I_xlw), transcript
- Viking0071 (Mirror Tier), [POE2 0.5 - Simple Methods For MASSIVE Divines](https://www.youtube.com/watch?v=N1JwMhKnJxk), transcript
- MisoxShiru, [The Beginner's Guide to Evaluating Loot in PoE 2](https://www.youtube.com/watch?v=L03sZP_NoX0), transcript
- Woolie, [How to Determine "Good" Items in Path of Exile 2](https://www.youtube.com/watch?v=Ei8LHjIGL9Q), transcript
- Dopamine Hunter, [POE 2 - How To Get Rich Selling Items](https://www.youtube.com/watch?v=0Q_GKHmvpic), transcript
- XTheFarmerX, [Complete beginner's guide to crafting: how to use your currency](https://www.youtube.com/watch?v=DupyxfXshrw), transcript
- Conner Converse, [How to craft the best jewels in PoE2](https://www.youtube.com/watch?v=7L9vNqEvr4s), transcript
- Zen_M, [How To Profit Craft Time-Lost Jewels In Path Of Exile 2](https://www.youtube.com/watch?v=IKC9DquM7GM), transcript
- Scorpius, [POE2 Time-Lost Jewels: Complete Crafting Breakdown](https://www.youtube.com/watch?v=W4RuaAJYoZc), transcript
- GamerNemy, [A Beginner's Guide/Tips to Jewels in Path of Exile 2](https://www.youtube.com/watch?v=lMqGYwx1ujA), transcript
- Mobalytics, [Gearing Like A Pro On League Start](https://mobalytics.gg/poe-2/guides/league-start-gearing-guide) (written version of video 1)
- poe2db mod tables, for example [Rings](https://poe2db.tw/us/Rings), [Boots (str)](https://poe2db.tw/us/Boots_str), [Time-Lost Sapphire](https://poe2db.tw/us/Time-Lost_Sapphire); the full page list is in tools/fetch_poe2db_tiers.py
- [Exiled Exchange 2](https://github.com/Kvan7/Exiled-Exchange-2) on GitHub
- [Dot Esports: PoE2 1.0 release date](https://dotesports.com/path-of-exile/news/path-of-exile-1-0-release-date)

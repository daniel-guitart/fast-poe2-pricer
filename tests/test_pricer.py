"""Basic checks: python3 -m unittest discover tests"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "pricer"))
import pricer  # noqa: E402

COMMON, CLASSES = pricer.load_db()
EXAMPLES = {e["name"]: e for e in json.load(open(os.path.join(HERE, "..", "pricer", "examples.json"), encoding="utf-8"))}


def run(name):
    return pricer.price_item(COMMON, CLASSES, EXAMPLES[name])


class PricerTests(unittest.TestCase):
    def test_every_class_file_has_bands_starting_at_zero(self):
        for c in CLASSES:
            bands = c.get("priceBands", COMMON["priceBands"])
            self.assertEqual(bands[0]["minScore"], 0, c["id"])

    def test_every_archetype_uses_known_pseudos(self):
        for c in CLASSES:
            known = set(c["pseudo"])
            for v in c.get("variants", {}).values():
                known |= set(v.get("pseudo", {}))
            for a in c["archetypes"]:
                for k in a["weights"]:
                    self.assertIn(k, known, f"{c['id']}/{a['id']}: {k}")

    def test_junk_is_vendored(self):
        self.assertEqual(run("Junk ring")["tranches"]["d1_3"], "vendor")

    def test_top_items_are_never_auto_priced(self):
        self.assertTrue(run("Near-perfect attack ring")["tranches"]["d4_10"].startswith("CHECK TRADE"))

    def test_medium_radius_time_lost_is_vendored(self):
        self.assertEqual(run("Time-Lost Sapphire, medium radius")["tranches"]["d11p"], "vendor")

    def test_unidentified(self):
        self.assertEqual(run("Unidentified ring")["tranches"]["d1_3"], "IDENTIFY FIRST")

    def test_prices_fall_over_the_league_for_mid_items(self):
        r = run("Good attack ring")
        self.assertGreater(r["fair"]["d1_3"], r["fair"]["d4_10"])
        self.assertGreater(r["fair"]["d4_10"], r["fair"]["d11p"])

    def test_max_rolls_beat_mid_rolls(self):
        hi = run("Time-Lost Sapphire, very large, crit pair, max rolls")["fair"]["d4_10"]
        mid = run("Time-Lost Sapphire, very large, crit pair, mid rolls")["fair"]["d4_10"]
        self.assertGreater(hi, 2.5 * mid)


if __name__ == "__main__":
    unittest.main()

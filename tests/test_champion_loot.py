"""Champion loot."""
import json
import unittest

from tests.helpers import ROOT, read_jar, required_mods

REFERENCE = ROOT / "docs" / "reference" / "mobchampions-26.3-1.0.2.1" / "loot_table"
APPLE = "minecraft:enchanted_golden_apple"
APPLE_CHANCE = {"uncommon": 0.05, "rare": 0.15, "epic": 0.40, "legendary": 1.0}


def table_path(rank, kind="generic"):
    return f"data/mobchampions/loot_table/{rank}_{kind}_loot.json"


def is_the_apple_pool(pool):
    return [entry.get("name") for entry in pool["entries"]] == [APPLE]


class ChampionLootTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jar = read_jar()

    def table(self, rank):
        path = table_path(rank)
        self.assertIn(path, self.jar)
        return json.loads(self.jar[path])

    def test_each_rank_adds_an_enchanted_golden_apple_pool_with_its_chance(self):
        for rank, chance in APPLE_CHANCE.items():
            with self.subTest(rank=rank):
                [pool] = [p for p in self.table(rank)["pools"] if is_the_apple_pool(p)]
                self.assertEqual(pool["rolls"], 1)
                self.assertEqual(pool["entries"], [{"type": "minecraft:item", "name": APPLE}])
                self.assertEqual(pool["condition"],
                                 {"type": "minecraft:random_chance", "chance": chance})

    def test_the_mods_default_loot_is_kept_as_is(self):
        for rank in APPLE_CHANCE:
            with self.subTest(rank=rank):
                shipped = self.table(rank)
                shipped.pop("fabric:load_conditions")
                shipped["pools"] = [p for p in shipped["pools"] if not is_the_apple_pool(p)]
                reference = json.loads((REFERENCE / f"{rank}_generic_loot.json").read_text())
                self.assertEqual(shipped, reference)

    def test_the_tables_only_load_with_mob_champions(self):
        for rank in APPLE_CHANCE:
            with self.subTest(rank=rank):
                self.assertEqual(required_mods(self.table(rank)), ["mobchampions"])

    def test_a_champion_drops_no_waypoint_no_life_crystal_and_no_elytra(self):
        for rank in APPLE_CHANCE:
            content = self.jar[table_path(rank)].decode()
            with self.subTest(rank=rank):
                self.assertNotIn("stronghold_map:", content)
                self.assertNotIn("shared_max_hearts:", content)
                self.assertNotIn("minecraft:elytra", content)

    def test_weapon_and_wearable_tables_stay_with_the_mod(self):
        for rank in APPLE_CHANCE:
            for kind in ("weapon", "wearable"):
                with self.subTest(rank=rank, kind=kind):
                    self.assertNotIn(table_path(rank, kind), self.jar)


if __name__ == "__main__":
    unittest.main()

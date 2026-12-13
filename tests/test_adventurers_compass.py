"""Adventurer's Compass: hidden strongholds and recipe."""
import json
import unittest

from tests.helpers import entries, read_jar, required_mods

HIDDEN = "data/c/tags/worldgen/structure/hidden_from_locator_selection.json"
RECIPE = "data/adventurerscompass/recipe/adventurers_compass.json"


class AdventurersCompassTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jar = read_jar()

    def doc(self, path):
        self.assertIn(path, self.jar)
        return json.loads(self.jar[path])

    def test_every_stronghold_is_hidden_from_the_compass(self):
        doc = self.doc(HIDDEN)
        self.assertEqual(required_mods(doc), ["adventurerscompass"])
        self.assertIs(doc["replace"], False)
        self.assertEqual(entries(doc), {
            "#stronghold_map:target_strongholds": False,
            "minecraft:stronghold": False,
            "mtr:stronghold": False,
            "repurposed_structures:stronghold_nether": False,
            "repurposed_structures:stronghold_end": False,
        })

    def test_end_cities_can_still_be_found(self):
        self.assertNotIn("minecraft:end_city", entries(self.doc(HIDDEN)))

    def test_the_recipe_replaces_the_mods_one_with_the_modpack_grid(self):
        doc = self.doc(RECIPE)
        self.assertEqual(required_mods(doc), ["adventurerscompass"])
        self.assertEqual(doc["type"], "minecraft:crafting_shaped")
        self.assertEqual(doc["group"], "tools")
        grid = [[doc["key"].get(c) for c in row] for row in doc["pattern"]]
        self.assertEqual(grid, [
            ["minecraft:quartz", "minecraft:bamboo_mosaic", "minecraft:gold_nugget"],
            ["minecraft:chiseled_sandstone", "minecraft:compass", "minecraft:chiseled_deepslate"],
            ["minecraft:gold_nugget", "minecraft:chiseled_nether_bricks", "minecraft:quartz"],
        ])
        self.assertEqual(doc["result"], {"id": "adventurerscompass:adventurerscompass", "count": 1})

    def test_the_old_cobweb_recipe_is_gone(self):
        self.assertNotIn("minecraft:cobweb", self.jar[RECIPE].decode())

    def test_the_repair_recipe_stays_with_the_mod(self):
        self.assertNotIn("data/adventurerscompass/recipe/repair_adventurers_compass.json", self.jar)


if __name__ == "__main__":
    unittest.main()

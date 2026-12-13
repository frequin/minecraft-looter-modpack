"""Links to the Stronghold Map."""
import json
import unittest

from tests.helpers import entries, read_jar, required_mods

TARGETS = "data/stronghold_map/tags/worldgen/structure/target_strongholds.json"
NO_WAYPOINT = "data/stronghold_map/tags/worldgen/structure/waypoint_excluded_structures.json"
RS_BLACKLIST = "data/repurposed_structures/tags/item/blacklisted_from_modded_loot_importing.json"


class StrongholdMapLinksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.jar = read_jar()

    def doc(self, path):
        self.assertIn(path, self.jar)
        return json.loads(self.jar[path])

    def test_the_mtr_stronghold_is_targeted_when_mtr_is_loaded(self):
        doc = self.doc(TARGETS)
        self.assertEqual(set(required_mods(doc)), {"stronghold_map", "mtr"})
        self.assertEqual(entries(doc), {"mtr:stronghold": False})

    def test_no_nether_or_end_stronghold_is_targeted(self):
        ids = entries(self.doc(TARGETS))
        self.assertNotIn("repurposed_structures:stronghold_nether", ids)
        self.assertNotIn("repurposed_structures:stronghold_end", ids)

    def test_the_mtr_and_rs_nether_strongholds_give_no_waypoint(self):
        doc = self.doc(NO_WAYPOINT)
        self.assertEqual(set(required_mods(doc)), {"stronghold_map"})
        self.assertEqual(entries(doc), {
            "mtr:stronghold": False,
            "repurposed_structures:stronghold_nether": False,
        })

    def test_the_waypoint_is_excluded_from_rs_loot_importing(self):
        doc = self.doc(RS_BLACKLIST)
        self.assertEqual(set(required_mods(doc)), {"stronghold_map", "repurposed_structures"})
        self.assertEqual(entries(doc), {"stronghold_map:map_waypoint": False})

    def test_each_tag_adds_without_replacing(self):
        for path in (TARGETS, NO_WAYPOINT, RS_BLACKLIST):
            with self.subTest(path=path):
                self.assertIs(self.doc(path)["replace"], False)

    def test_each_data_file_has_a_load_condition_on_its_owner_mod(self):
        # `minecraft` and `c` are not mods: their files have a
        # Load Condition on the mod that reads them.
        for path, content in self.jar.items():
            if not path.startswith("data/"):
                continue
            namespace = path.split("/")[1]
            with self.subTest(path=path):
                required = required_mods(json.loads(content))
                self.assertTrue(required)
                if namespace not in ("minecraft", "c"):
                    self.assertIn(namespace, required)


if __name__ == "__main__":
    unittest.main()

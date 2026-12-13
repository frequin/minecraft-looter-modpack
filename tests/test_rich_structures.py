"""List of Rich Structures produced by the calibration."""
import json
import tempfile
import unittest
from pathlib import Path

from tests.helpers import CALIBRATION, dl_with_stronghold_and_dungeon

import rerun  # noqa: E402  (calibration path added by tests.helpers)
import rich_structures  # noqa: E402

SHIPPED = CALIBRATION / "rich_structures.json"


def data(**structures):
    """Minimal calibration data: a full Reference Table and an empty table;
    each structure {id: (dimension, table)} has 4 chests of its table."""
    points = {"ref:full": 10.0, "ref:empty": 0.0}
    return {"points": points, "structures": {
        sid: dict(dim=dim, spacing=20, set=sid, n=4, sims=[{table: 4}])
        for sid, (dim, table) in structures.items()}}


class RichStructuresTest(unittest.TestCase):
    def rich(self, data):
        return rich_structures.rich_structures(data, {}, "ref:full", 2.0, 0.5)

    def test_a_rich_end_structure_is_listed(self):
        self.assertEqual(self.rich(data(**{"mes:enderkeep": ("End", "ref:full")})), {"mes:enderkeep": 10})

    def test_an_end_stronghold_is_not_listed(self):
        self.assertEqual(self.rich(data(**{"repurposed_structures:stronghold_end": ("End", "ref:full")})), {})


class PaceSummaryTest(unittest.TestCase):
    def test_a_basket_without_rich_structure_is_reported(self):
        _, summary = rich_structures.impose(data(**{"minecraft:igloo": ("Overworld", "ref:empty")}),
                                            "ref:full", 2.0, 0.5, 0.10, 0.25)
        self.assertIn("surface: no Waypoint, no Rich Structure", summary)


class RerunWritesTheListTest(unittest.TestCase):
    def rerun(self, tmp, name):
        output = tmp / (name + ".json")
        rerun.rerun(tmp / "DL", jar_sources=tmp / (name + "-jar"), rich_path=output,
                    compass_path=tmp / (name + "-compass.json"))
        return output.read_bytes()

    def test_a_rich_structure_costs_10_levels(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            dl_with_stronghold_and_dungeon(tmp / "DL")
            rich = json.loads(self.rerun(tmp, "a"))
            self.assertEqual(rich.get("minecraft:mansion"), 10)
            self.assertEqual(set(rich.values()), {10})

    def test_neither_strongholds_nor_features_are_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            dl_with_stronghold_and_dungeon(tmp / "DL")
            rich = json.loads(self.rerun(tmp, "a"))
            self.assertNotIn("minecraft:stronghold", rich)
            self.assertFalse([s for s in rich if s.startswith("feature:")])

    def test_a_structure_without_loot_is_not_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            dl_with_stronghold_and_dungeon(tmp / "DL")
            rich = json.loads(self.rerun(tmp, "a"))
            self.assertNotIn("minecraft:desert_pyramid", rich)

    def test_same_inputs_give_the_same_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            dl_with_stronghold_and_dungeon(tmp / "DL")
            self.assertEqual(self.rerun(tmp, "a"), self.rerun(tmp, "b"))


class VersionedListTest(unittest.TestCase):
    """Output of the full rerun, versioned for the Adventurer's Compass config."""

    def setUp(self):
        self.rich = json.loads(SHIPPED.read_text(encoding="utf-8"))

    def test_each_listed_structure_costs_10_levels(self):
        self.assertTrue(self.rich)
        self.assertEqual(set(self.rich.values()), {10})

    def test_rich_nether_structures_are_listed_too(self):
        self.assertTrue(any("bastion" in s for s in self.rich), "the bastion (Nether) is rich")

    def test_rich_end_structures_are_listed_too(self):
        self.assertTrue(any(s.startswith("mes:") for s in self.rich), "MES only has End structures")

    def test_neither_stronghold_nor_feature(self):
        for structure in self.rich:
            with self.subTest(structure=structure):
                self.assertNotIn("stronghold", structure)
                self.assertFalse(structure.startswith("feature:"))


if __name__ == "__main__":
    unittest.main()

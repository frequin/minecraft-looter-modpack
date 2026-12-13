"""Mob Champions config shipped by the modpack.

The shipped file starts from the default the mod writes (versioned in
docs/reference/) and only differs from it by the keys below.
"""

import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT = ROOT / "docs/reference/mobchampions-26.3-1.0.2.1/mobchampions-common.toml"
SHIPPED = ROOT / "integration/config/mobchampions-common.toml"

DEFAULT_BLACKLIST = [
    "BREEDING", "BUCKET", "CHUNK_GENERATION", "DISPENSER",
    "PATROL", "SPAWNER", "STRUCTURE", "TRIAL_SPAWNER",
]

# Modpack values (see the Champions section of README.md).
MODPACK_VALUES = {
    ("spawning", "commonMobWeight"): 4554,
    ("spawning", "uncommonWeight"): 25,
    ("spawning", "rareWeight"): 15,
    ("spawning", "epicWeight"): 5,
    ("spawning", "legendaryWeight"): 1,
    ("spawning", "spawnTypeBlacklist"): DEFAULT_BLACKLIST + ["REINFORCEMENT"],
    ("spawning.effects", "infestedEffectChance"): 0,
    ("lootdrops", "allowElytraDrops"): False,
}


def read_config(path):
    """Read WhiteNoise's flat TOML: one key per line, JSON-compatible values.

    Return {(table, key): value} and the list of non-value lines
    (headers, comments, blank lines) to check they are kept.
    """
    values, skeleton, table = {}, [], ""
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            table = stripped[1:-1]
            skeleton.append(line)
        elif stripped and not stripped.startswith("#"):
            key, _, raw = stripped.partition("=")
            values[(table, key.strip())] = json.loads(raw.strip())
            skeleton.append(line.split("=")[0] + "=")
        else:
            skeleton.append(line)
    return values, skeleton


class MobChampionsConfigTest(unittest.TestCase):
    def setUp(self):
        self.default, self.default_skeleton = read_config(DEFAULT)
        self.shipped, self.shipped_skeleton = read_config(SHIPPED)

    def test_the_versioned_default_has_the_expected_values(self):
        self.assertEqual(self.default[("spawning", "spawnTypeBlacklist")], DEFAULT_BLACKLIST)
        self.assertEqual(self.default[("spawning.effects", "infestedEffectChance")], 0.35)
        self.assertEqual(self.default[("lootdrops", "allowElytraDrops")], True)

    def test_the_changed_keys_have_the_modpack_value(self):
        for key, expected in MODPACK_VALUES.items():
            with self.subTest(key=key):
                self.assertEqual(self.shipped[key], expected)

    def test_every_other_key_keeps_its_default(self):
        self.assertEqual(set(self.shipped), set(self.default))
        changed = {k for k in self.default if self.shipped[k] != self.default[k]}
        self.assertEqual(changed, set(MODPACK_VALUES))

    def test_comments_and_tables_of_the_default_are_kept(self):
        self.assertEqual(self.shipped_skeleton, self.default_skeleton)

    def test_about_one_percent_of_champions(self):
        common = self.shipped[("spawning", "commonMobWeight")]
        ranks = sum(self.shipped[("spawning", k)] for k in
                    ("uncommonWeight", "rareWeight", "epicWeight", "legendaryWeight"))
        self.assertEqual((ranks, common + ranks), (46, 4600))


if __name__ == "__main__":
    unittest.main()

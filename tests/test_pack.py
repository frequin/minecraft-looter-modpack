"""packwiz pack and its staging with local jars and configs."""
import sys
import tempfile
import unittest
from pathlib import Path

from tests.helpers import ROOT

sys.path.insert(0, str(ROOT / "integration"))
import pack  # noqa: E402


class PackTest(unittest.TestCase):
    def test_the_pack_targets_minecraft_26_3_on_fabric(self):
        lines = (pack.PACK / "pack.toml").read_text().splitlines()
        self.assertIn('minecraft = "26.3"', lines)
        self.assertTrue(any(line.startswith("fabric = ") for line in lines))

    def test_the_committed_pack_holds_no_jar(self):
        self.assertEqual(list(pack.PACK.rglob("*.jar")), [])

    def test_every_modrinth_mod_is_pinned_to_a_version(self):
        metafiles = sorted((pack.PACK / "mods").glob("*.pw.toml"))
        self.assertTrue(metafiles)
        for path in metafiles:
            # Python 3.9 has no tomllib: the pin is the `version` key of [update.modrinth].
            section = path.read_text().split("[update.modrinth]", 1)[1]
            self.assertRegex(section, r'\nversion = "\w+"', path.name)


class StageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def jar(self, relative):
        path = self.dir / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"jar")
        return path

    def test_local_jar_skips_the_sources_jar(self):
        self.jar("repo/build/libs/mod-1.0-sources.jar")
        expected = self.jar("repo/build/libs/mod-1.0.jar")
        self.assertEqual(pack.local_jar(self.dir / "repo"), expected)

    def test_local_jar_refuses_a_repository_that_was_not_built(self):
        (self.dir / "repo").mkdir()
        with self.assertRaises(SystemExit):
            pack.local_jar(self.dir / "repo")

    def test_stage_adds_jars_and_configs_without_touching_the_pack(self):
        before = sorted(p.relative_to(pack.PACK) for p in pack.PACK.rglob("*"))
        staging = pack.stage(pack.PACK, pack.CONFIG, self.jar("nomad_integration.jar"),
                             [self.jar("libs/house.jar")], self.dir / "staging")
        self.assertTrue((staging / "mods" / "nomad_integration.jar").is_file())
        self.assertTrue((staging / "mods" / "house.jar").is_file())
        self.assertTrue((staging / "mods" / "mobchampions.pw.toml").is_file())
        for config in pack.CONFIG.iterdir():
            self.assertTrue((staging / "config" / config.name).is_file(), config.name)
        self.assertEqual(sorted(p.relative_to(pack.PACK) for p in pack.PACK.rglob("*")), before)


if __name__ == "__main__":
    unittest.main()

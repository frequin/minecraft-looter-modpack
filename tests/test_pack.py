"""packwiz pack and its staging with the integration jar and configs."""
import sys
import tempfile
import unittest
from pathlib import Path

from tests.helpers import ROOT

sys.path.insert(0, str(ROOT / "integration"))
import pack  # noqa: E402

# The House Mods and the Adventurer's Compass fork, released on GitHub only.
HOUSE_MODS = ("shared-max-hearts", "death-capsule", "respawn-memory",
              "stronghold-map", "adventurers-compass")


class PackTest(unittest.TestCase):
    def test_the_pack_targets_minecraft_26_3_on_fabric(self):
        lines = (pack.PACK / "pack.toml").read_text().splitlines()
        self.assertIn('minecraft = "26.3"', lines)
        self.assertTrue(any(line.startswith("fabric = ") for line in lines))

    def test_the_committed_pack_holds_no_jar(self):
        self.assertEqual(list(pack.PACK.rglob("*.jar")), [])

    def test_every_mod_is_pinned_to_a_version(self):
        metafiles = sorted((pack.PACK / "mods").glob("*.pw.toml"))
        self.assertTrue(metafiles)
        for path in metafiles:
            # Python 3.9 has no tomllib: the pin is the `version` key of
            # [update.modrinth], or the release `tag` of [update.github].
            text = path.read_text()
            if "[update.github]" in text:
                self.assertRegex(text.split("[update.github]", 1)[1], r'\ntag = "[^"]+"', path.name)
            else:
                self.assertRegex(text.split("[update.modrinth]", 1)[1], r'\nversion = "\w+"', path.name)

    def test_house_mods_come_from_their_github_releases(self):
        for repo in HOUSE_MODS:
            text = (pack.PACK / "mods" / f"{repo}.pw.toml").read_text()
            self.assertIn(f'\nslug = "frequin/{repo}"', text)
            self.assertIn(f'url = "https://github.com/frequin/{repo}/releases/download/', text)


class FullTest(unittest.TestCase):
    def test_nomad_full_shares_the_versions_of_the_modpack(self):
        pack.check_same_versions(pack.PACK, pack.FULL)

    def test_nomad_full_holds_no_jar(self):
        self.assertEqual(list(pack.FULL.rglob("*.jar")), [])

    def test_nomad_full_only_adds_mods_to_the_modpack(self):
        base = {p.name for p in (pack.PACK / "mods").glob("*.pw.toml")}
        full = {p.name for p in pack.FULL.rglob("*.pw.toml")}
        self.assertTrue(full)
        self.assertEqual(base & full, set())

    def test_every_nomad_full_addition_is_pinned_to_a_version(self):
        for path in sorted(pack.FULL.rglob("*.pw.toml")):
            section = path.read_text().split("[update.modrinth]", 1)[1]
            self.assertRegex(section, r'\nversion = "\w+"', path.name)

    def test_the_mrpack_is_named_after_the_pack(self):
        self.assertEqual(pack.mrpack_name(pack.FULL), f"Nomad-Full-{pack.pack_version(pack.FULL)}.mrpack")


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

    def test_stage_adds_the_integration_jar_and_configs_without_touching_the_pack(self):
        before = sorted(p.relative_to(pack.PACK) for p in pack.PACK.rglob("*"))
        staging = pack.stage(pack.PACK, pack.CONFIG, self.jar("nomad_integration.jar"),
                             self.dir / "staging")
        self.assertTrue((staging / "mods" / "nomad_integration.jar").is_file())
        self.assertTrue((staging / "mods" / "mobchampions.pw.toml").is_file())
        for config in pack.CONFIG.iterdir():
            self.assertTrue((staging / "config" / config.name).is_file(), config.name)
        self.assertEqual(sorted(p.relative_to(pack.PACK) for p in pack.PACK.rglob("*")), before)

    def test_overlay_adds_nomad_full_to_the_whole_staged_modpack(self):
        staging = pack.stage(pack.PACK, pack.CONFIG, self.jar("nomad_integration.jar"),
                             self.dir / "staging")
        full = pack.overlay(staging, pack.FULL, self.dir / "full")
        self.assertTrue((full / "mods" / "nomad_integration.jar").is_file())
        self.assertTrue((full / "mods" / "mobchampions.pw.toml").is_file())
        for path in pack.FULL.rglob("*.pw.toml"):
            self.assertTrue((full / path.relative_to(pack.FULL)).is_file(), path.name)
        self.assertEqual(pack.pack_field(full, "name"), "Nomad Full")
        self.assertEqual((full / "index.toml").read_text(), (staging / "index.toml").read_text())
        self.assertFalse((staging / "mods" / "sodium.pw.toml").exists())

    def test_check_same_versions_refuses_a_plus_pack_left_behind(self):
        full = self.dir / "full"
        full.mkdir()
        (full / "pack.toml").write_text(
            (pack.FULL / "pack.toml").read_text().replace('version = "', 'version = "9', 1))
        with self.assertRaises(SystemExit):
            pack.check_same_versions(pack.PACK, full)


if __name__ == "__main__":
    unittest.main()

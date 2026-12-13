"""Build of the nomad_integration jar."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from tests.helpers import SOURCES, build_jar


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.jar = build_jar(Path(self.tmp.name) / "nomad_integration.jar")

    def tearDown(self):
        self.tmp.cleanup()

    def names(self):
        with zipfile.ZipFile(self.jar) as jar:
            return jar.namelist()

    def test_the_jar_carries_the_mod_metadata_at_its_root(self):
        with zipfile.ZipFile(self.jar) as jar:
            meta = json.loads(jar.read("fabric.mod.json"))
        self.assertEqual(meta["id"], "nomad_integration")
        self.assertEqual(meta["environment"], "*")

    def test_the_jar_holds_no_class(self):
        self.assertEqual([name for name in self.names() if name.endswith(".class")], [])

    def test_the_jar_holds_only_metadata_and_data(self):
        for name in self.names():
            self.assertTrue(name == "fabric.mod.json" or name.startswith("data/"), name)

    def test_the_jar_holds_every_data_file_of_the_sources(self):
        expected = {path.relative_to(SOURCES).as_posix()
                    for path in (SOURCES / "data").rglob("*") if path.is_file()}
        self.assertTrue(expected)
        self.assertLessEqual(expected, set(self.names()))

    def test_the_build_is_reproducible(self):
        again = build_jar(Path(self.tmp.name) / "again.jar")
        self.assertEqual(self.jar.read_bytes(), again.read_bytes())


class MetadataTest(unittest.TestCase):
    def setUp(self):
        self.meta = json.loads((SOURCES / "fabric.mod.json").read_text())

    def test_depends_only_on_the_loader_and_fabric_api(self):
        self.assertLessEqual(set(self.meta.get("depends", {})),
                             {"fabricloader", "fabric-api", "fabric-resource-conditions-api-v1"})

    def test_no_code_and_no_link_to_another_mod(self):
        for key in ("recommends", "suggests", "entrypoints", "mixins"):
            self.assertNotIn(key, self.meta)


if __name__ == "__main__":
    unittest.main()

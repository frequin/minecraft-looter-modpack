"""Links to the Capsule."""
import json
import unittest

from tests.helpers import entries, read_jar, required_mods

FORBIDDEN = "data/death_capsule/tags/item/forbidden.json"


class CapsuleLinksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads(read_jar()[FORBIDDEN])

    def test_the_forbidden_tag_is_conditioned_on_the_capsule_only(self):
        self.assertEqual(required_mods(self.doc), ["death_capsule"])

    def test_every_backpack_is_forbidden_in_the_capsule(self):
        self.assertEqual(entries(self.doc), {"#nemos_backpacks:backpacks/all": False})

    def test_the_tag_adds_without_replacing(self):
        self.assertIs(self.doc["replace"], False)


if __name__ == "__main__":
    unittest.main()

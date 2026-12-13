"""Helpers shared by the tests: jar build, Load Conditions, small DL folders."""
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "integration" / "build.py"
SOURCES = ROOT / "integration" / "nomad_integration"
CALIBRATION = ROOT / "tools" / "calibration"
INVENTORY = CALIBRATION / "chest-inventory.md"

# The calibration modules import each other by their short name.
if str(CALIBRATION) not in sys.path:
    sys.path.insert(0, str(CALIBRATION))


def build_jar(output):
    """Build the jar with `integration/build.py` into `output`; return `output`."""
    subprocess.run([sys.executable, "-I", str(BUILD), "--out", str(output)],
                   check=True, capture_output=True)
    return output


def read_jar():
    """Build the jar in a temporary folder; return {entry name: bytes}."""
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(build_jar(Path(tmp) / "nomad_integration.jar")) as jar:
            return {name: jar.read(name) for name in jar.namelist()}


def required_mods(doc):
    """Mods required by the file's `fabric:all_mods_loaded` Load Condition, in order."""
    [condition] = doc["fabric:load_conditions"]
    assert condition["condition"] == "fabric:all_mods_loaded", condition
    return condition["values"]


def entries(tag):
    """{id: required} of a tag's entries."""
    return {entry["id"]: entry.get("required", True) for entry in tag["values"]}


def diamond_table(count):
    return json.dumps({"type": "minecraft:chest", "pools": [{"rolls": 1, "entries": [{
        "type": "minecraft:item", "name": "minecraft:diamond",
        "functions": [{"function": "minecraft:set_count", "count": count}]}]}]})


def _vanilla_tables(dl):
    return dl / "VAN" / "jar" / "data" / "minecraft" / "loot_table" / "chests"


def small_dl(dl):
    """Minimal vanilla data: the Reference Table and a mansion that is too rich."""
    tables = _vanilla_tables(dl)
    tables.mkdir(parents=True)
    for name in ("end_city_treasure", "woodland_mansion", "buried_treasure"):
        (tables / f"{name}.json").write_text(diamond_table(10))
    return dl


def dl_with_stronghold_and_dungeon(dl):
    """Small DL: rich mansion, plus a stronghold and a dungeon (feature) with chests full of diamonds."""
    small_dl(dl)
    for name in ("stronghold_library", "simple_dungeon"):
        (_vanilla_tables(dl) / f"{name}.json").write_text(diamond_table(10))
    return dl

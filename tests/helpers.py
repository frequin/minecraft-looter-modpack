"""Helpers shared by the tests: jar build, Load Conditions."""
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "integration" / "build.py"
SOURCES = ROOT / "integration" / "nomad_integration"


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

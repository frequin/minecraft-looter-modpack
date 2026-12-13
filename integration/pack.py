"""Export the modpack as a Modrinth `.mrpack` with packwiz.

    python3 integration/pack.py [--repos-dir DIR] [--packwiz PATH] [--out PATH]

`pack/` holds the packwiz pack: the Third-party Mods found on Modrinth, as
`mods/*.pw.toml`. The other files are added to a copy of it, as overrides:
- `nomad_integration.jar`, built by `build.py`;
- the jars of the mods without a Modrinth release (the House Mods and the
  Adventurer's Compass fork), taken from `<repos-dir>/<repo>/build/libs/`;
- the shipped configs of `integration/config/`.
The copy lives in `integration/build/pack/`; `pack/` is never changed.
"""
import argparse
import shutil
import subprocess
from pathlib import Path

import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PACK = ROOT / "pack"
CONFIG = HERE / "config"
BUILD_DIR = HERE / "build"
STAGING = BUILD_DIR / "pack"
DEFAULT_REPOS_DIR = ROOT.parent

# Repository of each mod with no Modrinth release (built with `./gradlew build`).
LOCAL_MODS = ("shared-max-hearts", "death-capsule", "respawn-memory",
              "stronghold-map", "adventurers-compass")


def local_jar(repo_dir):
    """The single mod jar of `<repo>/build/libs/` (sources jar excluded)."""
    libs = repo_dir / "build" / "libs"
    jars = sorted(p for p in libs.glob("*.jar") if not p.name.endswith("-sources.jar"))
    if len(jars) != 1:
        raise SystemExit(f"{libs}: expected one mod jar, found {[p.name for p in jars]}"
                         " (run ./gradlew build in the repository)")
    return jars[0]


def stage(pack, config, integration_jar, local_jars, staging):
    """Copy `pack` into `staging` and add the jars and configs as overrides."""
    if staging.exists():
        shutil.rmtree(staging)
    shutil.copytree(pack, staging)
    mods = staging / "mods"
    mods.mkdir(exist_ok=True)
    for jar in [integration_jar, *local_jars]:
        shutil.copy2(jar, mods / jar.name)
    shutil.copytree(config, staging / "config", dirs_exist_ok=True)
    return staging


def pack_version(pack):
    for line in (pack / "pack.toml").read_text().splitlines():
        if line.startswith("version"):
            return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("pack.toml has no version")


def default_packwiz():
    found = shutil.which("packwiz")
    return Path(found) if found else Path.home() / "go" / "bin" / "packwiz"


def export(packwiz, staging, out):
    subprocess.run([str(packwiz), "refresh"], cwd=staging, check=True)
    subprocess.run([str(packwiz), "modrinth", "export", "-o", str(out)], cwd=staging, check=True)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repos-dir", type=Path, default=DEFAULT_REPOS_DIR,
                        help="folder holding the repositories of LOCAL_MODS")
    parser.add_argument("--packwiz", type=Path, default=default_packwiz())
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    integration_jar = build.build(build.SOURCES, build.DEFAULT_OUT)
    local_jars = [local_jar(args.repos_dir / repo) for repo in LOCAL_MODS]
    staging = stage(PACK, CONFIG, integration_jar, local_jars, STAGING)
    out = (args.out or BUILD_DIR / f"Nomad-{pack_version(PACK)}.mrpack").resolve()
    print(export(args.packwiz, staging, out))


if __name__ == "__main__":
    main()

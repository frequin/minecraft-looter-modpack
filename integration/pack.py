"""Export the modpack and Nomad Full as Modrinth `.mrpack` files with packwiz.

    python3 integration/pack.py [--repos-dir DIR] [--packwiz PATH] [--out-dir DIR]

`pack/` holds the packwiz pack: the Third-party Mods found on Modrinth, as
`mods/*.pw.toml`. The other files are added to a copy of it, as overrides:
- `nomad_integration.jar`, built by `build.py`;
- the jars of the mods without a Modrinth release (the House Mods and the
  Adventurer's Compass fork), taken from `<repos-dir>/<repo>/build/libs/`;
- the shipped configs of `integration/config/`.
The copy lives in `integration/build/pack/`; `pack/` is never changed.

`pack-full/` is the overlay of Nomad Full: a packwiz pack holding only what
Nomad Full adds (client mods, shaders…). Its files, `pack.toml` included, are
copied over a copy of the staged pack, in `integration/build/pack-full/`, so
Nomad Full always holds the whole modpack.
"""
import argparse
import shutil
import subprocess
from pathlib import Path

import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PACK = ROOT / "pack"
FULL = ROOT / "pack-full"
CONFIG = HERE / "config"
BUILD_DIR = HERE / "build"
STAGING = BUILD_DIR / "pack"
FULL_STAGING = BUILD_DIR / "pack-full"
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


def overlay(staging, full, full_staging):
    """Copy `staging` into `full_staging` and copy the files of `full` over it.

    `index.toml` is left out: `packwiz refresh` rebuilds it from the files.
    """
    if full_staging.exists():
        shutil.rmtree(full_staging)
    shutil.copytree(staging, full_staging)
    for path in sorted(full.rglob("*")):
        relative = path.relative_to(full)
        if path.is_file() and relative != Path("index.toml"):
            (full_staging / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, full_staging / relative)
    return full_staging


def pack_field(pack, key):
    """Value of the first `key = "…"` line of `pack.toml` (no tomllib in Python 3.9)."""
    for line in (pack / "pack.toml").read_text().splitlines():
        name, _, value = line.partition("=")
        if name.strip() == key:
            return value.strip().strip('"')
    raise SystemExit(f"{pack}/pack.toml has no {key}")


def pack_version(pack):
    return pack_field(pack, "version")


SHARED_FIELDS = ("version", "minecraft", "fabric")


def check_same_versions(pack, full):
    """Nomad Full is released with the modpack: same pack, Minecraft and Fabric versions."""
    for key in SHARED_FIELDS:
        if pack_field(pack, key) != pack_field(full, key):
            raise SystemExit(f"pack-full/pack.toml: {key} must be {pack_field(pack, key)!r}"
                             f" as in pack/pack.toml")


def mrpack_name(pack):
    """`Nomad Full` 0.1.0 -> `Nomad-Full-0.1.0.mrpack`."""
    return f"{pack_field(pack, 'name').replace(' ', '-')}-{pack_version(pack)}.mrpack"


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
    parser.add_argument("--out-dir", type=Path, default=BUILD_DIR)
    args = parser.parse_args()

    check_same_versions(PACK, FULL)
    integration_jar = build.build(build.SOURCES, build.DEFAULT_OUT)
    local_jars = [local_jar(args.repos_dir / repo) for repo in LOCAL_MODS]
    staging = stage(PACK, CONFIG, integration_jar, local_jars, STAGING)
    full_staging = overlay(staging, FULL, FULL_STAGING)
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    for pack in (staging, full_staging):
        print(export(args.packwiz, pack, out_dir / mrpack_name(pack)))


if __name__ == "__main__":
    main()

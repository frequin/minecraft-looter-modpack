"""Build the resource-only nomad_integration jar.

    python3 integration/build.py [--out PATH]

Zips `integration/nomad_integration/` (fabric.mod.json + data/) into
`integration/build/nomad_integration.jar` by default. The jar is reproducible:
sorted entries, fixed date.
"""
import argparse
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = HERE / "nomad_integration"
DEFAULT_OUT = HERE / "build" / "nomad_integration.jar"
FIXED_DATE = (1980, 1, 1, 0, 0, 0)


def source_files(src):
    files = [src / "fabric.mod.json"]
    files += sorted(p for p in (src / "data").rglob("*") if p.is_file())
    return files


def build(src, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as jar:
        for path in source_files(src):
            info = zipfile.ZipInfo(path.relative_to(src).as_posix(), FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            jar.writestr(info, path.read_bytes())
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    print(build(SOURCES, args.out))


if __name__ == "__main__":
    main()

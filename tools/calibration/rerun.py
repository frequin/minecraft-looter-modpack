"""Rerun the whole calibration with one command.

Usage (Python 3, isolated mode, from a folder other than DL/):

    python3 -I tools/calibration/rerun.py DL [--work FOLDER]

Extracts points and compositions (`calibration.py`), computes the Imposed Values
(`rich_structures.py`), then regenerates the versioned outputs of the repo:
- the `data/<ns>/loot_value/…` files of the `nomad_integration` jar, all deleted then rewritten;
- the list of Rich Structures `rich_structures.json` ({structure: 10}, every dimension),
  in the shape Adventurer's Compass expects for `perStructureXpLevels`;
- the shipped Adventurer's Compass config `integration/config/adventurerscompass.json`: the
  `common` block of the mod's default plus that list (`compass_config.py`, which can also
  regenerate it on its own, without extraction).

Intermediate results (`data.json`, `imposed_values.json`) go to `--work` when given.
Fixed seed: same inputs, same files.
"""
import argparse, json, os, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import calibration, compass_config, imposed_values, rich_structures
from compass_config import HERE, ROOT

INVENTORY = os.path.join(HERE, 'chest-inventory.md')
JAR_SOURCES = os.path.join(ROOT, 'integration', 'nomad_integration')

# Loot Value settings: must stay those of the Stronghold Map's `loot_value_settings.json`.
REFERENCE = 'minecraft:chests/end_city_treasure'
GAMMA = 2.0
PMAX = 0.5
# Limit of P(≥ 2 Waypoints) in an emptied structure: common / rare structures.
P2_COMMON, P2_RARE = 0.10, 0.25


def _write_json(obj, path):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write('\n')


def rerun(dl, work=None, inventory=INVENTORY, jar_sources=JAR_SOURCES,
          rich_path=compass_config.RICH, compass_path=compass_config.OUTPUT):
    """Rerun the whole calibration and rewrite the versioned outputs (paths settable for tests)."""
    data = calibration.extract(dl, inventory)
    imposed, summary = rich_structures.impose(data, REFERENCE, GAMMA, PMAX, P2_COMMON, P2_RARE)
    if work:
        os.makedirs(work, exist_ok=True)
        _write_json(data, os.path.join(work, 'data.json'))
        _write_json(imposed, os.path.join(work, 'imposed_values.json'))
    files = imposed_values.write(imposed, jar_sources)
    rich = rich_structures.rich_structures(data, imposed, REFERENCE, GAMMA, PMAX)
    _write_json(rich, rich_path)
    compass_config.write(rich, compass_path)
    return dict(summary=summary, loot_value=files, rich=rich)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('dl', help='folder of the structure mods archives and the vanilla data')
    parser.add_argument('--work', help='folder where data.json and imposed_values.json are kept')
    args = parser.parse_args(argv)
    result = rerun(args.dl, args.work)
    print(result['summary'])
    per_namespace = {}
    for path in result['loot_value']:
        namespace = path.split('/')[1]
        per_namespace[namespace] = per_namespace.get(namespace, 0) + 1
    print(f"{len(result['loot_value'])} loot_value files:",
          ', '.join(f'{namespace} {count}' for namespace, count in sorted(per_namespace.items())))
    print(f"{len(result['rich'])} Rich Structures")


if __name__ == '__main__':
    main()

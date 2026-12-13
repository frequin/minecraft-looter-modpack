"""Adventurer's Compass config shipped by the modpack.

Usage (fast, without rerunning the extraction):

    python3 tools/calibration/compass_config.py

Starts from the `common` block of the default the mod writes (`docs/reference/adventurerscompass-…/`)
and only changes `perStructureXpLevels`, filled with the list of Rich Structures
(`rich_structures.json`). The `client` block is not shipped: the mod fills it in with its defaults.
Writes `integration/config/adventurerscompass.json`. `rerun.py` calls it too.
"""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DEFAULT = os.path.join(ROOT, 'docs', 'reference', 'adventurerscompass-26.3-1.0.0', 'adventurerscompass.json')
RICH = os.path.join(HERE, 'rich_structures.json')
OUTPUT = os.path.join(ROOT, 'integration', 'config', 'adventurerscompass.json')


def generate(default, rich):
    """Modpack config: `common` block of `default`, `perStructureXpLevels` = `rich`
    ({structure: levels})."""
    common = copy.deepcopy(default['common'])
    common['perStructureXpLevels'] = {structure: rich[structure] for structure in sorted(rich)}
    return {'common': common}


def write(rich, output=OUTPUT, default=DEFAULT):
    """Write the generated config to `output`; return the config."""
    with open(default, encoding='utf-8') as f:
        config = generate(json.load(f), rich)
    with open(output, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False); f.write('\n')
    return config


def main():
    with open(RICH, encoding='utf-8') as f:
        rich = json.load(f)
    write(rich)
    print(f'{len(rich)} Rich Structures → {os.path.relpath(OUTPUT, ROOT)}')


if __name__ == '__main__':
    main()

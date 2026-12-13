"""Imposed Values → `loot_value` files of the jar.

Each table `<ns>:<path>` becomes `data/<ns>/loot_value/<path>.json`, with a Load Condition on
`stronghold_map` and on the Fabric id of the mod that owns `<ns>` (`stronghold_map` alone for
`minecraft:`).
"""
import json
from pathlib import Path

# Data namespace → Fabric id of the mod.
MOD_IDS = {
    'mes': 'mes', 'mmr': 'mmr', 'mmv': 'mmv', 'mns': 'mns', 'mss': 'mss', 'mtr': 'mtr', 'mvs': 'mvs',
    'repurposed_structures': 'repurposed_structures',
    'adorabuild_structures': 'adorabuild_structures',
}

# Tables whose Imposed Value the Stronghold Map ships itself.
SHIPPED_BY_THE_MAP = {'minecraft:chests/buried_treasure'}


def _content(value, mods):
    doc = {
        'fabric:load_conditions': [{'condition': 'fabric:all_mods_loaded', 'values': mods}],
        'value': float(value),
    }
    return json.dumps(doc, indent=2) + '\n'


def files(imposed):
    """{table: value} → {path inside the jar: JSON content}."""
    out = {}
    for table, value in sorted(imposed.items()):
        if table in SHIPPED_BY_THE_MAP: continue
        ns, path = table.split(':', 1)
        if ns == 'minecraft':
            mods = ['stronghold_map']
        elif ns in MOD_IDS:
            mods = ['stronghold_map', MOD_IDS[ns]]
        else:
            raise ValueError(f'{table}: unknown Fabric id for namespace {ns} (MOD_IDS)')
        out[f'data/{ns}/loot_value/{path}.json'] = _content(value, mods)
    return out


def write(imposed, data_root):
    """Replace every `data/*/loot_value/**.json` file under `data_root` (the jar sources)."""
    root = Path(data_root)
    for old in sorted(root.glob('data/*/loot_value/**/*.json')):
        old.unlink()
    for folder in sorted(root.glob('data/*/loot_value/**/'), key=lambda path: -len(path.parts)):
        if not any(folder.iterdir()): folder.rmdir()
    out = files(imposed)
    for rel, content in out.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
    return out

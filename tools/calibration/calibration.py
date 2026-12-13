"""Loot Value calibration: Scale, Reference Table, Pmax, γ.

Usage: python3 -I calibration.py <archives folder> <chest-inventory.md> <output.json>

1. Points (Scale, loot_value.py) of each chest loot table.
2. Loot table composition of each structure (jigsaw.py, scaled to the median chest count of
   the inventory; hand-written compositions for the structures coded in Java).
3. For a setting (R, Pmax, γ): value = min(1, points / R), chance = Pmax × value^γ,
   expected Waypoints and P(≥ 2) per emptied structure, then pace over a basket of structures.
"""
import sys, json, re, random, collections, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import index, loot_value, jigsaw

MOD_NS = ('minecraft', 'mes', 'mmr', 'mmv', 'mns', 'mss', 'mtr', 'mvs', 'repurposed_structures')
NOT_CHEST = re.compile(r'(archaeology|/pots?/|_pot$|vault|dispenser|suspicious|gameplay|entities/|blocks/|'
                       r'equipment|shearing|fishing|gift|barter|spawners/|traps/|_gravel$|_sand$|spawn_bonus)')
STRONGHOLD = re.compile(r'stronghold')

# --- Structures coded in Java (or not simulated): hand-written compositions ---------------
MANUAL = {
    # id: (dimension, spacing, {table: mean chests}, note)
    'minecraft:buried_treasure': ('Overworld', None, {'minecraft:chests/buried_treasure': 1}, 'found by map'),
    'minecraft:igloo': ('Overworld', 32, {'minecraft:chests/igloo_chest': 0.5}, 'basement 1 time in 2'),
    'minecraft:mansion': ('Overworld', 80, {'minecraft:chests/woodland_mansion': 6}, 'n estimated 3–10'),
    'minecraft:ocean_ruin': ('Overworld', 20, {'minecraft:chests/underwater_ruin_small': 1.4,
                                              'minecraft:chests/underwater_ruin_big': 0.6}, 'group of ruins, estimated'),
    'minecraft:ruined_portal': ('Overworld', 40, {'minecraft:chests/ruined_portal': 1}, ''),
    'minecraft:shipwreck': ('Overworld', 24, {'minecraft:chests/shipwreck_supply': 0.8, 'minecraft:chests/shipwreck_map': 0.8,
                                             'minecraft:chests/shipwreck_treasure': 0.8}, 'full wreck 3, half 1–2'),
    'minecraft:abandoned_camp': ('Overworld', 37, {'minecraft:barrels/abandoned_camp_barrel': 1.6,
                                                  'minecraft:chests/abandoned_camp_common_chest': 0.8,
                                                  'minecraft:chests/abandoned_camp_secret_chest': 0.14}, 'inventory'),
    'feature:monster_room': ('Overworld', None, {'minecraft:chests/simple_dungeon': 1.5}, 'feature, outside baskets'),
}
for b in ['birch', 'dappled', 'desert', 'jungle', 'mangrove', 'oak', 'savanna', 'snowy', 'taiga']:
    MANUAL[f'repurposed_structures:mansion_{b}'] = ('Overworld', 225 if b not in ('dappled', 'mangrove') else 100,
        {f'repurposed_structures:chests/mansions/{b}': 5, f'repurposed_structures:chests/mansions/{b}_storage': 2},
        'not simulated, assumed like the vanilla mansion')
for b, dim in [('desert', 'Overworld'), ('icy', 'Overworld'), ('jungle', 'Overworld'), ('nether', 'Nether')]:
    MANUAL[f'repurposed_structures:monument_{b}'] = (dim, 91 if dim == 'Overworld' else 320,
        {f'repurposed_structures:chests/monuments/{b}': 2}, 'not simulated, 2 chests assumed')
for b in ['badlands', 'dark_forest', 'deep', 'desert', 'icy', 'jungle', 'mushroom', 'nether', 'ocean', 'snow', 'swamp']:
    MANUAL[f'feature:rs_dungeon_{b}'] = ('Nether' if b == 'nether' else 'Overworld', None,
        {f'repurposed_structures:chests/dungeons/{b}': 1.5}, 'feature, outside baskets')

VANILLA_SIM = {  # vanilla jigsaw id -> (inventory n, spacing)
    'minecraft:ancient_city': (23, 24), 'minecraft:bastion_remnant': (7, 27), 'minecraft:pillager_outpost': (1, 32),
    'minecraft:trial_chambers': (13, 34), 'minecraft:village_plains': (2, 34), 'minecraft:village_desert': (3, 34),
    'minecraft:village_savanna': (5, 34), 'minecraft:village_snowy': (4, 34), 'minecraft:village_taiga': (5, 34),
}
VANILLA_SET = {'minecraft:village_plains': 'villages', 'minecraft:village_desert': 'villages',
               'minecraft:village_savanna': 'villages', 'minecraft:village_snowy': 'villages',
               'minecraft:village_taiga': 'villages'}
REPLACED = {'minecraft:desert_pyramid', 'minecraft:jungle_pyramid', 'minecraft:fortress', 'minecraft:mineshaft',
            'minecraft:mineshaft_mesa', 'minecraft:stronghold'}


def parse_n(cell):
    cell = cell.strip()
    m = re.match(r'(\d+(?:[.,]\d+)?)', cell)
    return float(m.group(1).replace(',', '.')) if m else None


def parse_inventory(path):
    """id -> (dim, set name, spacing, median n) for the per-mod tables."""
    out = {}
    for line in open(path, encoding='utf-8'):
        if not line.startswith('| `') or ':' not in line.split('|')[1]: continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        sid = cells[0].strip('`')
        if not re.match(r'^[a-z_]+:[a-z0-9_]+$', sid): continue
        m = re.match(r'([\w_]+)\s+(\d+)/(\d+)', cells[2])
        out[sid] = (cells[1], m.group(1) if m else cells[2], int(m.group(2)) if m else None, parse_n(cells[3]))
    return out


def loot_points(idx):
    ev = loot_value.Evaluator(idx['loot_table'])
    pts = {}
    for tid, f in idx['loot_table'].items():
        ns, path = tid.split(':', 1)
        if ns not in MOD_NS or NOT_CHEST.search(path): continue
        try: d = json.load(open(f))
        except Exception: continue
        if d.get('type') not in (None, 'minecraft:chest'): continue
        if ns == 'minecraft' and not (path.startswith('chests/') or path.startswith('barrels/')): continue
        pts[tid] = ev.table_value(tid)
    return pts


def compositions(idx, inv, nsims=30, seed=42):
    """id -> dict(dim, spacing, set, n, sims=[Counter table->scaled chests], note)."""
    rng = random.Random(seed)
    sim = jigsaw.Sim(idx)
    out = {}
    for sid, (dim, comp_, note) in [(k, (v[0], v[2], v[3])) for k, v in MANUAL.items()]:
        out[sid] = dict(dim=dim, spacing=MANUAL[sid][1], set=sid, n=sum(comp_.values()),
                        sims=[collections.Counter(comp_)], note=note)
    todo = dict(inv)
    for sid, (n, sp) in VANILLA_SIM.items():
        todo[sid] = ('Nether' if 'bastion' in sid else 'Overworld', VANILLA_SET.get(sid, sid), sp, n)
    for sid, (dim, setname, sp, n) in todo.items():
        if sid in out or sid not in idx['structure']: continue
        runs = [sim.run(sid, rng) for _ in range(nsims)]
        runs = [r for r in runs if r is not None]
        if not runs: continue
        mean_tot = sum(sum(r.values()) for r in runs) / len(runs)
        if mean_tot == 0: continue
        target = n if n else (0.5 if n == 0 else mean_tot)
        k = target / mean_tot
        sims = [collections.Counter({t: c * k for t, c in r.items()}) for r in runs]
        out[sid] = dict(dim=dim, spacing=sp, set=setname, n=target, sims=sims,
                        note='' if n is not None else 'n not measured (raw simulation)')
    return out


def excluded(sid, dim):
    return dim.startswith('End') or bool(STRONGHOLD.search(sid))


def structure_stats(st, chance):
    """Expected Waypoints and P(>=2) when the structure is emptied (mean over the draws)."""
    E = P2 = 0.0
    for c in st['sims']:
        lam, logp0, s = 0.0, 0.0, 0.0
        for t, k in c.items():
            p = chance(t)
            if p <= 0: continue
            lam += k * p
            logp0 += k * math.log1p(-min(p, 0.999999))
            s += k * p / (1 - min(p, 0.999999))
        p0 = math.exp(logp0)
        E += lam; P2 += max(0.0, 1 - p0 - p0 * s)
    m = len(st['sims'])
    return E / m, P2 / m


def extract(dl, inventory_path):
    """Points of each chest table and composition of each structure (content of data.json)."""
    idx = index.build(dl)
    pts = loot_points(idx)
    inv = parse_inventory(inventory_path)
    comps = compositions(idx, inv)
    # tables found in at least one structure
    used = collections.Counter()
    for sid, st in comps.items():
        for c in st['sims']:
            for t, k in c.items(): used[t] += k / len(st['sims'])
    return dict(points=pts,
                structures={k: dict(dim=v['dim'], spacing=v['spacing'], set=v['set'], n=v['n'], note=v['note'],
                                    sims=[dict(c) for c in v['sims']]) for k, v in comps.items()},
                missing_tables=sorted(t for t in used if t not in pts))


if __name__ == '__main__':
    dl, inventory_path, output_path = sys.argv[1:4]
    data = extract(dl, inventory_path)
    json.dump(data, open(output_path, 'w'), indent=1)
    print(len(data['points']), 'tables', len(data['structures']), 'structures; tables without points:',
          data['missing_tables'][:30])

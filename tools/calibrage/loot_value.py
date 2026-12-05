"""Barème et espérance de points d'une loot table de coffre (format 26.3 et ancien)."""
import json

# --- Barème (points ~ « diamant-équivalent ») -------------------------------
BAREME = {
    'minecraft:diamond': 1, 'minecraft:diamond_ore': 1, 'minecraft:deepslate_diamond_ore': 1,
    'minecraft:diamond_block': 9,
    # outils/armures en diamant : nombre de diamants de la recette
    'minecraft:diamond_sword': 2, 'minecraft:diamond_spear': 1, 'minecraft:diamond_pickaxe': 3,
    'minecraft:diamond_axe': 3, 'minecraft:diamond_shovel': 1, 'minecraft:diamond_hoe': 2,
    'minecraft:diamond_helmet': 5, 'minecraft:diamond_chestplate': 8,
    'minecraft:diamond_leggings': 7, 'minecraft:diamond_boots': 4,
    # netherite
    'minecraft:netherite_scrap': 4, 'minecraft:ancient_debris': 4, 'minecraft:netherite_ingot': 16,
    'minecraft:netherite_block': 144, 'minecraft:netherite_upgrade_smithing_template': 8,
    'minecraft:elytra': 32, 'minecraft:totem_of_undying': 16,
    'minecraft:golden_apple': 2, 'minecraft:enchanted_golden_apple': 24,
}
for _p, _d in [('sword', 2), ('spear', 1), ('pickaxe', 3), ('axe', 3), ('shovel', 1), ('hoe', 2),
               ('helmet', 5), ('chestplate', 8), ('leggings', 7), ('boots', 4)]:
    BAREME['minecraft:netherite_' + _p] = 16 + _d
ENCHANT_PER_LEVEL = 0.15     # enchant_with_levels : points par niveau d'expérience moyen
ENCHANT_RANDOMLY = 0.5       # enchant_randomly : un enchantement au hasard (souvent faible)
ENCHANT_SET_PER_LEVEL = 1.0  # set_enchantments : points par niveau d'enchantement fixé
LOCATION_CHECK_P = 0.5       # condition de biome : inconnue au calcul, comptée à 50 %


def num(x, default=1.0):
    """Espérance d'un number provider."""
    if x is None: return default
    if isinstance(x, (int, float)): return float(x)
    t = x.get('type', 'minecraft:uniform')
    if t in ('minecraft:constant', 'constant'): return float(x['value'])
    if t in ('minecraft:uniform', 'uniform'):
        return (num(x.get('min', 0)) + num(x.get('max', 0))) / 2
    if t in ('minecraft:binomial', 'binomial'): return num(x['n']) * num(x['p'])
    if t in ('minecraft:sum',): return sum(num(v) for v in x['summands'])
    return default


def cond_p(c):
    """Probabilité qu'une (liste de) condition(s) passe."""
    if c is None: return 1.0
    if isinstance(c, list):
        p = 1.0
        for x in c: p *= cond_p(x)
        return p
    t = c.get('condition', c.get('type'))
    if t in ('minecraft:random_chance', 'random_chance'): return num(c.get('chance'), 1.0)
    if t in ('minecraft:location_check',): return LOCATION_CHECK_P
    if t in ('minecraft:inverted',): return 1 - cond_p(c.get('term'))
    if t in ('minecraft:all_of',): return cond_p(c.get('terms'))
    if t in ('minecraft:any_of',):
        q = 1.0
        for x in c.get('terms', []): q *= 1 - cond_p(x)
        return 1 - q
    return 1.0


def _conds(o):
    p = 1.0
    for k in ('conditions', 'condition', 'predicates', 'requirements'):
        if k in o: p *= cond_p(o[k])
    return p


def _mods(o):
    out = []
    for k in ('functions', 'modifier', 'modifiers'):
        v = o.get(k)
        if v is None: continue
        out.extend(v if isinstance(v, list) else [v])
    return out


def _ench_from_components(comp):
    pts = 0.0
    for k in ('minecraft:enchantments', 'minecraft:stored_enchantments', 'enchantments', 'stored_enchantments'):
        e = comp.get(k)
        if isinstance(e, dict):
            lv = e.get('levels', e)
            if isinstance(lv, dict):
                pts += sum(v for v in lv.values() if isinstance(v, (int, float))) * ENCHANT_SET_PER_LEVEL
    return pts


class Evaluator:
    def __init__(self, tables):
        self.tables = tables        # id -> chemin json
        self.cache = {}
        self.unknown_tags = set()

    def table_value(self, tid, stack=()):
        if tid in self.cache: return self.cache[tid]
        if tid in stack or tid not in self.tables: return 0.0
        d = json.load(open(self.tables[tid]))
        v = self.table_dict_value(d, stack + (tid,))
        self.cache[tid] = v
        return v

    def table_dict_value(self, d, stack):
        total = 0.0
        for p in d.get('pools', []):
            rolls = num(p.get('rolls'), 1.0)
            pc = _conds(p)
            entries = p.get('entries', [])
            ws, vs = [], []
            for e in entries:
                w = float(e.get('weight', 1)) * _conds(e)
                ws.append(w); vs.append(self.entry_value(e, stack))
            W = sum(ws)
            if W <= 0: continue
            per_roll = sum(w * v for w, v in zip(ws, vs)) / W
            total += pc * rolls * per_roll
        return total

    def entry_value(self, e, stack):
        t = e.get('type', 'minecraft:item')
        if t in ('minecraft:empty', 'empty'): return 0.0
        if t in ('minecraft:item', 'item'):
            return self.item_value(e.get('name'), _mods(e))
        if t in ('minecraft:loot_table', 'loot_table'):
            v = e.get('value', e.get('name'))
            if isinstance(v, str): base = self.table_value(v, stack)
            elif isinstance(v, dict): base = self.table_dict_value(v, stack)
            else: base = 0.0
            return base
        if t in ('minecraft:alternatives', 'alternatives'):
            rest, out = 1.0, 0.0
            for c in e.get('children', []):
                p = _conds(c)
                out += rest * p * self.entry_value(c, stack)
                rest *= 1 - p
            return out
        if t in ('minecraft:group', 'group', 'minecraft:sequence', 'sequence'):
            return sum(_conds(c) * self.entry_value(c, stack) for c in e.get('children', []))
        if t in ('minecraft:tag', 'tag'):
            self.unknown_tags.add(e.get('name'))
            return 0.0
        return 0.0

    def item_value(self, name, mods):
        count = 1.0
        ench = 0.0
        for m in mods:
            f = m.get('function', m.get('type', ''))
            p = _conds(m)
            if f.endswith('set_count'):
                c = num(m.get('count'), 1.0)
                count = count + p * c if m.get('add') else (1 - p) * count + p * c
            elif f.endswith('set_item'):
                name = m.get('item', name)
            elif f.endswith('enchant_with_levels'):
                ench += p * ENCHANT_PER_LEVEL * num(m.get('levels'), 0)
            elif f.endswith('enchant_randomly'):
                ench += p * ENCHANT_RANDOMLY
            elif f.endswith('set_enchantments'):
                lv = m.get('enchantments', {})
                ench += p * ENCHANT_SET_PER_LEVEL * sum(num(v, 0) for v in lv.values())
            elif f.endswith('set_components'):
                ench += p * _ench_from_components(m.get('components', {}))
        return count * (BAREME.get(name, 0.0) + ench)

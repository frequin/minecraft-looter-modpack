"""Composition en loot tables d'une structure jigsaw (Monte-Carlo simplifié, sans collisions).

Le but n'est pas de compter les coffres (l'inventaire le fait déjà, avec collisions), mais
d'estimer la *proportion* de chaque loot table parmi les conteneurs. Le total est ensuite
recalé sur le nombre médian de coffres de l'inventaire.
"""
import json, random, re, collections
import nbt as nbtlib

CONTAINER_RE = re.compile(r'(chest|barrel|shulker_box)$')
RS_MINECART = re.compile(r'repurposed_structures:minecarts/(\w+)_mineshaft_minecart')


class Templates:
    def __init__(self, idx):
        self.idx = idx
        self.cache = {}

    def scan(self, loc):
        """-> (Counter loot_table -> n, list of (pool, name, target) jigsaws)."""
        if loc in self.cache: return self.cache[loc]
        f = self.idx['structure_nbt'].get(loc)
        loot, jig = collections.Counter(), []
        if f:
            try:
                d = nbtlib.read_nbt(f)
            except Exception:
                d = {}
            pal = d.get('palette') or (d.get('palettes') or [[]])[0]
            for b in d.get('blocks', []):
                bn = b.get('nbt')
                if not bn: continue
                pe = pal[b['state']] if b['state'] < len(pal) else {}; name = pe.get('Name') or pe.get('id') or bn.get('id', '')
                if name == 'minecraft:jigsaw':
                    pool = bn.get('pool', 'minecraft:empty')
                    if pool != 'minecraft:empty':
                        jig.append((pool, bn.get('name', ''), bn.get('target', '')))
                elif 'LootTable' in bn and CONTAINER_RE.search(name):
                    loot[bn['LootTable']] += 1
            for e in d.get('entities', []):
                en = e.get('nbt', {})
                if en.get('id') == 'minecraft:chest_minecart' and 'LootTable' in en:
                    loot[en['LootTable']] += 1
        self.cache[loc] = (loot, jig)
        return loot, jig


def element_locations(el):
    t = el.get('element_type', '')
    if t.endswith('list_pool_element'):
        out = []
        for i, sub in enumerate(el.get('elements', [])):
            out += [(l, i > 0) for l, _ in element_locations(sub)]   # calques : jigsaw du 1er seulement
        return out
    if t.endswith('feature_pool_element'):
        m = RS_MINECART.match(el.get('feature', ''))
        return [('#minecart:' + m.group(1), False)] if m else []
    if 'location' in el:
        return [(el['location'], False)]
    return []


class Sim:
    def __init__(self, idx, max_pieces=1500):
        self.idx = idx
        self.tpl = Templates(idx)
        self.pools = {}
        self.max_pieces = max_pieces

    def pool(self, pid):
        if pid not in self.pools:
            f = self.idx['template_pool'].get(pid)
            els = json.load(open(f)).get('elements', []) if f else []
            self.pools[pid] = [(e.get('weight', 1), e['element']) for e in els]
        return self.pools[pid]

    def caps(self, sid):
        ns, path = sid.split(':')
        f = self.idx['spawn_counts'].get(f'{ns}:{path}')
        out = {}
        if f:
            for c in json.load(open(f)).get('pieces_spawn_counts', []):
                if 'nbt_piece_name' in c:
                    out[c['nbt_piece_name']] = c.get('never_spawn_more_than_this_many', 10 ** 9)
        return out

    def piece_loot(self, loc):
        if loc.startswith('#minecart:'):
            return collections.Counter({f'repurposed_structures:chests/mineshafts/{loc[10:]}': 1}), []
        return self.tpl.scan(loc)

    def run(self, sid, rng):
        s = json.load(open(self.idx['structure'][sid]))
        start, size = s.get('start_pool'), s.get('size', 7)
        if not start: return None
        caps, used = self.caps(sid), collections.Counter()
        loot = collections.Counter()

        def pick(pid):
            opts = []
            for w, el in self.pool(pid):
                locs = element_locations(el)
                if any(used[l] >= caps.get(l, 10 ** 9) for l, _ in locs): continue
                opts.append((w, locs))
            if not opts: return []
            tot = sum(w for w, _ in opts)
            r = rng.random() * tot
            for w, locs in opts:
                r -= w
                if r <= 0: return locs
            return opts[-1][1]

        queue = collections.deque()
        def place(locs, depth, via_target):
            jigs = []
            for loc, overlay in locs:
                used[loc] += 1
                l, j = self.piece_loot(loc)
                loot.update(l)
                if not overlay: jigs += j
            if via_target is not None and jigs:
                # le jigsaw qui a servi à accrocher la pièce n'ouvre pas de branche
                k = next((i for i, j in enumerate(jigs) if j[1] == via_target), rng.randrange(len(jigs)))
                jigs.pop(k)
            for j in jigs: queue.append((j, depth + 1))

        place(pick(start), 0, None)
        pieces = 1
        while queue and pieces < self.max_pieces:
            (pool, name, target), depth = queue.popleft()
            if depth > size: continue
            locs = pick(pool)
            if not locs: continue
            pieces += 1
            place(locs, depth, target)
        return loot

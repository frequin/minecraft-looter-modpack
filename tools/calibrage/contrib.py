"""Tables qui pèsent le plus : points, coffres par structure, structures où elles apparaissent."""
import sys, json, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from calibrage import excluded
d = json.load(open(sys.argv[1])); R = d['points'][sys.argv[2]] if sys.argv[2] in d['points'] else float(sys.argv[2])
imp = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
occ = collections.defaultdict(list)
for sid, st in d['structures'].items():
    if excluded(sid, st['dim']): continue
    agg = collections.Counter()
    for c in st['sims']:
        for t, k in c.items(): agg[t] += k / len(st['sims'])
    for t, k in agg.items(): occ[t].append((k, sid))
rows = []
for t, l in occ.items():
    v = imp.get(t, max(0, min(1, d['points'].get(t, 0) / R)))
    rows.append((v, t, d['points'].get(t, 0), sorted(l, reverse=True)))
for v, t, p, l in sorted(rows, reverse=True):
    if v < float(sys.argv[4] if len(sys.argv) > 4 else 0.3): continue
    print(f'{t:55s} pts={p:6.1f} v={v:.2f} ' + ', '.join(f'{s.split(":")[1]}×{k:.1f}' for k, s in l[:6]) + (f' (+{len(l)-6})' if len(l) > 6 else ''))

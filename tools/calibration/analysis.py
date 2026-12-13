"""Analysis: values, chances, per-structure statistics and pace over a basket.

Usage: python3 -I analysis.py data.json [--imposed imposed.json] [--grid] [--R table|points] [--pmax x] [--gamma g]
"""
import sys, json, math, random, re, collections, argparse
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from calibration import structure_stats, excluded

UNDERGROUND = re.compile(r'(mineshaft|^mmr:)')


def load(path, imposed_path=None):
    d = json.load(open(path))
    imposed = json.load(open(imposed_path)) if imposed_path else {}
    return d, imposed


def make_value(pts, imposed, R):
    def value(t):
        if t in imposed: return imposed[t]
        return max(0.0, min(1.0, pts.get(t, 0.0) / R))
    return value


def baskets(structs):
    """Encounter weight ~ 1/spacing², shared between the structures of one set."""
    share = collections.Counter()
    for sid, st in structs.items():
        if st['spacing']: share[(sid.split(':')[0], st['set'])] += 1
    out = {'surface': {}, 'all': {}, 'notable': {}}
    for sid, st in structs.items():
        if not st['spacing'] or excluded(sid, st['dim']) or sid.startswith('feature:'): continue
        sp = 16 if st['spacing'] == 1 else st['spacing']  # RS mineshafts: 1/0 + frequency ~ vanilla mineshafts
        w = 1.0 / sp ** 2 / share[(sid.split(':')[0], st['set'])]
        out['all'][sid] = w
        if not UNDERGROUND.search(sid):
            out['surface'][sid] = w
            if st['n'] >= 3: out['notable'][sid] = w
    return out


def per_structure(structs, chance):
    res = {}
    for sid, st in structs.items():
        if excluded(sid, st['dim']):
            res[sid] = (0.0, 0.0); continue
        res[sid] = structure_stats(st, chance)
    return res


def basket_mean(res, w):
    W = sum(w.values())
    return sum(res[s][0] * x for s, x in w.items()) / W


def solve_pmax(structs, value, gamma, w, target, lo=1e-4, hi=1.0):
    def mean(pm):
        ch = lambda t: pm * value(t) ** gamma
        return basket_mean({s: structure_stats(structs[s], ch) for s in w}, w)
    if mean(hi) < target: return None
    for _ in range(40):
        mid = (lo + hi) / 2
        if mean(mid) < target: lo = mid
        else: hi = mid
    return hi


def run_monte_carlo(structs, chance, w, n_struct, trials=20000, seed=7):
    rng = random.Random(seed)
    ids, ws = list(w), [w[s] for s in w]
    tot = collections.Counter()
    for _ in range(trials):
        j = 0
        for sid in rng.choices(ids, ws, k=n_struct):
            st = structs[sid]
            c = rng.choice(st['sims'])
            for t, k in c.items():
                p = chance(t)
                if p <= 0: continue
                kk = int(k) + (1 if rng.random() < k - int(k) else 0)
                for _ in range(kk):
                    if rng.random() < p: j += 1
        tot[j] += 1
    return tot


def structures_to_8(structs, chance, w, trials=5000, seed=11, cap=200):
    rng = random.Random(seed)
    ids, ws = list(w), [w[s] for s in w]
    counts = []
    for _ in range(trials):
        j, n = 0, 0
        while j < 8 and n < cap:
            sid = rng.choices(ids, ws)[0]; n += 1
            c = rng.choice(structs[sid]['sims'])
            for t, k in c.items():
                p = chance(t)
                if p <= 0: continue
                kk = int(k) + (1 if rng.random() < k - int(k) else 0)
                for _ in range(kk):
                    if rng.random() < p: j += 1
        counts.append(n)
    counts.sort()
    q = lambda f: counts[int(f * (len(counts) - 1))]
    return q(0.1), q(0.5), q(0.9)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('data'); ap.add_argument('--imposed')
    ap.add_argument('--R', default='minecraft:chests/bastion_treasure')
    ap.add_argument('--pmax', type=float); ap.add_argument('--gamma', type=float, default=2.0)
    ap.add_argument('--grid', action='store_true'); ap.add_argument('--basket', default='notable')
    ap.add_argument('--target', type=float, default=8 / 17.5)
    ap.add_argument('--table', action='store_true'); ap.add_argument('--values', action='store_true')
    a = ap.parse_args()
    d, imposed = load(a.data, a.imposed)
    pts, structs = d['points'], d['structures']
    R = pts[a.R] if a.R in pts else float(a.R)
    value = make_value(pts, imposed, R)
    B = baskets(structs)
    if a.grid:
        for g in (1.0, 1.5, 2.0, 2.5, 3.0):
            row = []
            for bk in ('surface', 'notable', 'all'):
                pm = solve_pmax(structs, value, g, B[bk], a.target)
                row.append(f'{bk}: Pmax={pm:.3f}' if pm else f'{bk}: impossible')
            print(f'R={R:.2f} γ={g}:', ' | '.join(row))
        sys.exit()
    pm = a.pmax or solve_pmax(structs, value, a.gamma, B[a.basket], a.target)
    chance = lambda t: pm * value(t) ** a.gamma
    res = per_structure(structs, chance)
    print(f'R={R:.2f} Pmax={pm:.3f} γ={a.gamma}')
    for bk, w in B.items():
        m = basket_mean(res, w)
        W = sum(w.values())
        over = sum(x for s, x in w.items() if res[s][1] >= 0.05) / W
        mc = run_monte_carlo(structs, chance, w, 17, trials=4000)
        p8 = sum(v for k, v in mc.items() if k >= 8) / sum(mc.values())
        q = structures_to_8(structs, chance, w, trials=2000)
        print(f'  basket {bk:9s}: {len(w)} structures, Waypoints/emptied structure = {m:.3f} '
              f'(8 Waypoints in ~{8 / m:.1f}), P(≥8 in 17) = {p8:.2f}, structures for 8 (p10/p50/p90) = {q}, '
              f'share of encounters with P(≥2) ≥ 5 % = {over:.1%}')
    if a.table:
        Wn = B['all']; Wt = sum(Wn.values())
        rows = sorted(res.items(), key=lambda kv: -kv[1][0])
        for sid, (e, p2) in rows:
            st = structs[sid]
            print(f'{sid:55s} {st["dim"][:9]:9s} n={st["n"]:6.1f} w={Wn.get(sid, 0) / Wt * 100:5.2f}% E={e:.3f} P2={p2 * 100:5.1f}%')
    if a.values:
        used = collections.Counter()
        for sid, st in structs.items():
            if excluded(sid, st['dim']): continue
            for c in st['sims']:
                for t, k in c.items(): used[t] += k / len(st['sims'])
        for t in sorted(used, key=lambda t: -value(t)):
            print(f'{t:65s} pts={pts.get(t, 0):7.2f} v={value(t):.3f} p={chance(t) * 100:6.2f}%')


COMMON_SPACING = 48   # "common structure": placement spacing ≤ 48 chunks


def p2_limit(st, common=0.05, rare=0.20):
    sp = 16 if st['spacing'] == 1 else st['spacing']
    return common if (sp is None or sp <= COMMON_SPACING) else rare


def auto_impose(structs, pts, R, pmax, gamma, base=None, common=0.05, rare=0.20, step=0.85, max_iter=3000):
    """Lower step by step the value of the table that weighs the most in the worst structure,
    until P(≥2) is under its limit everywhere (End and strongholds aside). Return {table: imposed value}."""
    imp = dict(base or {})
    value = make_value(pts, imp, R)
    agg = {}
    for sid, st in structs.items():
        if excluded(sid, st['dim']): continue
        a = collections.Counter()
        for c in st['sims']:
            for t, k in c.items(): a[t] += k / len(st['sims'])
        agg[sid] = a
    for _ in range(max_iter):
        ch = lambda t: pmax * value(t) ** gamma
        worst, wx = None, 0.0
        for sid in agg:
            e, p2 = structure_stats(structs[sid], ch)
            x = p2 - p2_limit(structs[sid], common, rare)
            if x > wx: worst, wx = sid, x
        if worst is None: break
        t = max(agg[worst], key=lambda t: agg[worst][t] * ch(t))
        imp[t] = round(value(t) * step, 3)
    return imp

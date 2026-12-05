"""Rythme sur les structures « riches » (E >= 0.15 Jalon par structure vidée) pour un réglage donné.
Usage : riches.py data.json R gamma pmax common rare [sortie_imposees.json]"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import analyse
d = json.load(open(sys.argv[1])); pts, structs = d['points'], d['structures']
R = pts[sys.argv[2]] if sys.argv[2] in pts else float(sys.argv[2])
g, pm, common, rare = map(float, sys.argv[3:7])
base = {"minecraft:chests/buried_treasure": 0.5, "mos:treasure/buried_treasure_1": 0.5}
imp = analyse.auto_impose(structs, pts, R, pm, g, base, common=common, rare=rare)
value = analyse.make_value(pts, imp, R); ch = lambda t: pm * value(t) ** g
res = analyse.per_structure(structs, ch); B = analyse.baskets(structs)
out = []
for bk, w in B.items():
    W = sum(w.values()); rich = {s: x for s, x in w.items() if res[s][0] >= 0.15}
    m, mr = analyse.basket_mean(res, w), analyse.basket_mean(res, rich)
    out.append(f'{bk}: tout 8 en {8/m:.0f}, riches {100*sum(rich.values())/W:.0f} % des rencontres, 8 en {8/mr:.1f}')
print(f'R={R:.1f} γ={g} Pmax={pm} P2≤{common}/{rare}: {len(imp)} imposées | ' + ' | '.join(out))
if len(sys.argv) > 7: json.dump(imp, open(sys.argv[7], 'w'), indent=1, sort_keys=True)

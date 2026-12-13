"""Imposed Values, pace and Rich Structures (E >= 0.15 Waypoint per emptied structure) for given settings.
Usage: rich_structures.py data.json reference_table gamma pmax common rare [imposed_output.json]"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import analysis
from calibration import STRONGHOLD, structure_stats

# Starting Imposed Values, shipped by the Stronghold Map itself.
BASE = {"minecraft:chests/buried_treasure": 0.5}
# Rich Structure: expected Waypoints per emptied structure at least equal to this threshold.
THRESHOLD = 0.15
# Cost of a Rich Structure search in Adventurer's Compass (`perStructureXpLevels`).
LEVELS = 10


def _chance(points, imposed, reference, gamma, pmax):
    """Waypoint chance per chest of each table: Pmax × value^γ, value measured against `reference`."""
    value = analysis.make_value(points, imposed, points[reference])
    return lambda table: pmax * value(table) ** gamma


def rich_structures(data, imposed, reference, gamma, pmax):
    """{structure: LEVELS} for each Rich Structure, every dimension (strongholds and features excluded)."""
    chance = _chance(data['points'], imposed, reference, gamma, pmax)
    return {sid: LEVELS for sid, st in sorted(data['structures'].items())
            if not STRONGHOLD.search(sid) and not sid.startswith('feature:')
            and structure_stats(st, chance)[0] >= THRESHOLD}


def impose(data, reference, gamma, pmax, common, rare):
    """Imposed Values ({table: value}) keeping P(≥ 2 Waypoints) under the limit everywhere,
    and a summary of the pace per basket."""
    points, structs = data['points'], data['structures']
    imposed = analysis.auto_impose(structs, points, points[reference], pmax, gamma, BASE,
                                   common=common, rare=rare)
    stats = analysis.per_structure(structs, _chance(points, imposed, reference, gamma, pmax))
    lines = []
    for basket, weights in analysis.baskets(structs).items():
        total = sum(weights.values())
        if not total: continue
        rich = {s: x for s, x in weights.items() if stats[s][0] >= THRESHOLD}
        mean = analysis.basket_mean(stats, weights)
        if not rich:
            all_ = f'all 8 in {8/mean:.0f}' if mean else 'no Waypoint'
            lines.append(f'{basket}: {all_}, no Rich Structure')
            continue
        rich_mean = analysis.basket_mean(stats, rich)
        lines.append(f'{basket}: all 8 in {8/mean:.0f}, rich {100*sum(rich.values())/total:.0f} % '
                     f'of encounters, 8 in {8/rich_mean:.1f}')
    summary = (f'R={points[reference]:.1f} γ={gamma} Pmax={pmax} P2≤{common}/{rare}: '
               f'{len(imposed)} imposed | ' + ' | '.join(lines))
    return imposed, summary


if __name__ == '__main__':
    data = json.load(open(sys.argv[1]))
    gamma, pmax, common, rare = map(float, sys.argv[3:7])
    imposed, summary = impose(data, sys.argv[2], gamma, pmax, common, rare)
    print(summary)
    if len(sys.argv) > 7: json.dump(imposed, open(sys.argv[7], 'w'), indent=1, sort_keys=True)

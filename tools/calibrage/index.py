"""Index des données (loot tables, pools, gabarits, structures) dans les archives téléchargées."""
import glob, os, json

def data_roots(dl):
    roots = []
    for p in glob.glob(os.path.join(dl, '*', '**', 'data'), recursive=True):
        if os.path.isdir(p) and '/neoforge/' not in p and '/forge/' not in p:
            # ne garder que les dossiers data/ qui contiennent des namespaces
            if any(os.path.isdir(os.path.join(p, n)) for n in os.listdir(p)):
                roots.append(p)
    return roots

def build(dl):
    idx = {'loot_table': {}, 'template_pool': {}, 'structure_nbt': {}, 'structure': {}, 'spawn_counts': {}}
    for root in data_roots(dl):
        for ns in os.listdir(root):
            base = os.path.join(root, ns)
            if not os.path.isdir(base): continue
            for kind, sub, ext in [('loot_table', 'loot_table', '.json'),
                                   ('template_pool', 'worldgen/template_pool', '.json'),
                                   ('structure_nbt', 'structure', '.nbt'),
                                   ('structure', 'worldgen/structure', '.json'),
                                   ('spawn_counts', 'msl_pieces_spawn_counts', '.json'),
                                   ('spawn_counts', 'rs_pieces_spawn_counts', '.json')]:
                d = os.path.join(base, sub)
                if not os.path.isdir(d): continue
                for f in glob.glob(os.path.join(d, '**', '*' + ext), recursive=True):
                    rel = os.path.relpath(f, d)[:-len(ext)].replace(os.sep, '/')
                    idx[kind].setdefault(f'{ns}:{rel}', f)
    return idx

exec(open('r573_alpha.py').read().split('\ndesigns = {')[0])
import itertools
designs = {'E (u,v,v) u<v': lambda u, v: [(min(u,v), max(u,v), max(u,v))], 'F (u,v,u) u<v': lambda u, v: [(min(u,v), max(u,v), min(u,v))]}
graphs = {'K2': (2, [(0, 1)]), 'P3': (3, [(0, 1), (1, 2)]), 'K3': (3, [(0, 1), (1, 2), (0, 2)]), 'C4': (4, [(0, 1), (1, 2), (2, 3), (3, 0)]), 'star3': (4, [(0, 1), (0, 2), (0, 3)]), 'C5': (5, [(i, (i + 1) % 5) for i in range(5)])}
for dname, f in designs.items():
    out = []
    for gname, (n, E) in graphs.items():
        cells = sorted(set([(v, v, v) for v in range(n)] + [c for (u, v) in E for c in f(u, v)]))
        q = 0
        for r in range(1, n + 1):
            if subrank_ge([n, n, n], cells, r): q = r
            else: break
        out.append(f'{gname}: a={alpha(n, E)} Q={q}')
    print(dname, ' | '.join(out), flush=True)

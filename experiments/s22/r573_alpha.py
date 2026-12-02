"""Round 573: candidate families T_H = diag + edge cells (indices = vertices of H), Q >= alpha(H) (restriction to an independent set).
Exact F_2 subrank by SAT; compare with alpha, nu, VC, n."""
import itertools, sys
exec(open('r572_subrank.py').read().split('\ntests = {')[0])
def alpha(n, E):
    for k in range(n, 0, -1):
        for S in itertools.combinations(range(n), k):
            if all(not (u in S and v in S) for u, v in E): return k
designs = {
 'A (u,v,v)+(v,u,u)': lambda u, v: [(u, v, v), (v, u, u)],
 'B (u,v,u)+(v,u,v)': lambda u, v: [(u, v, u), (v, u, v)],
 'C (u,u,v)+(v,v,u)': lambda u, v: [(u, u, v), (v, v, u)],
 'D all six mixed': lambda u, v: [(u, v, v), (v, u, u), (u, v, u), (v, u, v), (u, u, v), (v, v, u)],
}
graphs = {'K2': (2, [(0, 1)]), 'P3': (3, [(0, 1), (1, 2)]), 'K3': (3, [(0, 1), (1, 2), (0, 2)]), 'C4': (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
          'star3': (4, [(0, 1), (0, 2), (0, 3)]), 'K4': (4, [(a, b) for a, b in itertools.combinations(range(4), 2)]), 'C5': (5, [(i, (i + 1) % 5) for i in range(5)])}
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

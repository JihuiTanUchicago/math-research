# Round 724: faster encoder of the r722_sat.py zero-pattern conditions (same constraints; plain integer
# variables, pairwise exactly-one / at-most-one clauses). Verified against r722_sat on d <= 5 data before use.
import itertools
from pysat.solvers import Minisat22
def sat_full_pattern_fast(H, off=()):
    d = 1 + max(x[0] for x in H)
    G = [[] for _ in range(d)]
    for x in H: G[x[0]].append(x)
    nb = 1 + max(x[1] for x in H); ncv = 1 + max(x[2] for x in H)
    cnt = [0]
    def new():
        cnt[0] += 1; return cnt[0]
    ZB = [[new() for i in range(d)] for v in range(nb)]
    ZC = [[new() for i in range(d)] for u in range(ncv)]
    cl = []
    T = {}
    def term(x, j, k):
        key = (x, j, k)
        if key not in T:
            t = new(); b, c = ZB[x[1]][j], ZC[x[2]][k]
            cl.extend([[-t, b], [-t, c], [t, -b, -c]]); T[key] = t
        return T[key]
    opts = [(frozenset(s), '') for s in itertools.combinations(range(d), 2)] + [(frozenset([i]), f) for i in range(d) for f in 'bc']
    CASE = [[new() for o in opts] for p in range(d)]
    for p in range(d):
        g = G[p]; cv = CASE[p]
        cl.append(list(cv)); cl.extend([[-a, -b] for a, b in itertools.combinations(cv, 2)])
        for (S, f), c in zip(opts, cv):
            for x in g:
                for i in range(d):
                    if i in S: continue
                    if 'zero' in off: continue
                    if len(S) == 2 or f == 'b': cl.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cl.append([-c, -ZC[x[2]][i]])
            if 'diag' not in off:
                for i in S: cl.append([-c] + [term(x, i, i) for x in g])
            for j in range(d):
                if j in S or 'outdiag' in off: continue
                if len(g) == 2: cl.extend([[-c, -term(g[0], j, j), term(g[1], j, j)], [-c, term(g[0], j, j), -term(g[1], j, j)]])
                else: cl.append([-c, -term(g[0], j, j)])
            if len(S) == 2 and 'rank2' not in off:
                i, j = sorted(S)
                for x in g:
                    cl.append([-c, ZB[x[1]][i], ZB[x[1]][j]]); cl.append([-c, ZC[x[2]][i], ZC[x[2]][j]])
                if len(g) == 2:
                    for l in (i, j):
                        cl.append([-c, ZB[g[0][1]][l], ZB[g[1][1]][l]]); cl.append([-c, ZC[g[0][2]][l], ZC[g[1][2]][l]])
        for j, k in itertools.permutations(range(d), 2):
            if 'offdiag' in off: continue
            if len(g) == 2: cl.extend([[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]])
            else: cl.append([-term(g[0], j, k)])
    PI = [[new() for i in range(d)] for p in range(d)]
    for p in range(d):
        cl.append(list(PI[p])); cl.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
    for i in range(d): cl.extend([[-PI[p][i], -PI[q][i]] for p, q in itertools.combinations(range(d), 2)])
    for p in range(d):
        for i in range(d):
            if 'sdr' not in off: cl.append([-PI[p][i]] + [CASE[p][k] for k, o in enumerate(opts) if i in o[0]])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()

if __name__ == '__main__':
    import ast
    from collections import Counter
    fams = ['zero', 'diag', 'outdiag', 'rank2', 'offdiag', 'sdr']
    for src in ('r694_d3.txt', 'r705_d4.txt'):
        L = [ast.literal_eval(l) for l in open(src).read().splitlines() if l.startswith('[')]
        st = Counter()
        for H in L:
            needed = tuple(f for f in fams if sat_full_pattern_fast(H, off=(f,)))
            st[needed] += 1
        print(src, 'families whose removal makes the pattern feasible (i.e. needed):', dict(st))

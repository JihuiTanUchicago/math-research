# Round 725: reduced system (C712) model access, from r724_fam.py
# Round 724: faster encoder of the r722_sat.py zero-pattern conditions (same constraints; plain integer
# variables, pairwise exactly-one / at-most-one clauses). Verified against r722_sat on d <= 5 data before use.
import itertools
from pysat.solvers import Minisat22
def enum_models(H, fix=None, force=None, need_r2=False, maxr2=None, zassign=None, want_z=True, cap=1000):
    off = ('rank2', 'outdiag')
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
    # fix: dict p -> case index to fix; force: (p, set of allowed case indices); need_r2: some group rank 2
    if fix:
        for p, k in fix.items(): cl.append([CASE[p][k]])
    if force:
        p, allowed = force; cl.append([CASE[p][k] for k in allowed])
    if need_r2:
        cl.append([CASE[p][k] for p in range(d) for k, o in enumerate(opts) if len(o[0]) == 2])
    if zassign:
        for (k, v, i), val in zassign.items():
            var = ZB[v][i] if k == 'b' else ZC[v][i]
            cl.append([var] if val else [-var])
    if maxr2 is not None:
        from pysat.card import CardEnc
        lits = [CASE[p][k] for p in range(d) for k, o in enumerate(opts) if len(o[0]) == 2]
        enc = CardEnc.atmost(lits=lits, bound=maxr2, top_id=cnt[0]); cl.extend(enc.clauses)
    proj = [v for row in CASE for v in row] + [v for row in PI for v in row] + [v for row in ZB for v in row] + [v for row in ZC for v in row]
    with Minisat22(bootstrap_with=cl) as S:
        cntm = 0
        while cntm < cap and S.solve():
            m = set(l for l in S.get_model() if l > 0)
            cs = [next(k for k in range(len(opts)) if CASE[p][k] in m) for p in range(d)]
            z = {}
            for v in range(nb):
                for i in range(d): z[('b', v, i)] = ZB[v][i] in m
            for u in range(ncv):
                for i in range(d): z[('c', u, i)] = ZC[u][i] in m
            sdr = [next(i for i in range(d) if PI[p][i] in m) for p in range(d)]
            yield cs, opts, z, sdr
            cntm += 1
            S.add_clause([-v if v in m else v for v in proj])

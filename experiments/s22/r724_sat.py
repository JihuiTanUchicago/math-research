# Round 724: faster encoder of the r722_sat.py zero-pattern conditions (same constraints; plain integer
# variables, pairwise exactly-one / at-most-one clauses). Verified against r722_sat on d <= 5 data before use.
import itertools
from pysat.solvers import Minisat22
def sat_full_pattern_fast(H):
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
                    if len(S) == 2 or f == 'b': cl.append([-c, -ZB[x[1]][i]])
                    if len(S) == 2 or f == 'c': cl.append([-c, -ZC[x[2]][i]])
            for i in S: cl.append([-c] + [term(x, i, i) for x in g])
            for j in range(d):
                if j in S: continue
                if len(g) == 2: cl.extend([[-c, -term(g[0], j, j), term(g[1], j, j)], [-c, term(g[0], j, j), -term(g[1], j, j)]])
                else: cl.append([-c, -term(g[0], j, j)])
            if len(S) == 2:
                i, j = sorted(S)
                for x in g:
                    cl.append([-c, ZB[x[1]][i], ZB[x[1]][j]]); cl.append([-c, ZC[x[2]][i], ZC[x[2]][j]])
                if len(g) == 2:
                    for l in (i, j):
                        cl.append([-c, ZB[g[0][1]][l], ZB[g[1][1]][l]]); cl.append([-c, ZC[g[0][2]][l], ZC[g[1][2]][l]])
        for j, k in itertools.permutations(range(d), 2):
            if len(g) == 2: cl.extend([[-term(g[0], j, k), term(g[1], j, k)], [term(g[0], j, k), -term(g[1], j, k)]])
            else: cl.append([-term(g[0], j, k)])
    PI = [[new() for i in range(d)] for p in range(d)]
    for p in range(d):
        cl.append(list(PI[p])); cl.extend([[-a, -b] for a, b in itertools.combinations(PI[p], 2)])
    for i in range(d): cl.extend([[-PI[p][i], -PI[q][i]] for p, q in itertools.combinations(range(d), 2)])
    for p in range(d):
        for i in range(d):
            cl.append([-PI[p][i]] + [CASE[p][k] for k, o in enumerate(opts) if i in o[0]])
    with Minisat22(bootstrap_with=cl) as S: return S.solve()
if __name__ == '__main__':
    import ast, random, time
    from r722_sat import sat_full_pattern
    for src in ('r694_d3.txt', 'r705_d4.txt'):
        L = [ast.literal_eval(l) for l in open(src).read().splitlines() if l.startswith('[')]
        print(src, 'UNSAT all (fast):', not any(sat_full_pattern_fast(H) for H in L))
    import r722_chunk as R5
    rng = random.Random(7); agree = 0; tot = 0; t1 = t2 = 0
    for _ in range(4000):
        mb, mc = rng.choice(R5.Ms), rng.choice(R5.Ms)
        if mb & mc: continue
        lb, lc = R5.labels(mb), R5.labels(mc); H = [(x // 2, lb[x], lc[x]) for x in range(10)]
        if not R5.connected(H): continue
        a = time.time(); r1 = sat_full_pattern(H); t1 += time.time() - a
        a = time.time(); r2 = sat_full_pattern_fast(H); t2 += time.time() - a
        tot += 1; agree += r1 == r2
    print('d=5 random connected supports', tot, 'agree', agree, 'time old %.1f new %.1f' % (t1, t2))

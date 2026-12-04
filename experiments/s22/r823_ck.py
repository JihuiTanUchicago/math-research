# Round 823: for a structured decomposition of an R136 instance into q slice parts (r822_cond.py), compute by ILP the
# largest number of parts that can be KEPT so that every leg part of the kept parts has a perfect induced matching
# (one chosen cell per kept part; chosen cells of a leg pairwise without shared values; no unchosen cell of a kept part
# surrounded, within its leg part, by chosen cells). C_k holds iff q - max_kept > k. Validated against r822_cond.py
# on the 1- and 2-clause instances, then sampled on the unsatisfiable 8-clause instance (need max_kept <= t - 1).
import itertools, random, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from r644_sat import build, support
from r822_cond import decompositions
def max_kept(parts, cells):
    cid = {}
    for pi, (f, ids) in enumerate(parts):
        for c in ids: cid[c] = (pi, f)
    n = len(cells); A = []; hi = []
    def row(idx, h):
        r = np.zeros(n); r[idx] = 1; A.append(r); hi.append(h)
    for pi, (f, ids) in enumerate(parts): row(ids, 1)
    for leg in range(3):
        L = [c for c in range(n) if cid[c][1] == leg]
        byval = {}
        for c in L:
            for g in range(3): byval.setdefault((g, cells[c][g]), []).append(c)
        for key, cs in byval.items():
            if len(cs) == 2: row(cs, 1)
        for y in L:
            pi, _ = cid[y]; mate = [c for c in parts[pi][1] if c != y]
            if not mate: continue
            nb = [next((c for c in byval[(g, cells[y][g])] if c != y), None) for g in range(3)]
            if all(x is not None for x in nb) and mate[0] in nb and len(set(nb)) == 3: row(nb, 2)
    res = milp(c=-np.ones(n), constraints=LinearConstraint(np.array(A), -np.inf, hi), integrality=np.ones(n), bounds=Bounds(0, 1))
    return round(-res.fun)
if __name__ == '__main__':
    for name, nv, cl, smp in [('1 clause', 3, [(1, 2, 3)], None), ('2 clauses', 3, [(1, 2, 3), (-1, -2, -3)], None),
                              ('unsat 8', 3, [tuple(s * (i + 1) for s, i in zip(sg, range(3))) for sg in itertools.product([1, -1], repeat=3)], int(sys.argv[1]))]:
        V, E = build(nv, cl); cells = support(V, E); t0 = time.time()
        allp = list(decompositions(V, cells))
        if smp and len(allp) > smp: allp = random.Random(823).sample(allp, smp)
        vals = [len(parts) - max_kept(parts, cells) for _, parts in allp]
        q = len(allp[0][1])
        print(name, 'q', q, 'decompositions', len(allp), 'max over decompositions of min removal', max(vals),
              'distribution', sorted(set(vals)), round(time.time() - t0), 's', flush=True)

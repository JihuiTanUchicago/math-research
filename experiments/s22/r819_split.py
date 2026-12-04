# Round 819: test the combinatorial side of a leg-split bound. For an assignment of every cell to one of its three
# values (a slice), group the cells by the leg of their slice into parts P_1, P_2, P_3 and compute
# B = nu_ind(P_1) + nu_ind(P_2) + nu_ind(P_3) (nu_ind of each part as a support by itself). Always nu_ind(Z) <= B.
# Question: is min over assignments of B equal to nu_ind(Z) on R136 instances (satisfiable and unsatisfiable)?
# Local search (random restarts + single-cell moves).
import sys, random, itertools, time
from r814_ess import nu_ind
from r644_sat import build, support
def B(cells, assign):
    return sum(nu_ind([c for c, l in zip(cells, assign) if l == leg]) for leg in range(3))
def search(cells, iters, rng):
    best = None
    for rs in range(iters):
        a = [rng.randrange(3) for _ in cells]; cur = B(cells, a); improved = True
        while improved:
            improved = False
            for i in rng.sample(range(len(cells)), len(cells)):
                for l in range(3):
                    if l == a[i]: continue
                    old = a[i]; a[i] = l; v = B(cells, a)
                    if v < cur: cur = v; improved = True
                    else: a[i] = old
        if best is None or cur < best: best = cur
    return best
rng = random.Random(819)
insts = [('1 clause', 3, [(1, 2, 3)]), ('2 clauses', 3, [(1, 2, 3), (-1, -2, -3)]),
         ('unsat 8 clauses', 3, [tuple(s * (i + 1) for s, i in zip(signs, range(3))) for signs in itertools.product([1, -1], repeat=3)])]
for name, nv, cl in insts:
    V, E = build(nv, cl); cells = support(V, E); t0 = time.time()
    target = sum(2 * sum(1 for c in cl for l in c if abs(l) - 1 == x) for x in range(nv))
    nu = nu_ind(cells); b = search(cells, int(sys.argv[1]) if len(sys.argv) > 1 else 5, rng)
    print(name, 'cells', len(cells), 'target', target, 'nu_ind', nu, 'min leg-split bound found', b, round(time.time() - t0), 's', flush=True)

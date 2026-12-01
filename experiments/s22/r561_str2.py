"""Round 561: search for multilinear 4-forms over F2 with strength <= 2 but partition rank >= 3 (counterexample to the strength-2 case
of Question 6.1). SAT finds G1 H1 + G2 H2 (degrees degs) whose product sum is set-multilinear (all other monomials vanish) and agrees with
random prescribed values on a random set of multilinear cells; then prk of the resulting tensor is computed exactly."""
import itertools, random, sys, time
from collections import defaultdict
from pysat.solvers import Cadical153
from pysat.formula import IDPool
exec(open('r540_str.py').read().split('\nrng = random')[0])
S4 = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
def sample(n, degs, presc, rng):
    N = 4 * n; D = 4; pool = IDPool(); cl = []; contrib = defaultdict(list); G = {}; H = {}
    for i, e in enumerate(degs):
        for u in monos(N, e): G[(i, u)] = pool.id(('G', i, u))
        for v in monos(N, D - e): H[(i, v)] = pool.id(('H', i, v))
        for u in monos(N, e):
            for v in monos(N, D - e):
                p = pool.id(('p', i, u, v)); cl.extend([[-p, G[(i, u)]], [-p, H[(i, v)]], [p, -G[(i, u)], -H[(i, v)]]]); contrib[mul(u, v)].append(p)
    out = {}
    for m in monos(N, D):
        lits = contrib[m]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        out[m] = cur
        ml = sorted(v // n for v in m) == [0, 1, 2, 3]
        if not ml: cl.append([-cur])
        elif m in presc: cl.append([cur] if presc[m] else [-cur])
    s = Cadical153(bootstrap_with=cl)
    # random phases to diversify
    if not s.solve(assumptions=[]): s.delete(); return None
    model = set(l for l in s.get_model() if l > 0); s.delete()
    return {tuple(m[g] % n for g in range(4)) for m in out if out[m] in model and sorted(v // n for v in m) == [0, 1, 2, 3]}
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3]); t0 = time.time(); st = defaultdict(int); done = 0
cells = [tuple(sorted(g * n + c[g] for g in range(4))) for c in itertools.product(range(n), repeat=4)]
while done < trials and time.time() - t0 < 520:
    degs = rng.choice([(1, 1), (1, 2), (2, 2)])
    presc = {m: rng.random() < 0.5 for m in rng.sample(cells, rng.randint(4, len(cells) // 2))}
    T = sample(n, degs, presc, rng)
    if T is None or not T: continue
    p, ty = rank(T, 4, n, S4, 4); done += 1; st[(degs, p)] += 1
    if p is None or p > 2: print('COUNTEREXAMPLE?', degs, p, sorted(T), flush=True)
print(f'n={n}: {done} strength-<=2 multilinear forms found; (degs, prk) {sorted(st.items())} ({time.time()-t0:.0f}s)')

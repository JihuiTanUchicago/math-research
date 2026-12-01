import random, itertools, time, sys
from r487 import sat_decomp
rng = random.Random(5)
for n in [5, 6]:
    for tr in range(3):
        T = {frozenset(c) for c in itertools.combinations(range(n), 3) if rng.random() < 0.5}
        for t in [1, 2, 3]:
            t0 = time.time(); d = sat_decomp(T, n, t)
            print(n, tr, len(T), 't=%d' % t, 'SAT' if d else 'UNSAT', '%.1fs' % (time.time() - t0), flush=True)
            if d: break

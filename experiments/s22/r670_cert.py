# Round 670: sparse claw images C over F2: which have a simple cost-2 kill certificate, and does SAT still give
# Q(<r> - C) >= r - 2 when none exists?
import sys, time, itertools, numpy as np
from r670_claw import Qge_dense, rk1
names = ['a', 'b', 'g', 'b2', 'g2', 'd', 'e', 'z', 'h']
CELLS = [('a', 'b', 'g'), ('a', 'b2', 'g2'), ('d', 'b', 'e'), ('z', 'h', 'g')]
TRIPLES = [('a', 'b', 'g'), ('a', 'h', 'e'), ('d', 'b2', 'g'), ('z', 'b', 'g2')]
def supp(v): return set(np.nonzero(v)[0])
def certificate(V, r):
    for t in TRIPLES:
        s = [supp(V[x]) for x in t]
        if any(not x for x in s): return 'zero'
        if s[0] & s[1] or s[0] & s[2] or s[1] & s[2]: return 'pivot-pair'
    for D in itertools.combinations(range(r), 2):
        if all(any(supp(V[x]) <= set(D) for x in c) for c in CELLS): return 'drop2'
    return None
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); r = int(sys.argv[2]); T0 = float(sys.argv[3]); t0 = time.time()
    I = np.zeros((r, r, r), dtype=int)
    for i in range(r): I[i, i, i] = 1
    stats = {}; examples = []
    while time.time() - t0 < T0:
        V = {}
        for x in names:
            v = np.zeros(r, dtype=int); v[rng.choice(r, rng.integers(1, 3), replace=False)] = 1; V[x] = v
        c = certificate(V, r); stats[c] = stats.get(c, 0) + 1
        if c is None:
            C = sum(rk1(*[V[x] for x in cell]) for cell in CELLS) % 2
            ok = Qge_dense((I + C) % 2, r, r - 2); stats[('nocert', ok)] = stats.get(('nocert', ok), 0) + 1
            if len(examples) < 3: examples.append({x: list(V[x]) for x in names})
    print('r', r, stats); print('examples without certificate:', examples)

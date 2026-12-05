import sys
sys.path.insert(0, "/tmp/ref228")
import itertools, random
sys.argv_ = sys.argv
from check import tensor, generic, r963
def nu(E):
    best = 0
    for k in range(1, len(E) + 1):
        for S in itertools.combinations(E, k):
            vs = [x for e in S for x in e]
            if len(set(vs)) == len(vs): best = k; break
        else: break
    return best
rng = random.Random(int(sys.argv[1])); p = int(sys.argv[2]); N = int(sys.argv[3]); st = {}
for t in range(N):
    n = rng.randint(4, 5); col = {w: rng.randint(1, 3) for w in range(n)}
    E = [(u, w) for u, w in itertools.combinations(range(n), 2) if col[u] != col[w] and rng.random() < 0.5]
    if not E: continue
    dims, cells = tensor(col, E); m = nu(E)
    for q in (m, m + 1):
        if q > min(dims): continue
        r = (r963(p, q, col, E, True), r963(p, q, col, E, False), generic(p, q, dims, cells)[0])
        if len(set(r)) != 1: print('MISMATCH', col, E, q, r, flush=True)
        st[(q - m,) + r] = st.get((q - m,) + r, 0) + 1; print(t, q - m, r, flush=True)
print(p, st, flush=True)

# Round 666: does C642 (Q = nu_ind) / L* need tightness, or only linearity (two cells share at most one value)?
# Random non-tight value-degree-2 supports, filtered to be linear; F2 SAT.
import sys, random, time, itertools
from collections import Counter
import r663_claw as R
from r665_lstar import centre

def linear(H):
    return all(sum(x[f] == y[f] for f in range(3)) <= 1 for x, y in itertools.combinations(H, 2))

def tight_lp(H):
    # exact tightness test: injective labels with a+b+c = 0 exist iff (over Q) the solution space of the
    # equations avoids all hyperplanes l_f(v) = l_f(v'); test with a random point of the solution space.
    import numpy as np
    from scipy.linalg import null_space
    vals = [sorted({e[f] for e in H}) for f in range(3)]
    idx = {}; k = 0
    for f in range(3):
        for v in vals[f]: idx[(f, v)] = k; k += 1
    M = np.zeros((len(H), k))
    for i, e in enumerate(H):
        for f in range(3): M[i, idx[(f, e[f])]] = 1
    Nn = null_space(M)
    for t in range(5):
        x = Nn @ np.random.randn(Nn.shape[1])
        if all(abs(x[idx[(f, a)]] - x[idx[(f, b)]]) > 1e-7 for f in range(3) for a, b in itertools.combinations(vals[f], 2)): return True
    return False

if __name__ == '__main__':
    ONLY_NT = len(sys.argv) > 3
    rng = random.Random(int(sys.argv[1])); T = float(sys.argv[2]); t0 = time.time(); st = Counter()
    while time.time() - t0 < T:
        n = rng.randint(3, 6); m = rng.randint(5, min(9, 2 * n))
        H, N = R.gen(rng, n, m)
        if H is None or not linear(H): continue
        tg = tight_lp(H)
        if ONLY_NT and tg: st['skipped_tight'] += 1; continue
        vi = R.nuind(H); q = R.Q(H, vi)
        st[('tight' if tg else 'nontight', q == vi)] += 1
        C = [x for x in H if centre(H, x)]
        for z in C:
            if not any(y not in C for y in N[z]): continue
            br = [[x for x in H if x != y] if y not in C else [x for x in H if x not in (y, z)] for y in N[z]]
            st[('Lstar', 'tight' if tg else 'nontight', any(R.Qge(b, q) for b in br))] += 1
        print('case', H, 'tight', tg, 'Q', q, 'nu_ind', vi, flush=True)
    print('STATS', dict(st))

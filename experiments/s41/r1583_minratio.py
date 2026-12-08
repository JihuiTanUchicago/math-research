"""Round 1583: adversarial search for C1458.  For cubics on N <= 8 coordinates, compute exactly
  arank(T) = -log2 E_h 2^(-rank M_h)   and   arank^(q)(T) = -log2 sum_S q^|S|(1-q)^(N-|S|) 2^(-arank_S(T)),
and hill-climb (toggle monomials) to minimize the ratio arank^(q) / arank at q = 0.5, among cubics
with arank >= 1.  Compare with the diagonal value."""
import itertools, random, math, sys, time
sys.path.insert(0, '.')
from r1582_rates import EH
def fq(P, N, q, cache):
    key = (tuple(sorted(P)), q)
    if key in cache: return cache[key]
    tot = 0.0
    for Sm in range(1 << N):
        S = [v for v in range(N) if Sm >> v & 1]
        tot += q ** len(S) * (1 - q) ** (N - len(S)) * EH(P, N, S)
    full = EH(P, N, list(range(N)))
    r = (-math.log2(tot), -math.log2(full))
    cache[key] = r
    return r
rng = random.Random(1583)
t0 = time.time()
q = 0.5
for N in (6, 7):
    T = [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(range(N), 3)]
    best_ratio = 9; best = None; cache = {}
    for rep in range(3):
        P = set(m for m in T if rng.random() < 0.4)
        aq, ar = fq(list(P), N, q, cache)
        cur = aq / ar if ar >= 1 else 9
        for it in range(70 if N == 6 else 30):
            m = rng.choice(T); P2 = set(P) ^ {m}
            if not P2: continue
            aq2, ar2 = fq(list(P2), N, q, cache)
            if ar2 < 1: continue
            r2 = aq2 / ar2
            if r2 <= cur:
                P, cur = P2, r2
            if time.time() - t0 > 480: break
        if cur < best_ratio: best_ratio, best = cur, sorted(P)
        if time.time() - t0 > 480: break
    print('N=%d q=%.1f min ratio arank^(q)/arank found %.4f (|P| = %d); diagonal value %.4f; q^3 = %.3f' % (
        N, q, best_ratio, len(best), math.log2(1 / (1 - 21 / 32 * q ** 3)) / 1.5406, q ** 3))
    sys.stdout.flush()

"""Round 1586: BIASED-ARANK identity (R628).
For a cubic P (3-sets) on N coordinates, S q-random:
  E_S 2^(-arank_S(T)) = E_(x', y') [ prod_(v : (x'_v, y'_v) = (0,0)) (1 - theta 1[w_v != 0]) * prod_(v : (x'_v,y'_v) != (0,0)) 1[w_v = 0] ],
where (x'_v, y'_v) are iid with P((0,0)) = 1 - q + q/4 and each nonzero pair with probability q/4,
w_v = T(x', y', e_v) = sum over monomials {u, u1, v} of (x'_u y'_u1 + x'_u1 y'_u), and
theta = (q/4) / (1 - q + q/4)."""
import itertools, random, math, sys
sys.path.insert(0, '.')
from r1582_rates import EH
from r1561_private import slices
def par(x): return bin(x).count('1') & 1
rng = random.Random(1586)
bad = 0; n = 0
for _ in range(25):
    N = rng.randint(3, 6)
    P = [(1 << a) | (1 << b) | (1 << c) for a, b, c in itertools.combinations(range(N), 3) if rng.random() < 0.5]
    if not P: continue
    Ba = slices(P, N)
    for q in (0.3, 0.7):
        lhs = 0.0
        for Sm in range(1 << N):
            S = [v for v in range(N) if Sm >> v & 1]
            lhs += q ** len(S) * (1 - q) ** (N - len(S)) * EH(P, N, S)
        p00 = 1 - q + q / 4; theta = (q / 4) / p00
        rhs = 0.0
        for xs in range(1 << N):
            for ys in range(1 << N):
                w = 1.0; val = 1.0
                for v in range(N):
                    nz = (xs >> v & 1) or (ys >> v & 1)
                    w *= (q / 4) if nz else p00
                    # w_v = x'^T Q_v y'
                    wv = 0
                    for u in range(N):
                        if xs >> u & 1: wv ^= par(Ba[v][u] & ys)
                    if nz:
                        if wv: val = 0.0
                    else:
                        if wv: val *= (1 - theta)
                rhs += w * val
        n += 1
        if abs(lhs - rhs) > 1e-9: bad += 1; print('FAIL', N, q, lhs, rhs)
print('BIASED-ARANK identity: %d cases, failures %d' % (n, bad))

# Round 985: randomised FPT test for Q(T) >= k over F_2: sample random A, B (k x n), accept if some C with
# (A x B x C)T = <k> exists (linear algebra: v_ij = T(a_i, b_j, .), diagonal independent modulo off-diagonal span).
# Theory: if a witness (A*, B*, C*) exists, Pr[A in S_A(B*, C*)] >= 2^{-k^3} and Pr[B in S_B(A, C*)] >= 2^{-k^3}.
# Compare with the exact SAT decision (experiments/s25/review_r229/r229_q2.py, Q_at_least) on random tensors.
import sys, random, itertools, numpy as np
sys.path.insert(0, 'experiments/s25/review_r229')
from r229_q2 import Q_at_least
def rank2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]; rows = [x for x in rows if x]; r = 0
    while rows:
        p = max(rows); rows = [min(x, x ^ p) for x in rows if x != p]; rows = [x for x in rows if x]; r += 1
    return r
def accept(T, A, B, k):
    V = np.einsum('ia,jb,abc->ijc', A, B, T) % 2
    off = [V[i, j] for i in range(k) for j in range(k) if i != j]
    return rank2(off + [V[i, i] for i in range(k)]) - rank2(off) == k
def randomized(T, k, trials, rng):
    n1, n2, _ = T.shape
    for t in range(trials):
        A = rng.integers(0, 2, size=(k, n1)); B = rng.integers(0, 2, size=(k, n2))
        if accept(T, A, B, k): return True, t + 1
    return False, trials
rng = np.random.default_rng(1); prng = random.Random(1); stats = {}; mism = 0; maxt = 0
for it in range(int(sys.argv[1])):
    n = prng.choice([3, 4]); dens = prng.choice([0.2, 0.3, 0.5]); k = prng.choice([2, 3])
    cells = {c: 1 for c in itertools.product(range(n), repeat=3) if prng.random() < dens}
    if not cells: continue
    T = np.zeros((n, n, n), int)
    for c in cells: T[c] = 1
    ex = Q_at_least(cells, (n, n, n), k, 2, tl=20)
    if ex is None: continue
    rd, t = randomized(T, k, 3000, rng)
    stats[(k, ex, rd)] = stats.get((k, ex, rd), 0) + 1
    if ex and rd: maxt = max(maxt, t)
    if ex != rd: mism += 1
print('instances by (k, exact SAT, randomised):', stats, 'mismatches', mism, 'max trials needed', maxt)

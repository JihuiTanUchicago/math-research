"""Round 1503: perturbed version C1403: for a cubic C and any alternating Q, X_T(Q, C) = rank((Q + sum_{i in T} C_i) on T)/2
   dominates Bin(nu(C), s^3) for s in (0, 1/2]. Random tests, n = 7, 8, dense and sparse Q."""
import itertools, random, sys, io, contextlib
sys.path.insert(0, 'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1502_cubic import rank_rows, nu, binom_tail


def XTQ(mons, Q, n, T):
    M = [0] * n
    for (a, b) in Q:
        if T >> a & 1 and T >> b & 1:
            M[a] ^= 1 << b
            M[b] ^= 1 << a
    for (i, j, k) in mons:
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            if T >> a & 1 and T >> b & 1 and T >> c & 1:
                M[b] ^= 1 << c
                M[c] ^= 1 << b
    idx = [x for x in range(n) if T >> x & 1]
    return rank_rows([sum(1 << t for t, y in enumerate(idx) if M[x] >> y & 1) for x in idx], len(idx)) // 2


def margin(mons, Q, n, t, smax):
    H = {}
    for T in range(1 << n):
        key = (bin(T).count('1'), XTQ(mons, Q, n, T))
        H[key] = H.get(key, 0) + 1
    worst = 9.0
    for i in range(1, int(smax * 100) + 1):
        s = 0.01 * i
        P = [0.0] * (n + 2)
        for (sz, x), c in H.items():
            P[x] += c * s ** sz * (1 - s) ** (n - sz)
        tails = [sum(P[j:]) for j in range(n + 2)]
        for j in range(1, t + 1):
            b = binom_tail(t, s ** 3, j)
            if b > 0:
                worst = min(worst, tails[j] / b)
    return worst


random.seed(1503)
res = {0.5: [0, 0, 9.0], 1.0: [0, 0, 9.0]}
for trial in range(150):
    n = random.choice([7, 8])
    m = random.choice([2, 3, 4, 6, 8])
    mons = random.sample(list(itertools.combinations(range(n), 3)), m)
    allp = list(itertools.combinations(range(n), 2))
    Q = random.sample(allp, random.choice([1, 3, 6, 12, len(allp) // 2]))
    v = nu(mons)
    for smax in (0.5, 1.0):
        w = margin(mons, Q, n, v, smax)
        res[smax][0] += w >= 1 - 1e-9
        res[smax][1] += 1
        res[smax][2] = min(res[smax][2], w)
for smax in (0.5, 1.0):
    print("s <= %.1f: domination by Bin(nu(C), s^3) with quadratic perturbation holds in %d/%d; min ratio %.4f" % (smax, res[smax][0], res[smax][1], res[smax][2]))

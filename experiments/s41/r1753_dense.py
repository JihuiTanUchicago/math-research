"""Round 1753 (R793): adversarial test of C1518d (abs(Q2) <= D^2 M_adj, D the F2-degree of f) on dense low-degree polynomials.
Tables are built from ANF coefficient arrays by the Moebius butterfly; the F2-degree is read from the ANF; hat F by the Walsh transform.
Q2 = sum over edge pairs of hat F(pair) Pr[pair subset E(K)], M_adj = C(n-3,k-3)/C(n,k).
Usage: python3 r1753_dense.py n mode seed   mode in tests, climb"""
import sys
import itertools
import numpy as np
from math import comb

n = int(sys.argv[1]); mode = sys.argv[2]; seed = int(sys.argv[3])
rng = np.random.default_rng(seed)
edges = list(itertools.combinations(range(n), 2)); N = len(edges)
X = np.arange(1 << N, dtype=np.int64)
pc = np.zeros(1 << N, dtype=np.int64)
for i in range(N):
    pc += (X >> i) & 1
vm = np.zeros(1 << N, dtype=np.int64)
for i, (a, b) in enumerate(edges):
    sel = ((X >> i) & 1).astype(bool)
    vm[sel] |= (1 << a) | (1 << b)
vsize = np.array([bin(v).count("1") for v in range(1 << n)])[vm]
pair = pc == 2
pair_v = vsize[pair]


def moebius(t):
    t = t.copy(); h = 1
    while h < len(t):
        t = t.reshape(-1, 2, h); t[:, 1, :] ^= t[:, 0, :]; t = t.reshape(-1); h *= 2
    return t


def wht(a):
    a = a.copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]], axis=1).reshape(-1); h *= 2
    return a


def analyse_table(f, k):
    anf = moebius(f.astype(np.int64) & 1)
    D = int(pc[anf.astype(bool)].max()) if anf.any() else 0
    hat = wht((1 - 2 * (f & 1)).astype(np.float64)) / (1 << N)
    P = {u: comb(n - u, k - u) / comb(n, k) if u <= k else 0.0 for u in range(n + 1)}
    pr = np.where(pair_v == 3, P[3], P[4])
    Q2 = float((hat[pair] * pr).sum())
    madj = P[3]
    return Q2, D, (abs(Q2) / (max(D, 1) ** 2 * madj))


def table_from_anf(anf):
    return moebius(anf)


def rand_anf(D, p):
    anf = np.zeros(1 << N, dtype=np.int64)
    mask = (pc <= D) & (pc >= 1)
    anf[mask] = (rng.random(mask.sum()) < p).astype(np.int64)
    return anf


def report(name, f, k):
    Q2, D, r = analyse_table(f, k)
    print("%-48s k=%d D=%2d Q2 %+.5f ratio abs(Q2)/(D^2 Madj) %.4f" % (name, k, D, Q2, r))
    return r


if mode == "tests":
    tri = np.zeros(1 << N, dtype=np.int64)
    for a, b, c in itertools.combinations(range(n), 3):
        i1, i2, i3 = edges.index((a, b)), edges.index((a, c)), edges.index((b, c))
        tri += ((X >> i1) & (X >> i2) & (X >> i3)) & 1
    star = np.zeros(1 << N, dtype=np.int64)
    for j in range(1, n):
        star += (X >> edges.index((0, j))) & 1
    for k in (3, 4):
        worst = 0.0
        for D in (2, 3):
            for p in (0.5, 0.2, 0.05):
                rs = [report("random ANF D<=%d p=%.2f #%d" % (D, p, t), table_from_anf(rand_anf(D, p)), k) for t in range(8 if n == 6 else 3)]
                worst = max(worst, max(rs))
        # symmetric in the edge count: sum of elementary symmetric e_j, j <= 3: e_j(x) = C(|x|, j) mod 2
        for c in itertools.product((0, 1), repeat=4):
            if not any(c):
                continue
            f = np.zeros(1 << N, dtype=np.int64)
            for j in range(4):
                if c[j]:
                    f ^= np.array([comb(m, j) & 1 for m in range(N + 1)])[pc]
            worst = max(worst, report("symmetric e-coefficients %s" % (c,), f, k))
        for w in (1, 2, 3, 4, 6):
            for off in range(0, 2 * w, max(1, w // 2)):
                worst = max(worst, report("square wave edge count w=%d off=%d" % (w, off), (((pc + off) // w) & 1), k))
                worst = max(worst, report("square wave star count w=%d off=%d" % (w, off), (((star + off) // w) & 1), k))
                worst = max(worst, report("square wave triangle count w=%d off=%d" % (w, off), (((tri + off) // w) & 1), k))
        for th in range(1, N):
            worst = max(worst, report("threshold edge count >= %d" % th, (pc >= th).astype(np.int64), k))
        print("WORST ratio k=%d: %.4f" % (k, worst))
elif mode == "climb":
    k = int(sys.argv[4]); D = int(sys.argv[5]); runs = int(sys.argv[6]); steps = int(sys.argv[7])
    idxs = np.where((pc <= D) & (pc >= 1))[0]
    best_all = 0
    for run in range(runs):
        anf = rand_anf(D, [0.5, 0.1, 0.02][run % 3])
        Q2, Dd, cur = analyse_table(table_from_anf(anf), k)
        for s in range(steps):
            j = int(rng.choice(idxs)); anf[j] ^= 1
            Q2n, Dn, r = analyse_table(table_from_anf(anf), k)
            if r >= cur:
                cur = r; Q2 = Q2n; Dd = Dn
            else:
                anf[j] ^= 1
        print("run %d: best ratio %.4f (Q2 %+.5f, D %d, monomials %d)" % (run, cur, Q2, Dd, int(anf.sum())))
        best_all = max(best_all, cur)
    print("BEST over runs: %.4f" % best_all)

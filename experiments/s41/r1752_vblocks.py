"""Round 1752 (R792): vertex-block decomposition of the planted difference for sparse polynomials (item 117 (d): C1518c, C1514).
F = (-1)^f, f an F2 polynomial in the C(n,2) edge variables given by a list of monomials (edge bitmasks).
Planted difference Delta = E_K F(E(K)) - hat F(empty) = sum_{S nonempty} hat F(S) Pr[S subset E(K)] = sum_{U} Psi(U) Pr[U subset K],
Psi(U) = sum over edge sets S with vertex set V(S) = U of hat F(S).
Reported: first order Q1 = sum_e hat F(e) rho (rho = Pr[e in E(K)]), second order Q2 = sum over edge pairs hat F(pair) Pr[pair subset E(K)],
vertex tail T3 = sum over abs(U) >= 3 of abs(Psi(U)) Pr[U subset K], F2-degree D2 (max monomial size), real degree Dr of F (max abs(S) with hat F(S) != 0),
ratios Q2 / (D2^2 M_adj), Q2 / (Dr^2 M_adj), T3 / (D2 rho), with M_adj = C(n-3,k-3)/C(n,k).
Usage: python3 r1752_vblocks.py n mode [seed]   mode in families, climb"""
import sys
import itertools
import numpy as np
from math import comb

n = int(sys.argv[1]); mode = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1752
rng = np.random.default_rng(seed)
edges = list(itertools.combinations(range(n), 2)); N = len(edges)
eid = {e: i for i, e in enumerate(edges)}
X = np.arange(1 << N, dtype=np.int64)
# vertex mask of every edge set
vm = np.zeros(1 << N, dtype=np.int64)
for i, (a, b) in enumerate(edges):
    sel = ((X >> i) & 1).astype(bool)
    vm[sel] |= (1 << a) | (1 << b)
vsize = np.array([bin(v).count("1") for v in range(1 << n)])[vm]
esize = np.zeros(1 << N, dtype=np.int64)
for i in range(N):
    esize += (X >> i) & 1


def wht(a):
    a = a.copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]], axis=1).reshape(-1)
        h *= 2
    return a


def analyse(monos, k):
    f = np.zeros(1 << N, dtype=np.int64)
    for m in monos:
        f ^= ((X & m) == m).astype(np.int64)
    F = 1 - 2 * f
    hat = wht(F.astype(np.float64)) / (1 << N)
    P = np.array([comb(n - u, k - u) / comb(n, k) if u <= k else 0.0 for u in range(n + 1)])
    pr = P[vsize]
    nz = np.abs(hat) > 1e-12
    Dr = int(esize[nz].max()) if nz.any() else 0
    D2 = max(bin(m).count("1") for m in monos) if monos else 0
    rho = P[2]; madj = P[3]
    Q1 = hat[esize == 1].sum() * rho
    Q2 = (hat[esize == 2] * pr[esize == 2]).sum()
    psi = np.bincount(vm, weights=hat, minlength=1 << n)
    usz = np.array([bin(v).count("1") for v in range(1 << n)])
    T3 = (np.abs(psi[usz >= 3]) * P[usz[usz >= 3]]).sum()
    delta = (psi[1:] * P[usz[1:]]).sum()
    delta2 = (hat[1:] * pr[1:]).sum()
    return dict(Q1=Q1, Q2=Q2, T3=T3, D2=D2, Dr=Dr, delta=delta, err=abs(delta - delta2), rho=rho, madj=madj)


def mono(es):
    m = 0
    for e in es:
        m |= 1 << eid[tuple(sorted(e))]
    return m


def fmt(name, r):
    D2 = max(r["D2"], 1); Dr = max(r["Dr"], 1)
    return "%-38s D2 %d Dr %2d  Q1 %+.4f  Q2 %+.5f  Q2/(D2^2 Madj) %+.3f  Q2/(Dr^2 Madj) %+.4f  T3 %.5f  T3/(D2 rho) %.3f  err %.1e" % (
        name, r["D2"], r["Dr"], r["Q1"], r["Q2"], r["Q2"] / (D2 * D2 * r["madj"]), r["Q2"] / (Dr * Dr * r["madj"]), r["T3"], r["T3"] / (D2 * r["rho"]), r["err"])


def random_monos(M, D):
    out = []
    for _ in range(M):
        s = int(rng.integers(1, D + 1))
        idx = rng.choice(N, size=s, replace=False)
        m = 0
        for i in idx:
            m |= 1 << int(i)
        out.append(m)
    return out


if mode == "families":
    for k in (3, 4):
        print("n = %d, k = %d" % (n, k))
        fams = []
        fams.append(("single edge", [mono([(0, 1)])]))
        fams.append(("star 2 (path) monomial", [mono([(0, 1), (0, 2)])]))
        fams.append(("star 3 monomial", [mono([(0, 1), (0, 2), (0, 3)])]))
        fams.append(("matching 2 monomial", [mono([(0, 1), (2, 3)])]))
        fams.append(("triangle monomial", [mono([(0, 1), (1, 2), (0, 2)])]))
        fams.append(("sum of star edges (linear, 4)", [mono([(0, j)]) for j in range(1, 5)]))
        fams.append(("sum of all path monomials at 0", [mono([(0, a), (0, b)]) for a, b in itertools.combinations(range(1, n), 2)]))
        fams.append(("sum of all triangles", [mono([(a, b), (b, c), (a, c)]) for a, b, c in itertools.combinations(range(n), 3)]))
        fams.append(("sum of all 2-matchings on 0..3", [mono([(0, 1), (2, 3)]), mono([(0, 2), (1, 3)]), mono([(0, 3), (1, 2)])]))
        fams.append(("sum of all edges (parity)", [mono([e]) for e in edges]))
        fams.append(("sum of all paths of length 2", [mono([(a, b), (a, c)]) for a in range(n) for b, c in itertools.combinations([v for v in range(n) if v != a], 2)]))
        for name, ms in fams:
            print(fmt(name, analyse(ms, k)))
        best = {}
        for M in (1, 2, 3, 4, 6):
            for D in (2, 3):
                vals = []
                for t in range(20):
                    r = analyse(random_monos(M, D), k)
                    vals.append((abs(r["Q2"]) / (max(r["D2"], 1) ** 2 * r["madj"]), abs(r["Q2"]) / (max(r["Dr"], 1) ** 2 * r["madj"]), r["T3"] / (max(r["D2"], 1) * r["rho"])))
                v = np.array(vals)
                print("random sparse M=%d D<=%d (20): max abs Q2/(D2^2 Madj) %.3f, max abs Q2/(Dr^2 Madj) %.4f, max T3/(D2 rho) %.3f" % (M, D, v[:, 0].max(), v[:, 1].max(), v[:, 2].max()))
elif mode == "climb":
    k = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    Mmax = 6; Dmax = 3
    def score(ms):
        r = analyse(ms, k)
        return abs(r["Q2"]) / (max(r["D2"], 1) ** 2 * r["madj"]), r
    overall = (0, None, None)
    for run in range(int(sys.argv[5]) if len(sys.argv) > 5 else 6):
        ms = random_monos(int(rng.integers(1, Mmax + 1)), Dmax)
        cur, r = score(ms)
        for step in range(150):
            new = list(ms)
            op = rng.integers(0, 3)
            if op == 0 and len(new) < Mmax:
                new.append(random_monos(1, Dmax)[0])
            elif op == 1 and len(new) > 1:
                new.pop(int(rng.integers(0, len(new))))
            else:
                j = int(rng.integers(0, len(new))); new[j] ^= 1 << int(rng.integers(0, N))
                if new[j] == 0 or bin(new[j]).count("1") > Dmax:
                    continue
            s, rr = score(new)
            if s >= cur:
                ms, cur, r = new, s, rr
        print("run %d: best abs Q2/(D2^2 Madj) %.4f with %d monomials; %s" % (run, cur, len(ms), fmt("climb", r)))
        if cur > overall[0]:
            overall = (cur, ms, r)
    ms = overall[1]
    desc = [[edges[i] for i in range(N) if (m >> i) & 1] for m in ms]
    print("overall best %.4f; monomials: %s" % (overall[0], desc))

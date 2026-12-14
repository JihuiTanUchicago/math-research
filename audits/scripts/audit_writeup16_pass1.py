#!/usr/bin/env python3
"""Second AI audit, run 217 (second unit): write-up Section 16 (WRITEUP_LOWDEG_PLANTED_CLAUDE.md).
New code, standard library only.
U1  MULTIPARTITE-FLAT (16.2, R647): for the s-clique parity on s parts of size m (inner edges fixed at random),
    the coefficient of z_e z_f (e = p1 p3, f = p2 p4) of D_h1 ... D_h(D-2) P, computed by finite differences,
    equals the sum over apex tuples of det_F2 [h_j(e_i)] over the D - 2 other edges of the transversal.
U2  Top degree only on transversals: free edges of an s-set = C(s,2) - sum C(n_i,2).
U3  Laplace identity and NONDEGENERACY (16.3, 16.4): sum_{j in Delta} minor(A, C - j) = det[A; chi];
    for s = 5 all 255 nonempty Delta in [8] admit distinct i, l, k with a nonzero form.
U4  Deletion supermartingale recursion of R653 (16.5): exponent of q.
"""
import itertools, math, random
random.seed(2170)

def det2(rows, n):
    """determinant over F2 of an n x n matrix given as row bitmasks."""
    rows = list(rows); r = 0
    for c in range(n):
        p = next((k for k in range(r, n) if rows[k] >> c & 1), None)
        if p is None: return 0
        rows[r], rows[p] = rows[p], rows[r]
        for k in range(n):
            if k != r and rows[k] >> c & 1: rows[k] ^= rows[r]
        r += 1
    return 1

def U1(s, m, trials):
    n = s * m; part = lambda v: v // m
    edges = list(itertools.combinations(range(n), 2)); eid = {e: i for i, e in enumerate(edges)}
    free = [e for e in edges if part(e[0]) != part(e[1])]
    D = s * (s - 1) // 2
    cliques = [c for c in itertools.combinations(range(n), s)]
    cl_edges = [[eid[e] for e in itertools.combinations(c, 2)] for c in cliques]
    def P(x):  # x: list of bits per edge id
        t = 0
        for ce in cl_edges:
            if all(x[i] for i in ce): t ^= 1
        return t
    fails = nonzero = cases = 0
    for _ in range(trials):
        inner = {eid[e]: random.getrandbits(1) for e in edges if part(e[0]) == part(e[1])}
        hs = []
        for _j in range(D - 2):
            h = [0] * len(edges)
            for e in free: h[eid[e]] = random.getrandbits(1)
            hs.append(h)
        base = [0] * len(edges)
        for i, b in inner.items(): base[i] = b
        for e in free: base[eid[e]] = random.getrandbits(1)   # the coefficient must not depend on the base point
        # precompute the 2^(D-2) shifts
        shifts = []
        for mask in range(1 << (D - 2)):
            v = base[:]
            for j in range(D - 2):
                if mask >> j & 1: v = [a ^ b for a, b in zip(v, hs[j])]
            shifts.append(v)
        for _c in range(6):
            p = [random.randrange(m) + m * i for i in range(4)]       # p1..p4 in parts 0..3
            e = eid[(p[0], p[2])]; f = eid[(p[1], p[3])]
            lhs = 0
            for v in shifts:
                for de in (0, 1):
                    for df in (0, 1):
                        w = v[:]; w[e] ^= de; w[f] ^= df     # second difference in directions e, f
                        lhs ^= P(w)
            rhs = 0
            for apex in itertools.product(*[range(m * t, m * t + m) for t in range(4, s)]):
                verts = p + list(apex)
                rest = [eid[tuple(sorted(pr))] for pr in itertools.combinations(verts, 2)]
                rest = [i for i in rest if i != e and i != f]
                rows = [sum(hs[j][i] << j for j in range(D - 2)) for i in rest]
                rhs ^= det2(rows, D - 2)
            cases += 1; nonzero += rhs
            if lhs != rhs: fails += 1
    print("U1 s = %d, m = %d: coefficients %d (nonzero %d), failures %d" % (s, m, cases, nonzero, fails))

def U2():
    bad = 0; cnt = 0
    for s in range(4, 9):
        for comp in itertools.product(range(s + 1), repeat=s):
            if sum(comp) != s: continue
            cnt += 1
            fr = s * (s - 1) // 2 - sum(c * (c - 1) // 2 for c in comp)
            if (fr == s * (s - 1) // 2) != all(c == 1 for c in comp): bad += 1
    print("U2 occupancy patterns %d, top degree off transversals: %d" % (cnt, bad))

def U3():
    fails = cases = 0
    for _ in range(3000):
        c = random.randint(2, 9)
        A = [random.getrandbits(c) for _ in range(c - 1)]
        chi = random.getrandbits(c)
        lhs = 0
        for j in range(c):
            if chi >> j & 1:
                cols = [k for k in range(c) if k != j]
                lhs ^= det2([sum(((r >> k) & 1) << b for b, k in enumerate(cols)) for r in A], c - 1)
        cases += 1
        if lhs != det2(A + [chi], c): fails += 1
    print("U3 Laplace identity over F2: cases", cases, "failures", fails)
    # NONDEGENERACY for s = 5: Delta nonempty in [8]; choose j0 in Delta, i, l, k distinct outside j0;
    # form = sum_{j in Delta - {i,l,k}} minor(A (4 x 8), [8] - {i,j,l,k}); must be a nonzero polynomial in A.
    miss = 0; worst = 1.0
    for Delta in range(1, 256):
        j0 = (Delta & -Delta).bit_length() - 1
        i, l, k = [t for t in range(8) if t != j0][:3]
        C = [t for t in range(8) if t not in (i, l, k)]
        hit = 0; T = 400
        for _ in range(T):
            A = [random.getrandbits(8) for _ in range(4)]
            val = 0
            for j in C:
                if Delta >> j & 1:
                    cols = [t for t in C if t != j]
                    val ^= det2([sum(((r >> t) & 1) << b for b, t in enumerate(cols)) for r in A], 4)
            hit += val
        if hit == 0: miss += 1
        worst = min(worst, hit / T)
    print("U3 NONDEGENERACY s = 5: Delta sets 255, forms never nonzero in 400 random evaluations: %d, least frequency %.3f" % (miss, worst))

def U4():
    out = []
    for N in (10 ** 4, 10 ** 5):
        for q in (0.5, 0.2, 0.05):
            kq = int(q * N)
            def end(lamN):
                lam = lamN
                for k in range(N, kq, -1):        # lambda_(k-1) from lambda_k: solve lam_prev - (2^(3 lam_prev) - 1)/(k ln 2) = lam
                    lo, hi = lam, 2.0
                    for _ in range(60):
                        mid = (lo + hi) / 2
                        if mid - (2 ** (3 * mid) - 1) / (k * math.log(2)) < lam: lo = mid
                        else: hi = mid
                    lam = hi
                    if lam > 1: return 2.0
                return lam
            lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = (lo + hi) / 2
                if end(mid) <= 1: lo = mid
                else: hi = mid
            out.append((N, q, lo, math.log(lo) / math.log(q)))
    for N, q, lam, ex in out:
        print("U4 N = %d, q = %.2f: largest lambda_N with lambda_(qN) <= 1 is %.3e = q^%.3f" % (N, q, lam, ex))

if __name__ == "__main__":
    U1(4, 2, 12); U1(4, 3, 4); U1(5, 2, 4); U2(); U3(); U4()

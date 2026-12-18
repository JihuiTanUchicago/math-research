#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_04.md (LB17, LB18).

New angles (pass 1 followed the reduction of the file: v -> Ev mod im mu0).

LB17: for every nonzero E in E_13 compute the COMPLETE kernel of mu on
Lambda^2(S0 + span(E)) by direct elimination with combination masks (base
elimination on Lambda^2 S0 once, then the 33 pairs (b, E)).  All lifts are
H0 + kernel, so the set of selected (E_12, E_34) blocks of all lifts is
I + span(blocks of a kernel basis).  Compare (dimension, minimum rank) with
the distributions printed in the file, for P = {2,4}, {1,2}, {1,3}.

LB18: direct test on the 66 x 66 alternating matrix of the R034 lift H:
all rank-two kernel elements A^B (AB = 0) with A in U, B outside U
(exhaustive: annihilators in E of all 255 nonzero A in U), and samples with
D cap U = 0; rank(H + K) is computed, never inferred.

Usage: python3 audit_lb_phase_c_04_pass2.py
"""
import itertools, random, sys, time
random.seed(2026121818)

def rank(rows):
    bas = {}; r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in bas: v ^= bas[h]
            else: bas[h] = v; r += 1; break
    return r

def mul(X, Y):
    out = set()
    for a in X:
        for b in Y:
            if a & b == 0: out ^= {a | b}
    return out

# ---------------------------------------------------------------- LB17
def lb17(P, p=3, part=((0, 1), (2, 3))):
    N = p * p
    code = [(a, b, (a + b) % p, (a + 2 * b) % p) for a in range(p) for b in range(p)]
    var = lambda i, u: 1 << (i * p + u)
    (i, j), (k, l) = part
    basis = []
    for c in code:
        basis.append(frozenset(var(a, c[a]) | var(b, c[b]) for a, b in itertools.combinations(range(4), 2)))
    for (a, b) in ((i, j), (k, l)):
        for c in code: basis.append(frozenset([var(a, c[a]) | var(b, c[b])]))
    for r in P:
        for u, v in itertools.combinations(range(p), 2): basis.append(frozenset([var(r, u) | var(r, v)]))
    n = len(basis)
    mon = {}
    def vec(S):
        v = 0
        for x in S:
            if x not in mon: mon[x] = len(mon)
            v |= 1 << mon[x]
        return v
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    pidx = {pr: t for t, pr in enumerate(pairs)}
    piv = {}; ker0 = []
    for t, (a, b) in enumerate(pairs):
        v = vec(mul(basis[a], basis[b])); c = 1 << t
        while v:
            h = v.bit_length() - 1
            if h in piv: pv, pc = piv[h]; v ^= pv; c ^= pc
            else: piv[h] = (v, c); break
        if not v: ker0.append(c)
    def block(c):
        # (E_ij, E_kl) block in monomial coordinates: 9 rows, each a 9-bit int.
        # Pairs with the extra element E contribute nothing (E has no E_ij / E_kl monomial).
        M = [0] * N
        for cc in range(N):
            for dd in range(N):
                e = 0
                if cc < dd and c >> pidx[(cc, dd)] & 1:
                    M[cc] ^= 1 << dd; M[dd] ^= 1 << cc
                if c >> pidx[(cc, 2 * N + dd)] & 1: e ^= 1
                if c >> pidx[(dd, N + cc)] & 1: e ^= 1
                if c >> pidx[(N + cc, 2 * N + dd)] & 1: e ^= 1
                if e: M[cc] ^= 1 << dd
        return M
    assert all(not any(block(c)) for c in ker0), "LB15 step 3 fails on the base kernel"
    # is E outside S0?  (tested for every E below through the rank of the monomial vectors)
    lin = [vec(b) for b in basis]
    r0 = rank(lin); assert r0 == n
    cells = [(a, c) for a in range(p) for c in range(p)]     # x_a z_c  (groups 0 and 2 = "13")
    dist = {}; exc = []; kdims = {}
    for mask in range(1, 1 << N):
        E = frozenset(var(0, cells[t][0]) | var(2, cells[t][1]) for t in range(N) if mask >> t & 1)
        assert rank(lin + [vec(E)]) == n + 1, "E in S0"
        pv2 = dict(piv); newk = []
        for b in range(n):
            v = vec(mul(basis[b], E)); c = 1 << (len(pairs) + b)
            while v:
                h = v.bit_length() - 1
                if h in pv2: q, qc = pv2[h]; v ^= q; c ^= qc
                else: pv2[h] = (v, c); break
            if not v: newk.append(c)
        blocks = []
        for c in newk:
            M = block(c & ((1 << len(pairs)) - 1))
            blocks.append(sum(M[r] << (N * r) for r in range(N)))
        # span of blocks
        bas = []
        for x in blocks:
            for y in bas: x = min(x, x ^ y)
            if x: bas.append(x)
        d = len(bas)
        best = N
        for s in range(1 << d):
            x = sum(1 << (N * r + r) for r in range(N))
            for t in range(d):
                if s >> t & 1: x ^= bas[t]
            best = min(best, rank([(x >> (N * r)) & ((1 << N) - 1) for r in range(N)]))
        dist[(d, best)] = dist.get((d, best), 0) + 1
        kdims[len(ker0) + len(newk)] = kdims.get(len(ker0) + len(newk), 0) + 1
        if best < N: exc.append(mask)
    return len(ker0), dist, exc, kdims

def run_lb17():
    exp = {(1, 3): {(0, 9): 501, (1, 8): 10},
           (0, 1): {(0, 9): 459, (1, 7): 15, (1, 8): 4, (1, 9): 3, (2, 9): 9, (3, 6): 3, (3, 7): 9, (3, 8): 9},
           (0, 2): {(9, 5): 27, (9, 6): 396, (9, 7): 78, (9, 8): 10}}
    print("== LB17 from the complete kernel of mu on Lambda^2(S0 + E), p = 3, split 12|34, all 511 E")
    for P in ((1, 3), (0, 1), (0, 2)):
        t0 = time.time()
        k0, dist, exc, kd = lb17(P)
        ok = dist == exp[P]
        print("   P = {%d,%d}: dim ker mu0 = %d ; (dim, min rank) = %s ; agrees with the file: %s ; full kernel dims %s  [%.0fs]"
              % (P[0] + 1, P[1] + 1, k0, sorted(dist.items()), ok, sorted(kd.items()), time.time() - t0))
        if P == (1, 3):
            mono = sorted(exc) == sorted([1 << t for t in range(9)] + [511])
            print("      exceptional E (min rank 8): %s ; nine monomials and the all-ones matrix: %s" % (sorted(exc), mono))
        sys.stdout.flush()

# ---------------------------------------------------------------- LB18
MASKS = [13918220, 818701580, 35184506306580, 9077567999967512, 2199291691032, 2305843558969770508,
         9126805516, 576460769483818004]
PAIRS = list(itertools.combinations(range(12), 2))            # lexicographic
PM = [(1 << a) | (1 << b) for a, b in PAIRS]

def poly(mask): return frozenset(PM[t] for t in range(66) if mask >> t & 1)
MON4 = {m: t for t, m in enumerate(sum(1 << a for a in c) for c in itertools.combinations(range(12), 4))}
def v4(S): return sum(1 << MON4[m] for m in S)

def kernel(vecs):
    """kernel of the list of vectors (as combination masks)"""
    piv = {}; ker = []
    for t, v in enumerate(vecs):
        c = 1 << t
        while v:
            h = v.bit_length() - 1
            if h in piv: q, qc = piv[h]; v ^= q; c ^= qc
            else: piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

def wedge_matrix(H, A, B):
    """add A^B (A, B masks in the 66 pair coordinates) to the alternating matrix H (list of 66 row ints)"""
    H = list(H)
    for t in range(66):
        if A >> t & 1: H[t] ^= B
        if B >> t & 1: H[t] ^= A
    return H

def run_lb18():
    print("== LB18, direct ranks of H + A^B")
    x = lambda a: a; y = lambda b: 3 + b; z = lambda c: 6 + c; w = lambda d: 9 + d
    Q = frozenset((1 << x(a)) | (1 << y(b)) | (1 << z((a + b) % 3)) | (1 << w((a + 2 * b) % 3)) for a in range(3) for b in range(3))
    f = [poly(m) for m in MASKS]
    tot = set()
    for i in range(4): tot ^= mul(f[2 * i], f[2 * i + 1])
    print("   sum f_2i f_2i+1 == Q_3:", tot == set(Q), "; dim U =", rank(MASKS))
    H = [0] * 66
    for i in range(4): H = wedge_matrix(H, MASKS[2 * i], MASKS[2 * i + 1])
    print("   rank H =", rank(H))
    U = []
    for s in range(1, 256):
        a = 0
        for t in range(8):
            if s >> t & 1: a ^= MASKS[t]
        U.append(a)
    Uset = set(U) | {0}
    hist = {}; ranks = {}; inU = 0; tested = 0
    for A in U:
        pa = poly(A)
        ker = kernel([v4(mul(pa, [PM[t]])) for t in range(66)])
        hist[len(ker)] = hist.get(len(ker), 0) + 1
        ann = set()
        for s in range(1, 1 << len(ker)):
            b = 0
            for t in range(len(ker)):
                if s >> t & 1: b ^= ker[t]
            ann.add(b)
        assert A in ann
        for B in ann:
            if B == A: continue
            assert not mul(pa, poly(B))
            if B in Uset: inU += 1
            r = rank(wedge_matrix(H, A, B)); ranks[r] = ranks.get(r, 0) + 1; tested += 1
            if len(ker) > 1 and tested <= 1:
                print("   the exceptional A has %d monomials; support variables: %s" % (len(pa), bin(__import__('functools').reduce(lambda u, v: u | v, pa))))
    print("   dim Ann_E(A) over the 255 nonzero A in U:", sorted(hist.items()))
    print("   rank-two kernel elements A^B with A in U, B != A (all of them): %d ; B in U: %d ; rank(H + A^B): %s"
          % (tested, inU, sorted(ranks.items())))
    # D cap U = 0: products of linear forms
    def lf(): return random.randrange(1, 1 << 12)
    def lin2(l, m):   # l*m as a mask in pair coordinates
        out = 0
        for a in range(12):
            for b in range(12):
                if a != b and l >> a & 1 and m >> b & 1: out ^= 1 << PAIRS.index((min(a, b), max(a, b)))
        return out
    res = {}; n = 0
    while n < 3000:
        l1, l2, l3, l4 = lf(), lf(), lf(), lf()
        A = lin2(l1, l2); B = lin2(l1, l3) ^ (lin2(l2, l4) if n % 2 else 0)
        if A == 0 or B == 0 or A == B: continue
        assert not mul(poly(A), poly(B))
        d = rank(MASKS + [A, B]) - 8
        r = rank(wedge_matrix(H, A, B))
        res[(d, r)] = res.get((d, r), 0) + 1; n += 1
    print("   3000 sampled A^B with AB = 0 (A = l1 l2, B = l1 l3 or l1 l3 + l2 l4): (dim (U + D) / U, rank(H + A^B)) =", sorted(res.items()))

if __name__ == "__main__":
    run_lb18(); sys.stdout.flush()
    run_lb17()

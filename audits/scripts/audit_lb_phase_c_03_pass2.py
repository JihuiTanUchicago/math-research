#!/usr/bin/env python3
"""Audit pass 2 of proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_03.md (LB15, LB16).

LB15, complete kernel: for the space S = W + E_ij + E_kl + sum_{r in P} E_rr
compute the WHOLE kernel of mu on Lambda^2 S by elimination with combination
masks and test on a basis of it the two linear facts on which the proof
rests (they are linear, so a basis suffices):
  (a) the W-W block is lambda*J (all h_cd equal), steps 1 and 2;
  (b) the block (E_ij, E_kl) of the alternating matrix in the monomial basis
      of Lambda^2 V vanishes, step 3.
For the lift H0 = J + L_iL_j ^ L_kL_l the same block is the permutation
matrix of Q (checked), so every lift H0 + kernel has rank >= N, hence N + 1.
Controls with |P| = 3: (a) and (b) are expected to fail.
LB16: rank of K + K^Gamma for odd p, primes and composites.

Usage: python3 audit_lb_phase_c_03_pass2.py [pmax]   (default 5; 7 takes minutes)
"""
import itertools, sys, time

def lb15(p, part, P, m=2, verbose=True):
    t0 = time.time()
    N = p * p
    code = [(a, b, (a + b) % p, (a + m * b) % p) for a in range(p) for b in range(p)]
    var = lambda i, u: 1 << (i * p + u)
    (i, j), (k, l) = part
    # basis of S: polynomials as frozensets of monomial masks
    basis = []; tag = []
    for ci, c in enumerate(code):
        basis.append(frozenset(var(a, c[a]) | var(b, c[b]) for a, b in itertools.combinations(range(4), 2)))
        tag.append(("W", ci))
    for (a, b), nm in (((i, j), "A"), ((k, l), "B")):
        for ci, c in enumerate(code):
            basis.append(frozenset([var(a, c[a]) | var(b, c[b])])); tag.append((nm, ci))
    for r in P:
        for u, v in itertools.combinations(range(p), 2):
            basis.append(frozenset([var(r, u) | var(r, v)])); tag.append(("pure", r))
    n = len(basis)
    assert n == 3 * N + len(P) * p * (p - 1) // 2
    mon = {}
    def vec(S):
        v = 0
        for x in S:
            if x not in mon: mon[x] = len(mon)
            v |= 1 << mon[x]
        return v
    def mul(X, Y):
        out = set()
        for a in X:
            for b in Y:
                if a & b == 0: out ^= {a | b}
        return out
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    pidx = {pr: t for t, pr in enumerate(pairs)}
    piv = {}; ker = []
    for t, (a, b) in enumerate(pairs):
        v = vec(mul(basis[a], basis[b])); c = 1 << t
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]; v ^= pv; c ^= pc
            else:
                piv[h] = (v, c); break
        if not v: ker.append(c)
    WW = [pidx[(c, d)] for c in range(N) for d in range(c + 1, N)]
    wmask = sum(1 << t for t in WW)
    def block(c):
        # (E_ij, E_kl) block in monomial coordinates, as a set of (c, d) with entry 1
        M = set()
        def flip(x): 
            if x in M: M.discard(x)
            else: M.add(x)
        for cc in range(N):
            for dd in range(N):
                # F_cc ^ F_dd contributes e_ij,cc ^ e_kl,dd and e_ij,dd ^ e_kl,cc
                if cc < dd and c >> pidx[(cc, dd)] & 1: flip((cc, dd)); flip((dd, cc))
                if c >> pidx[(cc, 2 * N + dd)] & 1: flip((cc, dd))         # F_cc ^ e_kl,dd
                if c >> pidx[(dd, N + cc)] & 1: flip((cc, dd))             # F_dd ^ e_ij,cc
                if c >> pidx[(N + cc, 2 * N + dd)] & 1: flip((cc, dd))     # e_ij,cc ^ e_kl,dd
        return M
    bad_a = bad_b = 0
    for c in ker:
        w = c & wmask
        if w not in (0, wmask): bad_a += 1
        if block(c): bad_b += 1
    # the explicit lift
    def lin(t):  # index list of sum_c e_{pair t, c} = L L
        return [t * N + c for c in range(N)]
    H0 = wmask
    for a in lin(1):
        for b in lin(2): H0 ^= 1 << pidx[(a, b)]
    Qm = set(var(0, c[0]) | var(1, c[1]) | var(2, c[2]) | var(3, c[3]) for c in code)
    tot = set()
    for t, (a, b) in enumerate(pairs):
        if H0 >> t & 1: tot ^= mul(basis[a], basis[b])
    assert tot == Qm, "H0 is not a lift"
    assert block(H0) == {(c, c) for c in range(N)}, "block of H0 is not the permutation matrix of Q"
    if verbose:
        print("p=%d a+%db %s|%s P=%s dimS=%d dim Lambda^2 S=%d kernel dim=%d  W-W block not in span(J): %d  selected block nonzero: %d  [%.1fs]"
              % (p, m, "%d%d" % (i + 1, j + 1), "%d%d" % (k + 1, l + 1), [r + 1 for r in P], n, len(pairs), len(ker), bad_a, bad_b, time.time() - t0))
        sys.stdout.flush()
    return len(ker), bad_a, bad_b

def lb16(p):
    N = p * p
    I = [[int(a == b) for b in range(p)] for a in range(p)]
    Pm = [[int(b == (a + 1) % p) for b in range(p)] for a in range(p)]
    K = lambda ab, cd: (I[ab[0]][ab[1]] & Pm[cd[0]][cd[1]]) ^ (Pm[ab[0]][ab[1]] & I[cd[0]][cd[1]])
    idx = [(a, b) for a in range(p) for b in range(p)]
    def rank(rows):
        bas = {}; r = 0
        for v in rows:
            while v:
                h = v.bit_length() - 1
                if h in bas: v ^= bas[h]
                else: bas[h] = v; r += 1; break
        return r
    rg = []; rs = []
    for (a, b) in idx:
        g = s = 0
        for t, (c, d) in enumerate(idx):
            kg = K((a, d), (c, b)); g |= kg << t; s |= (kg ^ K((a, b), (c, d))) << t
        rg.append(g); rs.append(s)
    return rank(rg), rank(rs)

if __name__ == "__main__":
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    parts = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    print("== LB16: rank K^Gamma, rank (K + K^Gamma), expected N - p, N - p + 2")
    for p in (3, 5, 7, 9, 11, 13, 15, 21):
        rg, rs = lb16(p); print("   p=%d: %d %d  expected %d %d  %s" % (p, rg, rs, p * p - p, p * p - p + 2, (rg, rs) == (p * p - p, p * p - p + 2)))
    print("== LB15: complete kernels, all spaces with |P| <= 2")
    for p in (3, 5):
        tot = 0
        for part in parts:
            for sz in range(3):
                for P in itertools.combinations(range(4), sz):
                    k, a, b = lb15(p, part, P, verbose=(sz == 2 and part == parts[0]))
                    assert a == 0 and b == 0; tot += 1
        print("   p=%d: %d spaces, (a) and (b) hold on every kernel basis element" % (p, tot))
    print("== LB15 controls, |P| = 3 and 4 (p = 3): failures expected")
    for P in list(itertools.combinations(range(4), 3)) + [(0, 1, 2, 3)]:
        lb15(3, parts[0], P)
    print("== LB15 with other fourth forms (outside the statement), p = 5, 12|34 and 13|24, P = {1,3}")
    for m in (3, 4):
        for part in parts[:2]:
            lb15(5, part, (0, 2), m)
    if pmax >= 7:
        print("== LB15, p = 7, complete kernels (clean P = {1,2} and contaminated P = {1,3}, split 12|34; P = {2,4}, split 14|23)")
        for part, P in ((parts[0], (0, 1)), (parts[0], (0, 2)), (parts[2], (1, 3))):
            k, a, b = lb15(7, part, P); assert a == 0 and b == 0

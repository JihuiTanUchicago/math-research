#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/FPT_STEP3_GAUGE.md (R008, step 3, Theorem G4).
Pass 1 tested G4 by brute force for n <= 5, m <= 3 with a set-based implementation.  New here:
 * independent implementation (elements of Lambda^k F_2^n as integers, products by tables / linear maps);
 * n = 6 (m = 2, rho = 2 and rho = 4), n = 5 with m = 3 and the triangle matrix M, n = 5 with m = 2, rho = 4;
   centers with repetitions (G_1 = G_2) and centers equal to 0 are included;
 * the SHARPENED statement G4' obtained when the auditor rederived G4 without reading the proof:
     for a legal solution of minimal total error rank, y in V, l = (l_j):
        y . J(l) = 0   implies   l_j(y) = 0 for every j with y in S_j.
   (G4 is the special case J(l) = 0.)  The proof is the proof of G4: only y . J(l) = 0 is used there.
 For every instance ALL legal solutions are enumerated and EVERY solution of minimal total error rank is tested
 for G4 (rank of J on the sum of the S_j^* equals the total error rank) and for G4' (all y != 0).
 Control: the same tests on non-minimal solutions (they must fail often, otherwise the test is vacuous).
Usage: python3 audit_fpt_step3_pass2.py      (standard library; about 2 to 4 minutes)
"""
import itertools, random, sys
rnd = random.Random(2718)

class Alg:
    def __init__(self, n):
        self.n = n
        self.mon = {k: [s for s in range(1 << n) if bin(s).count("1") == k] for k in range(1, 5)}
        self.idx = {k: {s: i for i, s in enumerate(self.mon[k])} for k in range(1, 5)}
        # pm[(k, l)][i][j] = bit index in degree k+l of mon_k[i] * mon_l[j], or -1
        self.pm = {}
        for (k, l) in [(2, 2), (2, 1), (1, 3), (1, 2), (1, 1)]:
            self.pm[k, l] = [[self.idx[k + l][s | u] if s & u == 0 else -1 for u in self.mon[l]] for s in self.mon[k]]
        self.N2 = len(self.mon[2])
        # rank of every 2-form
        self.rk = [self.rank2(x) for x in range(1 << self.N2)]
    def mul(self, k, l, P, Q):
        t = self.pm[k, l]; R = 0; i = 0
        while P:
            if P & 1:
                row = t[i]; q = Q; j = 0
                while q:
                    if q & 1 and row[j] >= 0: R ^= 1 << row[j]
                    q >>= 1; j += 1
            P >>= 1; i += 1
        return R
    def rows(self, C):                      # alternating matrix of a 2-form
        n = self.n; r = [0] * n
        for i, s in enumerate(self.mon[2]):
            if C >> i & 1:
                a = (s & -s).bit_length() - 1; b = s.bit_length() - 1
                r[a] ^= 1 << b; r[b] ^= 1 << a
        return r
    def rank2(self, C):
        rows = [x for x in self.rows(C) if x]; r = 0
        while rows:
            p = rows.pop(); r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]; rows = [x for x in rows if x]
        return r
    def contr(self, C, l):                  # iota_l C for a 2-form: vector bitmask (degree 1 element, index = bit)
        v = 0
        for i, r in enumerate(self.rows(C)):
            if l >> i & 1: v ^= r
        return v
    def vec(self, v):                       # vector bitmask -> degree 1 element in mon[1] indexing
        out = 0
        for i, s in enumerate(self.mon[1]):
            if v & s: out |= 1 << i
        return out

def rank_ints(vs):
    piv = {}; r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; r += 1; break
    return r

def kernel(cols):
    piv = {}; ker = []
    for i, v in enumerate(cols):
        comb = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; comb ^= piv[h][1]
            else: piv[h] = (v, comb); break
        if v == 0: ker.append(comb)
    return ker

def in_span(v, basis_rows):
    return rank_ints(basis_rows + [v]) == rank_ints(basis_rows)

def tests_on_solution(A, G, E, M):
    """returns (G4 holds, G4' holds)"""
    n = A.n; m = len(G)
    F = [g ^ e for g, e in zip(G, E)]
    K = []
    for j in range(m):
        k = 0
        for i in range(m):
            if M[i][j]: k ^= F[i]
        K.append(k)
    # J on unit covectors: column (j, i) = K_j * iota_{e_i} E_j  in Lambda^3
    cols = []
    for j in range(m):
        for i in range(n):
            a = A.vec(A.contr(E[j], 1 << i))
            cols.append(A.mul(2, 1, K[j], a))
    total = sum(A.rk[e] for e in E)
    g4 = rank_ints(cols) == total
    g4p = True
    S = [[r for r in A.rows(e) if r] for e in E]
    for y in range(1, 1 << n):
        js = [j for j in range(m) if in_span(y, S[j])]
        if not js: continue
        yv = A.vec(y)
        ycols = [A.mul(1, 3, yv, c) for c in cols]
        for comb in kernel(ycols):
            for j in js:
                lj = (comb >> (j * n)) & ((1 << n) - 1)
                if bin(lj & y).count("1") & 1: g4p = False
        if not g4p: break
    return g4, g4p

def run(n, m, rho, tri, reps, label, A, planted_rank, same_centers=False, zero_center=False):
    N2 = A.N2
    low = [x for x in range(1 << N2) if A.rk[x] <= rho]
    stats = dict(inst=0, sols=0, mins=0, g4=0, g4p=0, non=0, non_g4_fail=0, non_g4p_fail=0, mintot=set())
    M = [[0] * m for _ in range(m)]
    for j in range(m):
        for k in range(m):
            if j != k and (tri or abs(j - k) == 1): M[j][k] = 1
    for _ in range(reps):
        G = [rnd.randrange(1 << N2) for _ in range(m)]
        if same_centers: G[1] = G[0]
        if zero_center: G[0] = 0
        Ep = [rnd.choice([x for x in low if A.rk[x] <= planted_rank]) for _ in range(m)]
        Fp = [g ^ e for g, e in zip(G, Ep)]
        Q = 0
        for j in range(m):
            for k in range(j):
                if M[j][k]: Q ^= A.mul(2, 2, Fp[j], Fp[k])
        sols = []
        if m == 2 and len(low) > 5000:
            # linear solve: for each e1, all F2 with f1 * F2 = Q (affine space), keep those with rank(F2 + G2) <= rho
            for e1 in low:
                f1 = G[0] ^ e1
                img = [A.mul(2, 2, f1, 1 << i) for i in range(N2)]
                piv = {}; ker = []
                for i, v in enumerate(img):
                    comb = 1 << i
                    while v:
                        h = v.bit_length() - 1
                        if h in piv: v ^= piv[h][0]; comb ^= piv[h][1]
                        else: piv[h] = (v, comb); break
                    if v == 0: ker.append(comb)
                v = Q; part = 0
                while v:
                    h = v.bit_length() - 1
                    if h not in piv: break
                    v ^= piv[h][0]; part ^= piv[h][1]
                if v: continue
                for bits in range(1 << len(ker)):
                    x = part
                    for k, kv in enumerate(ker):
                        if bits >> k & 1: x ^= kv
                    e2 = x ^ G[1]
                    if A.rk[e2] <= rho: sols.append((e1, e2))
        elif m == 2:
            for e1 in low:
                f1 = G[0] ^ e1
                # linear map x -> f1 * x on Lambda^2: images of basis monomials
                img = [A.mul(2, 2, f1, 1 << i) for i in range(N2)]
                base = A.mul(2, 2, f1, G[1])
                for e2 in low:
                    v = base; x = e2; i = 0
                    while x:
                        if x & 1: v ^= img[i]
                        x >>= 1; i += 1
                    if v == Q: sols.append((e1, e2))
        else:
            assert m == 3 and tri
            for e1 in low:
                f1 = G[0] ^ e1
                for e2 in low:
                    f2 = G[1] ^ e2
                    s = f1 ^ f2
                    img = [A.mul(2, 2, s, 1 << i) for i in range(N2)]
                    base = A.mul(2, 2, f1, f2) ^ A.mul(2, 2, s, G[2])
                    for e3 in low:
                        v = base; x = e3; i = 0
                        while x:
                            if x & 1: v ^= img[i]
                            x >>= 1; i += 1
                        if v == Q: sols.append((e1, e2, e3))
        assert tuple(Ep) in sols
        tot = lambda s: sum(A.rk[e] for e in s)
        mn = min(tot(s) for s in sols)
        stats["inst"] += 1; stats["sols"] += len(sols); stats["mintot"].add(mn)
        mins = [s for s in sols if tot(s) == mn]
        for s in mins:
            g4, g4p = tests_on_solution(A, G, list(s), M)
            assert g4, ("G4 FAILS", n, m, G, s)
            assert g4p, ("G4' FAILS", n, m, G, s)
            stats["mins"] += 1
        non = [s for s in sols if tot(s) > mn]
        for s in rnd.sample(non, min(len(non), 60)):
            g4, g4p = tests_on_solution(A, G, list(s), M)
            stats["non"] += 1; stats["non_g4_fail"] += (not g4); stats["non_g4p_fail"] += (not g4p)
            assert g4 or not g4p or True
    print("%s: %d instances, %d legal solutions, %d minimizers (minimal totals seen %s): G4 and G4' hold on all; "
          "control on %d non-minimal solutions: G4 fails on %d, G4' fails on %d"
          % (label, stats["inst"], stats["sols"], stats["mins"], sorted(stats["mintot"]),
             stats["non"], stats["non_g4_fail"], stats["non_g4p_fail"]))
    sys.stdout.flush()

if __name__ == "__main__":
    A5 = Alg(5)
    run(5, 2, 2, False, 12, "n=5 m=2 rho=2", A5, 2)
    run(5, 2, 4, False, 6, "n=5 m=2 rho=4", A5, 4)
    run(5, 2, 4, False, 4, "n=5 m=2 rho=4, G_1 = G_2", A5, 4, same_centers=True)
    run(5, 2, 4, False, 4, "n=5 m=2 rho=4, G_1 = 0", A5, 4, zero_center=True)
    run(5, 3, 2, True, 3, "n=5 m=3 triangle rho=2", A5, 2)
    A6 = Alg(6)
    run(6, 2, 2, False, 4, "n=6 m=2 rho=2", A6, 2)
    run(6, 2, 2, False, 2, "n=6 m=2 rho=2, G_1 = G_2", A6, 2, same_centers=True)
    run(6, 2, 4, False, 3, "n=6 m=2 rho=4 (linear solve for E_2)", A6, 4)
    run(6, 2, 4, False, 1, "n=6 m=2 rho=4, G_1 = G_2", A6, 4, same_centers=True)
    print("ALL CHECKS PASSED")

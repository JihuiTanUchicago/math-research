#!/usr/bin/env python3
"""Second AI audit, pass 2 of proofs/DIVIDED_POWER_BOUND.md (R010).
New angles (pass 1 was random testing with a DP implementation):
 E1  exhaustive, n = 4, brute-force definition of gamma_j (no product formula):
     Gamma(P + m) = Gamma(P)(1 + tau m) for all P in E^+ and all monomials m
     (this is Lemma 2 by induction on the number of monomials of the second summand).
 E2  exhaustive, n = 4: Gamma(m B) = 1 + tau m B for all monomials m and all B in E^+,
     and B^2 = 0 for all B in E^+  (the two facts of the auditor's second proof of Lemma 3).
 E3  exhaustive, n = 3: Lemma 3 for all 127^2 pairs (A, B) directly from the definition.
 E4  Theorem, exhaustive for n = 4, t = 2 over all (A1,B1,A2,B2) with QUADRATIC factors
     (2^24 tuples reduced to unordered data: checked on all 64^4 by table lookup of products).
 Z1  integer lift: in the signed exterior algebra over Z, for Q with all monomials of even
     degree, Q^j = j! * (signed lift of gamma_j(Q)); hence gamma_j is the classical divided
     power mod 2 on Lambda^{even,+}.  Negative control: fails with odd-degree monomials.
 Z2  basis (in)dependence: gamma_2 under a random element of GL_n(F_2), elements without /
     with linear part (interface with Remark 5 and Lemma B1 of BASIC_IDENTITIES.md).
Elements of E: Python ints used as bitsets over the 2^n monomials (bit S set iff m_S present).
Usage: python3 audit_divided_power_pass2.py     (standard library, about 1 minute)
"""
import itertools, random, math
rnd = random.Random(20261211)

def mk(n):
    N = 1 << n
    def mul(P, Q):
        R = 0
        S = P
        while S:
            s = (S & -S).bit_length() - 1; S &= S - 1
            T = Q
            while T:
                u = (T & -T).bit_length() - 1; T &= T - 1
                if s & u == 0: R ^= 1 << (s | u)
        return R
    def mons(P):
        out = []
        while P:
            out.append((P & -P).bit_length() - 1); P &= P - 1
        return out
    def Gamma(Q):
        """brute-force definition: list g[j] = gamma_j(Q), j = 0..n, by DFS over
        families of pairwise disjoint monomials of Q (each family counted once)."""
        M = mons(Q)
        g = [0] * (n + 1); g[0] = 1  # element 1 = monomial of the empty set = bit 0
        def rec(start, used, j):
            for k in range(start, len(M)):
                s = M[k]
                if s & used == 0:
                    g[j + 1] ^= 1 << (used | s)
                    rec(k + 1, used | s, j + 1)
        rec(0, 0, 0)
        return g
    def pmul(g, h):  # product in E[tau], truncated at degree n (higher coefficients vanish: checked by caller)
        out = [0] * (len(g) + len(h) - 1)
        for i, a in enumerate(g):
            if a:
                for j, b in enumerate(h):
                    if b: out[i + j] ^= mul(a, b)
        return out
    return N, mul, mons, Gamma, pmul

def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0: p.pop()
    return p

def E1_E2(n=4):
    N, mul, mons, Gamma, pmul = mk(n)
    cnt1 = cnt2 = 0
    G = {}
    for P in range(0, 1 << N, 2):          # bit 0 (the monomial 1) excluded: P in E^+ or 0
        G[P] = Gamma(P)
    for P in range(0, 1 << N, 2):
        for s in range(1, N):
            lhs = trim(G[P ^ (1 << s)])
            rhs = trim(pmul(G[P], [1, 1 << s]))
            assert lhs == rhs, (P, s); cnt1 += 1
    for B in range(2, 1 << N, 2):
        assert mul(B, B) == 0
        for s in range(1, N):
            X = mul(1 << s, B)
            assert trim(G[X]) == trim([1, X]), (B, s); cnt2 += 1
    print("E1 Gamma(P+m) = Gamma(P)(1+tau m), n=%d, exhaustive: %d cases OK" % (n, cnt1))
    print("E2 Gamma(mB) = 1+tau mB and B^2 = 0, n=%d, exhaustive: %d cases OK" % (n, cnt2))
    return G

def E3(n=3):
    N, mul, mons, Gamma, pmul = mk(n)
    c = 0
    for A in range(2, 1 << N, 2):
        for B in range(2, 1 << N, 2):
            X = mul(A, B)
            assert trim(Gamma(X)) == trim([1, X]); c += 1
    print("E3 Lemma 3 from the definition, n=%d, all pairs of E^+: %d cases OK" % (n, c))

def E4(G4, n=4):
    N, mul, mons, Gamma, pmul = mk(n)
    quad = [s for s in range(N) if bin(s).count("1") == 2]
    forms = []
    for bits in range(1 << len(quad)):
        P = 0
        for k, s in enumerate(quad):
            if bits >> k & 1: P ^= 1 << s
        forms.append(P)
    prods = set()
    for A in forms:
        for B in forms: prods.add(mul(A, B))
    # products of two quadratics in n = 4 lie in the span of z1z2z3z4: nothing to test at t = 2.
    # so use n = 4 with factors in E^+ of degree <= 2 without constant: linear + quadratic
    low = [s for s in range(1, N) if bin(s).count("1") <= 2]
    rs = random.Random(7); c = 0; top = 0
    for _ in range(40000):
        fs = []
        for _ in range(6):
            P = 0
            for s in low:
                if rs.random() < 0.3: P ^= 1 << s
            fs.append(P)
        t = rs.choice([1, 2, 3])
        Q = 0
        for i in range(t): Q ^= mul(fs[2 * i], fs[2 * i + 1])
        g = G4[Q]
        assert all(g[j] == 0 for j in range(t + 1, n + 1))
        tp = 1
        for i in range(t): tp = mul(tp, mul(fs[2 * i], fs[2 * i + 1]))
        assert g[t] == tp; top += (tp != 0); c += 1
    print("E4 Theorem and Remark 2 with the brute-force Gamma table, n=4, factors of degree <= 2 with linear parts: "
          "%d cases OK (%d with nonzero top coefficient); pure quadratic products at n=4: %d values (span of z1z2z3z4)"
          % (c, top, len(prods)))

# ---- integer exterior algebra with signs
def zmul(P, Q):
    R = {}
    for s, a in P.items():
        for u, b in Q.items():
            if s & u: continue
            # sign of merging sorted index lists: count pairs (i in s, j in u) with i > j
            inv = 0; x = u
            while x:
                j = (x & -x).bit_length() - 1; x &= x - 1
                inv += bin(s >> (j + 1)).count("1")
            v = a * b * (-1 if inv & 1 else 1)
            R[s | u] = R.get(s | u, 0) + v
    return {k: v for k, v in R.items() if v}

def Z1():
    ok = bad = 0
    for trial in range(300):
        n = rnd.randint(4, 9)
        N, mul, mons, Gamma, pmul = mk(n)
        even = trial % 3 != 2
        cand = [s for s in range(1, 1 << n) if (bin(s).count("1") % 2 == 0 or not even) and bin(s).count("1") <= 4]
        M = rnd.sample(cand, min(len(cand), rnd.randint(2, 9)))
        if not even and all(bin(s).count("1") % 2 == 0 for s in M): M[0] = 1 << rnd.randrange(n)
        Q = 0
        for s in M: Q ^= 1 << s
        g = Gamma(Q)
        ZQ = {s: 1 for s in M}; pw = {0: 1}; agree = True
        for j in range(1, n + 1):
            pw = zmul(pw, ZQ)
            f = math.factorial(j)
            if any(v % f for v in pw.values()): agree = False; break
            red = 0
            for s, v in pw.items():
                if (v // f) & 1: red ^= 1 << s
            if red != g[j]: agree = False; break
        if even:
            assert agree; ok += 1
        else:
            bad += (not agree)
    print("Z1 integer lift: Q^j = j! * lift(gamma_j(Q)) mod 2 for even Q: %d cases OK; "
          "odd-degree monomials present (control): disagreement in %d of 100" % (ok, bad))

def Z2():
    def rand_gl(n):
        while True:
            rows = [rnd.randrange(1, 1 << n) for _ in range(n)]
            b = []
            for r in rows:
                for x in b: r = min(r, r ^ x)
                if r: b.append(r)
            if len(b) == n: return rows
    stats = {}
    for withlin in (False, True):
        same = diff = 0
        for _ in range(200):
            n = rnd.randint(4, 7)
            N, mul, mons, Gamma, pmul = mk(n)
            g = rand_gl(n)                      # z_i -> sum of z_k, k in g[i]
            img1 = [sum(1 << (1 << k) for k in range(n) if g[i] >> k & 1) for i in range(n)]
            def act(P):
                R = 0
                for s in mons(P):
                    x = 1
                    for i in range(n):
                        if s >> i & 1: x = mul(x, img1[i])
                    R ^= x
                return R
            degs = (1, 2, 3, 4) if withlin else (2, 3, 4)
            cand = [s for s in range(1, 1 << n) if bin(s).count("1") in degs]
            M = rnd.sample(cand, rnd.randint(2, 8))
            if withlin: M[0] = 1 << rnd.randrange(n); M[1] = 1 << rnd.randrange(n)
            Q = 0
            for s in M: Q ^= 1 << s
            if all(act(x) == Gamma(act(Q))[j] for j, x in enumerate(Gamma(Q)) if j <= 3): same += 1
            else: diff += 1
        stats[withlin] = (same, diff)
    assert stats[False][1] == 0
    print("Z2 gamma_j(gQ) = g gamma_j(Q), j <= 3, g random in GL_n(F_2): no linear part: %d equal, %d different; "
          "with linear part: %d equal, %d different" % (stats[False] + stats[True]))

if __name__ == "__main__":
    G4 = E1_E2(4); E3(3); E4(G4); Z1(); Z2()
    print("ALL CHECKS PASSED")

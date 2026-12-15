#!/usr/bin/env python3
"""Second AI audit, run 237: proofs/UNIFORM_ACC_RSV_AUDIT_AND_RESIDUE_CERTIFICATES_CHATGPT.md
(ChatGPT round 75).  Standard library only.  Run: python3 audits/scripts/audit_uniform_acc_rsv_residue_certificates_pass1.py

T1  character inversion of the cylinder indicator (exact, in F_p with a primitive M-th root)
T2  |Pr_G[A] - Pr_U[A]| <= max_a |E_G w^{P_a} - E_U w^{P_a}| <= 2 max_a TV(P_a(G), P_a(U)) for random G
T3  number of certificates of size <= t versus B = (t+1)(MS)^t; log B against n / log n
T4  X^p - X - c over F_{p^j}: no root iff Tr(c) != 0 (then irreducible, roots theta + F_p)
T5  bias of the coordinates Tr(a b^i): exact maximum over all nonzero characters, bound (n-1)/p^h
T6  uniform b-bit integer reduced modulo N: total variation r(N-r)/(N 2^b) <= N / 2^(b+2)
T7  Section 4: (i) embedding, (ii) certificates of an OR of ANDs of MOD literals, (iv) marginals,
    (v) parity needs certificates of size n, (vi) degree of juntas
T8  Section 2 arithmetic: scalar error, budget of Lemma C.4 as quoted, seed exponent
"""
import cmath, itertools, math, random
from fractions import Fraction

rnd = random.Random(237)


def cube(n):
    return list(itertools.product((0, 1), repeat=n))


def rand_poly(n, D, M):
    mons = [m for d in range(D + 1) for m in itertools.combinations(range(n), d)]
    return {m: rnd.randrange(M) for m in mons}


def ev(P, x, M):
    return sum(c for m, c in P.items() if all(x[i] for i in m)) % M


# ---------------------------------------------------------------- T1
def T1():
    cases = [(6, 97, 36), (4, 13, 5), (3, 7, 2), (2, 7, 6), (12, 37, None)]
    tot = 0
    for M, p, w in cases:
        if w is None:
            w = next(g for g in range(2, p) if pow(g, M, p) == 1 and all(pow(g, d, p) != 1 for d in range(1, M)))
        assert pow(w, M, p) == 1 and all(pow(w, d, p) != 1 for d in range(1, M))
        n = 5 if p > 32 else 2  # counts must not alias: 2^n < p
        if p <= 32:
            n = int(math.log2(p - 1))
        X = cube(n)
        for _ in range(12):
            S = rnd.choice((1, 2, 3))
            if M ** S > 300:
                S = 2 if M ** 2 <= 300 else 1
            Q = [rand_poly(n, 2, M) for _ in range(S)]
            vals = [tuple(ev(q, x, M) for q in Q) for x in X]
            Minv = pow(pow(M, S, p), p - 2, p)
            for v in itertools.product(range(M), repeat=S):
                direct = sum(1 for r in vals if r == v)
                s = 0
                for a in itertools.product(range(M), repeat=S):
                    for r in vals:
                        s += pow(w, sum(ai * (ri - vi) for ai, ri, vi in zip(a, r, v)) % M, p)
                assert (s * Minv - direct) % p == 0
                tot += 1
    print("T1 character inversion identities (M = 6, 4, 3, 2, 12):", tot, "all exact")


# ---------------------------------------------------------------- T2
def T2():
    worst = 0.0
    cnt = 0
    for M, n, S in [(6, 5, 2), (4, 5, 3), (3, 4, 3), (2, 5, 4), (6, 4, 3)]:
        X = cube(n)
        om = cmath.exp(2j * math.pi / M)
        for _ in range(25):
            Q = [rand_poly(n, 2, M) for _ in range(S)]
            vals = [tuple(ev(q, x, M) for q in Q) for x in X]
            # a random distribution G on the cube (sparse support, like a short-seed generator)
            supp = rnd.sample(range(len(X)), rnd.randrange(1, len(X)))
            wts = [rnd.random() for _ in supp]
            tw = sum(wts)
            G = [0.0] * len(X)
            for i, w in zip(supp, wts):
                G[i] = w / tw
            U = [1.0 / len(X)] * len(X)
            for I in [I for k in range(1, S + 1) for I in itertools.combinations(range(S), k)]:
                emax = 0.0
                tvmax = 0.0
                for a in itertools.product(range(M), repeat=len(I)):
                    if not any(a):
                        continue
                    pa = [sum(ai * r[i] for ai, i in zip(a, I)) % M for r in vals]
                    eg = sum(G[k] * om ** pa[k] for k in range(len(X)))
                    eu = sum(U[k] * om ** pa[k] for k in range(len(X)))
                    emax = max(emax, abs(eg - eu))
                    tv = 0.5 * sum(abs(sum(G[k] for k in range(len(X)) if pa[k] == r) -
                                       sum(U[k] for k in range(len(X)) if pa[k] == r)) for r in range(M))
                    assert abs(eg - eu) <= 2 * tv + 1e-12
                    tvmax = max(tvmax, tv)
                for v in itertools.product(range(M), repeat=len(I)):
                    pg = sum(G[k] for k in range(len(X)) if all(vals[k][i] == vi for i, vi in zip(I, v)))
                    pu = sum(U[k] for k in range(len(X)) if all(vals[k][i] == vi for i, vi in zip(I, v)))
                    assert abs(pg - pu) <= emax + 1e-12, (pg, pu, emax)
                    assert abs(pg - pu) <= 2 * tvmax + 1e-12
                    if emax > 0:
                        worst = max(worst, abs(pg - pu) / emax)
                    cnt += 1
    print("T2 cylinders tested:", cnt, " max |Pr_G - Pr_U| / max_a |char. difference| = %.4f (<= 1)" % worst)


# ---------------------------------------------------------------- T3
def T3():
    for M, S, t in [(2, 1, 1), (2, 3, 2), (6, 5, 3), (6, 4, 7), (3, 10, 4), (2, 2, 5)]:
        exact = sum(math.comb(S, j) * M ** j for j in range(t + 1))
        B = (t + 1) * (M * S) ** t
        assert exact <= B, (M, S, t)
    # the exponent: log2 B * log2(n+2) / n -> 0 (M = 6, alpha = 0.9, S = 2^(log2(n+2))^a, a = 3)
    out = []
    for e in (20, 40, 80, 160, 320, 640):
        n = 2.0 ** e
        t = n ** 0.9
        logB = math.log2(t + 1) + t * (math.log2(6) + math.log2(n + 2) ** 3)
        out.append("2^%d: %.3g" % (e, logB * math.log2(n + 2) / n))
    print("T3 certificate count <= B on 6 cases; (log2 B) log2(n+2) / n for alpha = 0.9, a = 3:", "; ".join(out))
    print("   (tends to 0, but exceeds 1 until n is about 2^160: 'sufficiently large n' depends on a, alpha)")


# ---------------------------------------------------------------- finite fields F_{p^j}
class GF:
    def __init__(self, p, j):
        self.p, self.j = p, j
        self.q = p ** j
        # brute-force irreducible monic polynomial of degree j
        for tail in itertools.product(range(p), repeat=j):
            f = list(tail) + [1]
            if j == 1 or self._irred(f):
                self.f = f
                break

    def _pm(self, a, b, f):
        p = self.p
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            if x:
                for k, y in enumerate(b):
                    r[i + k] = (r[i + k] + x * y) % p
        d = len(f) - 1
        for i in range(len(r) - 1, d - 1, -1):
            c = r[i]
            if c:
                for k in range(d + 1):
                    r[i - d + k] = (r[i - d + k] - c * f[k]) % p
        return (r + [0] * d)[:d]

    def _irred(self, f):
        # no root and no factor of degree <= j/2: test by trial division with all monic g
        p, j = self.p, len(f) - 1
        for d in range(1, j // 2 + 1):
            for tail in itertools.product(range(p), repeat=d):
                g = list(tail) + [1]
                r = f[:]
                for i in range(j, d - 1, -1):
                    c = r[i]
                    if c:
                        for k in range(d + 1):
                            r[i - d + k] = (r[i - d + k] - c * g[k]) % p
                if not any(r):
                    return False
        return True

    def elems(self):
        return list(itertools.product(range(self.p), repeat=self.j))

    def mul(self, a, b):
        return tuple(self._pm(list(a), list(b), self.f))

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))

    def pw(self, a, e):
        r = tuple([1] + [0] * (self.j - 1))
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def tr(self, a):
        s = a
        x = a
        for _ in range(self.j - 1):
            x = self.pw(x, self.p)
            s = self.add(s, x)
        assert not any(s[1:])
        return s[0]


def T4():
    res = []
    for p, j in [(2, 1), (2, 2), (2, 4), (2, 6), (3, 1), (3, 3), (3, 4), (5, 1), (5, 2), (5, 3), (7, 2)]:
        F = GF(p, j)
        E = F.elems()
        img = {}
        for x in E:
            y = F.sub(F.pw(x, p), x)
            img[y] = img.get(y, 0) + 1
        for c in E:
            assert (c in img) == (F.tr(c) == 0)
        assert all(v == p for v in img.values())
        # some element of the standard basis has nonzero trace
        basis = [tuple(1 if k == i else 0 for k in range(j)) for i in range(j)]
        assert any(F.tr(b) for b in basis)
        res.append("%d^%d" % (p, j))
    print("T4 X^p - X - c has a root in F_q iff Tr(c) = 0, and a basis element has trace != 0: q =", ", ".join(res))


def T5():
    out = []
    for p, h, n in [(2, 6, 5), (2, 8, 4), (3, 3, 4), (3, 4, 3), (5, 2, 3)]:
        F = GF(p, h)
        E = F.elems()
        pws = {b: [F.pw(b, i) for i in range(n)] for b in E}
        # Tr(a * y) as a linear form: precompute trace of basis products
        om = cmath.exp(2j * math.pi / p)
        worst = Fraction(0)
        for lam in itertools.product(range(p), repeat=n):
            if not any(lam):
                continue
            # f(b) = sum lam_i b^i ; the character sum over a vanishes unless f(b) = 0
            roots = 0
            for b in E:
                fb = tuple([0] * h)
                for li, bi in zip(lam, pws[b]):
                    for _ in range(li):
                        fb = F.add(fb, bi)
                if not any(fb):
                    roots += 1
            worst = max(worst, Fraction(roots, F.q))
        assert worst <= Fraction(n - 1, F.q)
        # direct check of 'averaging over a annihilates' for one random nonzero y
        y = rnd.choice([e for e in E if any(e)])
        s = sum(om ** F.tr(F.mul(a, y)) for a in E)
        assert abs(s) < 1e-7
        out.append("F_%d^%d, n=%d: max bias %s <= %s" % (p, h, n, worst, Fraction(n - 1, F.q)))
    print("T5 exact bias of (Tr(a b^i))_{i<n} over all nonzero characters:", "; ".join(out))


def T6():
    worst = Fraction(0)
    for N in list(range(1, 40)) + [81, 125, 243, 625]:
        for b in range(max(1, N.bit_length() - 1), N.bit_length() + 8):
            if 2 ** b < N:
                continue
            k, r = divmod(2 ** b, N)
            tv = Fraction(r * (N - r), N * 2 ** b)
            # direct
            cnt = [k + (1 if i < r else 0) for i in range(N)]
            tv2 = sum(abs(Fraction(c, 2 ** b) - Fraction(1, N)) for c in cnt) / 2
            assert tv == tv2 and tv <= Fraction(N, 2 ** (b + 2))
            worst = max(worst, tv / Fraction(N, 2 ** b))
    print("T6 reduction modulo N: TV = r(N-r)/(N 2^b) <= N/2^(b+2); max TV / (N/2^b) =", worst)


# ---------------------------------------------------------------- T7
def T7():
    # (i) embedding of Z_m in Z_M
    for M in (6, 12, 30):
        for m in [d for d in range(2, M + 1) if M % d == 0]:
            assert len({(M // m) * r % M for r in range(m)}) == m
    # (ii) OR of ANDs of MOD-gate literals over width-D conjunctions of literals
    n, D, M = 6, 2, 6
    X = cube(n)
    ok = 0
    for _ in range(40):
        gates = []
        for _g in range(5):
            m = rnd.choice((2, 3, 6))
            kids = []
            for _k in range(rnd.randrange(1, 9)):
                vs = rnd.sample(range(n), rnd.randrange(1, D + 1))
                kids.append([(v, rnd.randrange(2)) for v in vs])
            acc = set(rnd.sample(range(m), rnd.randrange(1, m)))
            gates.append((m, kids, acc))

        def count(g, x):
            return sum(1 for term in g[1] if all(x[v] == s for v, s in term))

        # the polynomial over Z_M: (M/m) * count mod M ; degree <= D by expansion of literals
        def q(g, x):
            return (M // g[0]) * count(g, x) % M

        terms = [[(rnd.randrange(5), rnd.randrange(2)) for _ in range(rnd.randrange(1, 4))] for _ in range(3)]

        def gval(g, x):
            return (count(g, x) % g[0]) in g[2]

        def F(x):
            return any(all(gval(gates[i], x) == bool(s) for i, s in T) for T in terms)

        res = {x: tuple(q(g, x) for g in gates) for x in X}
        for x in X:
            if not F(x):
                continue
            T = next(T for T in terms if all(gval(gates[i], x) == bool(s) for i, s in T))
            I = sorted({i for i, _ in T})
            assert len(I) <= len(T)
            for y in X:
                if all(res[y][i] == res[x][i] for i in I):
                    assert F(y)
            ok += 1
        # degree <= D of q_g as a multilinear polynomial over Z: Moebius inversion of the count
        for g in gates:
            f = {x: count(g, x) for x in X}
            for x in X:
                supp = [i for i in range(n) if x[i]]
                if len(supp) <= D:
                    continue
                coef = 0
                for k in range(len(supp) + 1):
                    for sub in itertools.combinations(supp, k):
                        y = tuple(1 if i in sub else 0 for i in range(n))
                        coef += (-1) ** (len(supp) - k) * f[y]
                assert coef == 0
    print("T7 (i) embeddings injective; (ii) accepted inputs with a sound residue certificate:", ok,
          "; gate counts have integer multilinear degree <= D")
    # (iv)
    A = [(r, r) for r in range(6)]
    Bd = [(r, (r + 1) % 6) for r in range(6)]
    for c in (0, 1):
        assert sorted(a[c] for a in A) == sorted(b[c] for b in Bd)
    assert all(a[0] == a[1] for a in A) and not any(b[0] == b[1] for b in Bd)
    # the linear combination that separates them: a = (1, -1)
    om = cmath.exp(2j * math.pi / 6)
    ea = sum(om ** ((a[0] - a[1]) % 6) for a in A) / 6
    eb = sum(om ** ((b[0] - b[1]) % 6) for b in Bd) / 6
    print("   (iv) equal marginals, equality decoder 1 versus 0; character (1,-1): %.3f versus %.3f%+.3fi" % (ea.real, eb.real, eb.imag))
    # (v) parity in the coordinate representation: every certificate has |I| = n
    n = 5
    X = cube(n)
    for k in range(n):
        for I in itertools.combinations(range(n), k):
            for v in itertools.product((0, 1), repeat=k):
                cyl = [x for x in X if all(x[i] == vi for i, vi in zip(I, v))]
                assert not all(sum(x) % 2 == 1 for x in cyl)
    # (vi) juntas on D inputs have multilinear degree <= D (trivially) and integer coefficients
    for _ in range(50):
        D = 3
        tab = {x: rnd.randrange(2) for x in cube(D)}
        for x in cube(D):
            supp = [i for i in range(D) if x[i]]
            coef = sum((-1) ** (len(supp) - sum(y)) * tab[y] for y in cube(D) if all(y[i] <= x[i] for i in range(D)))
            assert coef == int(coef)
    print("   (v) parity on 5 bits: no sound certificate with |I| < 5; (vi) integer Moebius coefficients")


def T8():
    out = []
    for u in (16, 256, 4096, 65536, 2 ** 20, 2 ** 24):
        lw = math.floor(u ** 0.25)  # log2 w
        # scalar error e * sqrt(w) = 1 / (6 sqrt w)
        scal = 2.0 ** (-lw / 2) / 6
        assert scal <= 1 / 6
        # budget 4 sqrt(w) R eta with eta = e / (100 w u^2), R = C log2(u) / p, p >= 1/(4 sqrt u):
        # ratio to e  = 4 C * 4 sqrt(u) log2(u) / (100 sqrt(w) u^2)
        ratioC = 16 * math.sqrt(u) * math.log2(u) / (100 * 2.0 ** (lw / 2) * u * u)
        # seed sqrt(u) log^3(u) log(u w / e) relative to u
        seed = math.sqrt(u) * math.log2(u) ** 3 * (math.log2(u) + 2 * lw + math.log2(6))
        out.append("u=2^%d: err %.2g, budget/e = C*%.2g, seed/u = %.3g" % (round(math.log2(u)), scal, ratioC, seed / u))
    print("T8", "; ".join(out))
    print("   (seed formula with constant 1 is below u only for very large u; the statement is asymptotic)")
    u = 2.0 ** 60
    lw = math.floor(u ** 0.25)
    print("   u = 2^60: seed/u = %.3g" % (math.sqrt(u) * 60 ** 3 * (60 + 2 * lw + 3) / u))
    u = 2.0 ** 100
    lw = math.floor(u ** 0.25)
    print("   u = 2^100: seed/u = %.3g" % (math.sqrt(u) * 100 ** 3 * (100 + 2 * lw + 3) / u))


if __name__ == "__main__":
    T1(); T2(); T3(); T4(); T5(); T6(); T7(); T8()
    print("ALL TESTS PASSED")

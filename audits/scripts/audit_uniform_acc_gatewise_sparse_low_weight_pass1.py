#!/usr/bin/env python3
"""Second AI audit, run 259: proofs/UNIFORM_ACC_GATEWISE_SPARSE_MOD_LOW_WEIGHT_SAMPLING_CHATGPT.md
(ChatGPT round 76).  Standard library only.
T1 Lemma A, adversarially: for a family of R rank-one terms, the largest t such that some nonzero function of
   their span vanishes on all inputs of weight < t (exact, by ranks) against c + log R / log(M / (M - 1)).
T2 Lemma B: explicit rank-one expansion of 1[L(x) in A] for m = q^e m', checked on all inputs.
T3 Section 4 / Theorem C, adversarially over the decoder h: span of products of at most D bottom tests.
T4 Theorem D step 3 (exact matching probability under an independent mask) and the restriction/subgraph fact.
T5 size of 'sufficiently large n' in Theorem D with all constants 1.
"""
import random, itertools, math
from math import comb, log
rng = random.Random(7676)
wt = lambda x: bin(x).count("1")

class GF:
    """GF(p^k), elements coded 0..p^k-1 by base-p digits; modulus = monic polynomial digits (low first)."""
    def __init__(s, p, mod=None):
        s.p = p; s.k = 1 if mod is None else len(mod) - 1; s.n = p ** s.k; k = s.k
        dig = lambda a: [(a // p ** i) % p for i in range(k)]
        und = lambda d: sum(c * p ** i for i, c in enumerate(d))
        s.addt = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(s.n)] for a in range(s.n)]
        s.negt = [und([(-x) % p for x in dig(a)]) for a in range(s.n)]
        def mul(a, b):
            da, db = dig(a), dig(b); prod = [0] * (2 * k)
            for i, x in enumerate(da):
                for j, y in enumerate(db): prod[i + j] = (prod[i + j] + x * y) % p
            if k > 1:
                for i in range(2 * k - 1, k - 1, -1):
                    c = prod[i]
                    if c:
                        for j in range(k + 1): prod[i - k + j] = (prod[i - k + j] - c * mod[j]) % p
            return und(prod[:k])
        s.mult = [[mul(a, b) for b in range(s.n)] for a in range(s.n)]
        s.invt = [0] + [next(b for b in range(1, s.n) if s.mult[a][b] == 1) for a in range(1, s.n)]
    def add(s, a, b): return s.addt[a][b]
    def sub(s, a, b): return s.addt[a][s.negt[b]]
    def mul(s, a, b): return s.mult[a][b]
    def pw(s, a, e):
        r = 1
        for _ in range(e): r = s.mult[r][a]
        return r
    def order(s, a):
        r, e = a, 1
        while r != 1: r = s.mult[r][a]; e += 1
        return e
    def subgroup(s, M): return [a for a in range(1, s.n) if s.pw(a, M) == 1]

def rank_profile(F, rows_by_level, ncols):
    """rows_by_level: list of lists of rows; returns rank after each level (incremental elimination)."""
    piv = {}; out = []
    for rows in rows_by_level:
        for row in rows:
            row = list(row)
            for c in range(ncols):
                if row[c]:
                    if c in piv:
                        pr = piv[c]; f = row[c]
                        row = [F.sub(a, F.mul(f, b)) for a, b in zip(row, pr)]
                    else:
                        iv = F.invt[row[c]]; piv[c] = [F.mul(iv, a) for a in row]; break
        out.append(len(piv))
    return out
def max_min_weight(F, cols, v):
    """cols[j][x] values; largest t such that a function of the span, nonzero as a function, vanishes on wt < t"""
    R = len(cols); levels = [[] for _ in range(v + 1)]
    for x in range(1 << v): levels[wt(x)].append([cols[j][x] for j in range(R)])
    prof = rank_profile(F, levels, R); full = prof[-1]
    t = 0
    while t < v and prof[t] < full: t += 1      # prof[t] = rank on weights <= t ; vanishing on wt <= t possible
    return t, full

# ---------------------------------------------------------------- T1
def t1():
    worst = 0; cases = 0; tight = 0
    for (F, M) in [(GF(3), 2), (GF(7), 3), (GF(5), 4), (GF(7), 2), (GF(2, [1, 1, 1]), 3), (GF(7), 6)]:
        Gam = F.subgroup(M); assert len(Gam) == M
        for v, R, c in [(8, 8, 0), (8, 16, 0), (9, 32, 0), (8, 12, 1), (8, 16, 2), (9, 24, 1), (7, 40, 0), (9, 6, 3)]:
            for mode in range(3):
                cols = []
                for j in range(R):
                    E = set(rng.sample(range(v), c))
                    if mode == 1:   # low-support characters times exceptional x_i factors: close to ANDs
                        sup = set(rng.sample(range(v), min(v, c + 1 + int(log(R, 2)))))
                    fac = []
                    for i in range(v):
                        if i in E: fac.append((0, 1) if mode else (rng.randrange(F.n), rng.randrange(F.n)))
                        elif mode == 1 and i not in sup: fac.append((1, 1))
                        elif mode == 2 and i >= c + int(log(R, M)) + 1: fac.append((1, 1))
                        else: fac.append((1, rng.choice(Gam)))
                    col = []
                    for x in range(1 << v):
                        a = 1
                        for i in range(v): a = F.mult[a][fac[i][x >> i & 1]]
                        col.append(a)
                    cols.append(col)
                t, full = max_min_weight(F, cols, v)
                if full == 0: continue
                bound = c + log(R) / log(M / (M - 1))
                assert t <= bound + 1e-9, (F.n, M, v, R, c, mode, t, bound)
                worst = max(worst, t / max(bound, 1e-9)); cases += 1
    # tightness: all 2^t characters with values +-1 over F_3 span AND_t (M = 2, c = 0, R = 2^t)
    F = GF(3); v = 6
    cols = [[1 if wt(x & S) % 2 == 0 else 2 for x in range(1 << v)] for S in range(1 << v)]
    t, _ = max_min_weight(F, cols, v); assert t == v
    # exceptions cannot be dropped: AND_v is one term with c = v
    return cases, worst
c1, w1 = t1()
print("T1 Lemma A adversarial (max over the span, exact ranks): families", c1, " max (largest min weight)/(bound) =",
      round(w1, 3), "<= 1; tight example AND_6 from 64 sign characters over F_3: min weight 6 = log2 64")

# ---------------------------------------------------------------- T2
def polymul_trunc(a, b, Q, q):
    out = [0] * Q
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j < Q: out[i + j] = (out[i + j] + x * y) % q
    return out
def t2():
    v = 5; nid = 0; nterms_max = 0; ncase = 0
    cases = [(2, 2, None, 1), (2, 4, None, 1), (2, 8, None, 1), (2, 6, [1, 1, 1], 3), (2, 12, [1, 1, 1], 3),
             (2, 3, [1, 1, 1], 3), (3, 6, None, 2), (3, 9, None, 1), (3, 2, None, 2), (3, 12, [1, 0, 1], 4),
             (3, 18, None, 2), (5, 10, None, 2), (5, 4, None, 4)]
    for q, m, mod, mp in cases:
        F = GF(q, mod); Q = m // mp; assert Q * mp == m and math.gcd(Q, mp) == 1 and (Q == 1 or Q % q == 0)
        om = 1 if mp == 1 else next(a for a in range(1, F.n) if F.order(a) == mp)
        inv_mp = F.invt[mp % q]
        # alpha[s][j]: indicator of residue s mod Q = sum_j alpha[s][j] binom(., j) mod q
        binm = [[comb(r, j) % q for j in range(Q)] for r in range(Q)]
        assert all(binm[r][r] == 1 and all(binm[r][j] == 0 for j in range(r + 1, Q)) for r in range(Q))
        alpha = []
        for s in range(Q):
            a = [0] * Q
            for r in range(Q):      # forward substitution: sum_j a_j binom(r, j) = delta_{rs}
                a[r] = ((1 if r == s else 0) - sum(a[j] * binm[r][j] for j in range(r))) % q
            alpha.append(a)
        for _ in range(12):
            b = [rng.randrange(m) for _ in range(v)]; c0 = rng.randrange(m)
            A = set(rng.sample(range(m), rng.randint(1, m - 1)))
            # coefficient polynomials C_j(x): dict mask -> list of Q coefficients of T
            onepT = lambda e: [comb(e, j) % q for j in range(Q)]
            poly = {0: onepT(c0 % Q if Q > 1 else 0)}
            for i in range(v):
                d = onepT(b[i] % Q if Q > 1 else 0); d[0] = (d[0] - 1) % q       # (1+T)^b - 1
                new = {}
                for mask, cf in poly.items():
                    new[mask] = [(x + y) % q for x, y in zip(new.get(mask, [0] * Q), cf)]
                    pr = polymul_trunc(cf, d, Q, q)
                    if any(pr): new[mask | 1 << i] = [(x + y) % q for x, y in zip(new.get(mask | 1 << i, [0] * Q), pr)]
                poly = new
            for mask, cf in poly.items():
                for j in range(Q): assert cf[j] == 0 or wt(mask) <= j          # degree of C_j is <= j
            for x in range(1 << v):
                LQ = (c0 % Q) + sum((b[i] % Q) for i in range(v) if x >> i & 1) if Q > 1 else 0
                for j in range(Q):
                    val = sum(cf[j] for mask, cf in poly.items() if mask & x == mask) % q
                    assert val == comb(LQ, j) % q == comb(LQ % Q, j) % q; nid += 1
            # terms: (coefficient in K, monomial mask S, a) ; value = coef * [x_S = 1] * prod_i om^(a b_i x_i)
            terms = []
            for rho in A:
                s, r = rho % Q, rho % mp
                for mask, cf in poly.items():
                    kap = sum(alpha[s][j] * cf[j] for j in range(Q)) % q
                    if not kap: continue
                    assert wt(mask) <= Q - 1
                    for a in range(mp):
                        coef = F.mul(F.mul(kap, inv_mp), F.pw(om, (a * (c0 - r)) % mp if mp > 1 else 0))
                        terms.append((coef, mask, a))
            assert len(terms) <= len(A) * mp * sum(comb(v, j) for j in range(Q)) <= m * mp * (v + 1) ** (Q - 1)
            nterms_max = max(nterms_max, len(terms))
            for x in range(1 << v):
                tot = 0
                for coef, mask, a in terms:
                    if mask & x == mask:
                        e = sum(a * b[i] for i in range(v) if x >> i & 1) % mp if mp > 1 else 0
                        tot = F.add(tot, F.mul(coef, F.pw(om, e)))
                Lx = (c0 + sum(b[i] for i in range(v) if x >> i & 1)) % m
                assert tot == (1 if Lx in A else 0), (q, m, x)
            ncase += 1
    return ncase, nid, nterms_max
n2, id2, tm2 = t2()
print("T2 Lemma B: (q, m) pairs 13, tests", n2, ": expansion equals the indicator on all 32 inputs; binomial identities",
      id2, "; every monomial of degree <= Q - 1; max number of terms", tm2)

# ---------------------------------------------------------------- T3
def t3():
    F = GF(3); out = []
    for (v, S, D, c0) in [(10, 5, 2, 0), (10, 6, 1, 1), (11, 4, 2, 1), (10, 7, 1, 0), (9, 3, 3, 0)]:
        worst = 0
        for _ in range(8):
            gs = []
            for i in range(S):       # P_i over Z_2: cover C, monomials x_C' * (at most one outside variable)
                C = rng.sample(range(v), c0); monos = set()
                for _ in range(3 * v):
                    sub = [u for u in C if rng.randint(0, 1)]
                    o = rng.choice([None] + [u for u in range(v) if u not in C])
                    mk = sum(1 << u for u in sub) | (0 if o is None else 1 << o); monos.add(mk)
                tgt = rng.randint(0, 1)
                gs.append([1 if (sum(1 for mk in monos if mk & x == mk) & 1) == tgt else 0 for x in range(1 << v)])
            cols = []
            for j in range(D + 1):
                for T in itertools.combinations(range(S), j):
                    cols.append([int(all(gs[i][x] for i in T)) for x in range(1 << v)])
            t, full = max_min_weight(F, cols, v)
            B = 2 ** c0 * 2; R = sum(comb(S, j) * B ** j for j in range(D + 1)); c = D * c0
            bound = c + log(R) / log(2)
            assert t <= bound + 1e-9 and R <= (1 + S * B) ** (D + 1)
            worst = max(worst, t)
        out.append((v, S, D, c0, worst, round(bound, 2)))
    return out
print("T3 Theorem C, max over all decoders h of degree <= D over F_3 (bottom moduli 2): (v, S, D, c0, largest min weight, bound):",
      t3())

# ---------------------------------------------------------------- T4
def t4():
    res = []
    for (nv, e, t, rho) in [(9, 10, 2, 0.25), (9, 14, 2, 0.125), (10, 12, 3, 0.5), (10, 20, 2, 0.1)]:
        allE = list(itertools.combinations(range(nv), 2)); E = rng.sample(allE, e)
        def matching(Jmask):
            Es = [(a, b) for a, b in E if Jmask >> a & 1 and Jmask >> b & 1]
            def rec(i, used, k):
                if k == 0: return True
                for j in range(i, len(Es)):
                    a, b = Es[j]
                    if not (used >> a & 1 or used >> b & 1) and rec(j + 1, used | 1 << a | 1 << b, k - 1): return True
                return False
            return rec(0, 0, t)
        pr = sum(rho ** wt(J) * (1 - rho) ** (nv - wt(J)) for J in range(1 << nv) if matching(J))
        nmatch = sum(1 for T in itertools.combinations(E, t) if len({x for ed in T for x in ed}) == 2 * t)
        assert pr <= nmatch * rho ** (2 * t) + 1e-12 <= (e * rho * rho) ** t + 1e-12
        res.append((round(pr, 6), round((e * rho * rho) ** t, 6)))
    # restriction: edges of the restricted coefficient polynomial lie in the induced graph; cancellation can remove one
    cnt = 0
    for _ in range(300):
        v = 7; m = rng.choice([2, 3, 4, 6])
        P = {mk: rng.randrange(1, m) for mk in rng.sample(range(1, 1 << v), 10)}
        fixed = rng.sample(range(v), 3); val = {u: rng.randint(0, 1) for u in fixed}; fm = sum(1 << u for u in fixed)
        Pr = {}
        for mk, cf in P.items():
            if all(val[u] for u in fixed if mk >> u & 1):
                Pr[mk & ~fm] = (Pr.get(mk & ~fm, 0) + cf) % m
        edges = lambda poly: {(a, b) for mk, cf in poly.items() if cf for a in range(v) for b in range(a + 1, v)
                              if mk >> a & 1 and mk >> b & 1}
        ind = {(a, b) for (a, b) in edges(P) if not (fm >> a & 1 or fm >> b & 1)}
        assert edges(Pr) <= ind; cnt += 1
    return res, cnt
r4, c4 = t4()
print("T4 Theorem D step 3: (exact Pr[matching number >= t], bound (e rho^2)^t):", r4, "; restriction gives a subgraph of the induced graph:", c4, "cases")

# ---------------------------------------------------------------- T5
def t5(delta0, b, dexp, a0=1, Mgam=3):
    """smallest k with n = 2^k such that (weight bound with constants 1) <= sqrt(u), u = n^(delta0/3), and the
    matching union bound n^b (4 n^(-delta0/3))^t < 1"""
    for k in range(10, 4000):
        n = 2.0 ** k; t = k; u = 2.0 ** (k * delta0 / 3); D = k ** dexp; c0 = 2 * t
        Bt = 2.0 ** min(c0, 1000) * (u + 1) ** a0
        logR = (D + 1) * (math.log(2) * b * k + math.log(2) * c0 + a0 * math.log(u + 1) + 1)
        weight = D * (c0 + a0) + logR / math.log(Mgam / (Mgam - 1))
        union = b * k + t * (2 - k * delta0 / 3)
        if weight <= math.sqrt(u) and union < 0: return k
print("T5 thresholds log2 n (constants 1): delta = 1, b = 2, D = log2 n:", t5(1, 2, 1), "; delta = 1, b = 3, D = (log2 n)^2:",
      t5(1, 3, 2), "; delta = 1/2, b = 3, D = (log2 n)^2:", t5(0.5, 3, 2))

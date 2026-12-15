#!/usr/bin/env python3
"""Second AI audit, run 260: proofs/UNIFORM_SYM_SAMPLING_LOCAL_DIFFERENCES_AND_COUNTING_BARRIER_CHATGPT.md
(ChatGPT round 73).  Standard library only.
V1 Identity (1) and Theorem C end to end: the literal sampler (mask fixed, b uniform, enumeration of I, guess of
   c, lexicographically first z) on random SYM+ instances with negative literals, repeated, disabled and
   contradictory terms and an arbitrary decoder h; exact output distribution; control (wrong baseline).
V2 Theorem D step 3: exact expectation of the number of surviving nonconstant terms under the actual polynomial
   mask over F_8 (all 8^W seeds) and all complements b; control with a polynomial of degree W - 2.
V3 Proposition B, both directions, on random predicates; density 3/4; number of queries.
V4 Theorem D: w_i = expected live incidence; the summation identity of step 3; the mean-value bound; the
   all-subsets boundary control; the density of H_t in Theorem A (counting only).
V5 Asymptotic thresholds of Theorem D with all constants 1.
"""
import random, itertools, math
from fractions import Fraction as Fr
rng = random.Random(7260)

# ---------------------------------------------------------------- instances
def rand_instance(n, m, W, contradictory=True):
    """terms: list of (enabled, dict var -> sign); indexed, repetitions allowed."""
    terms = []
    for _ in range(m):
        w = rng.randint(1, W)
        vs = rng.sample(range(n), w)
        lit = {v: rng.randint(0, 1) for v in vs}
        en = rng.random() < 0.85
        contra = contradictory and rng.random() < 0.1      # x_v and not x_v: discarded by the normalisation
        terms.append((en and not contra, lit))
    if terms and rng.random() < 0.7: terms.append(terms[0])          # a repeated indexed term
    return terms
def C_of(terms, x): return sum(1 for en, lit in terms if en and all(x[v] == s for v, s in lit.items()))

# ---------------------------------------------------------------- V1
def v1():
    cmp_id = 0; runs = 0; ctrl_bad = 0; worst = None
    for trial in range(150):
        n = rng.randint(5, 9); W = rng.randint(1, 4); terms = rand_instance(n, rng.randint(5, 30), W)
        Lbits = max(1, (len(terms)).bit_length())                 # counts lie in [0, 2^L]
        h = [rng.randint(0, 1) for _ in range(2 ** Lbits + 1)]
        F = lambda x: h[C_of(terms, x)]
        J = sorted(rng.sample(range(n), rng.randint(1, n - 1))); u = len(J); comp = [i for i in range(n) if i not in J]
        dist = {}
        for b in itertools.product((0, 1), repeat=len(comp)):
            fixed = dict(zip(comp, b))
            c = 0; I = []
            for en, lit in terms:
                if not en: continue
                if any(v in fixed and fixed[v] != s for v, s in lit.items()): continue    # identically zero
                free = {v: s for v, s in lit.items() if v not in fixed}
                if free: I.append(free)
                else: c += 1
            fiber = []
            for z in itertools.product((0, 1), repeat=u):
                x = [0] * n
                for v, val in fixed.items(): x[v] = val
                for v, val in zip(J, z): x[v] = val
                loc = c + sum(1 for free in I if all(x[v] == s for v, s in free.items()))
                assert loc == C_of(terms, x); cmp_id += 1                        # identity (1)
                fiber.append((z, tuple(x)))
            for guess in range(2 ** (Lbits + 1)):                                 # L + 1 guessed bits
                out = None
                for z, x in fiber:                                                # lexicographic order
                    val = guess + sum(1 for free in I if all(x[v] == s for v, s in free.items()))
                    if val <= 2 ** Lbits and h[val]: out = x; break
                if out is None: out = tuple([0] * n)
                dist[out] = dist.get(out, 0) + Fr(1, 2 ** (len(comp) + Lbits + 1))
                if guess == c and any(F(x) for _, x in fiber):
                    assert F(out) == 1; runs += 1                                 # correct baseline: exact search
                if guess != c and out != tuple([0] * n) and not F(out): ctrl_bad += 1
        assert sum(dist.values()) == 1
        sat = [y for y in dist if F(y)]
        if any(F(list(x)) for x in itertools.product((0, 1), repeat=n)):
            best = max(dist[y] for y in sat)
            assert best >= Fr(1, 2 ** (n - u + Lbits + 1))                          # mass of Theorem C (mask fixed)
            r = best * 2 ** (n - u + Lbits + 1); worst = r if worst is None else min(worst, r)
    print("V1 identity (1):", cmp_id, "comparisons; correct-baseline runs returning a satisfying point:", runs,
          "; best satisfying mass / 2^-(n-u+L+1): min over 150 instances =", worst,
          "; control: wrong baseline returned a non-satisfying point", ctrl_bad, "times")

# ---------------------------------------------------------------- GF(8)
def gf8_mul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1: r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1: r ^= 0b1011 << (i - 3)
    return r
def poly_eval(coef, x):
    r = 0
    for c in reversed(coef): r = gf8_mul(r, x) ^ c
    return r

def v2():
    q = 8; out = []
    for W, deg1, label in ((3, 3, "degree W - 1"), (3, 2, "control: degree W - 2")):
        for thr in (1, 2, 3):                       # rho = thr / 8
            rho = Fr(thr, q); ok = True; nt = 0; maxdev = Fr(0)
            for trial in range(12):
                n = 7; R = sorted(rng.sample(range(n), rng.randint(3, 6)))
                w = rng.randint(1, W); S = rng.sample(range(n), w); lit = {v: rng.randint(0, 1) for v in S}
                if deg1 == 2: S = (R[:3] + [v for v in range(n) if v not in R])[:3]; lit = {v: 1 for v in S}; w = 3
                t = len([v for v in S if v in R])
                tot = Fr(0)
                for coef in itertools.product(range(q), repeat=deg1):
                    J = [v for v in R if poly_eval(coef, v + 1) < thr]   # labels 1..7 distinct, fixed set of rho q values
                    v_ = len([x for x in S if x in J])
                    if v_ > 0: tot += Fr(1, 2 ** (w - v_))               # probability over b, exactly
                exp = tot / q ** deg1
                formula = Fr(1, 2 ** w) * ((1 + rho) ** t - (1 - rho) ** t)
                nt += 1; dev = abs(exp - formula); maxdev = max(maxdev, dev)
                if dev: ok = False
            out.append((label, str(rho), nt, "exact" if ok else "DIFFERS, max deviation %s" % maxdev))
    # the probability over b used above, checked by brute force once
    n = 6; lit = {0: 1, 2: 0, 3: 1, 5: 0}; J = [2, 5]; comp = [i for i in range(n) if i not in J]; cnt = 0
    for b in itertools.product((0, 1), repeat=len(comp)):
        fixed = dict(zip(comp, b))
        if all(fixed[v] == s for v, s in lit.items() if v in fixed): cnt += 1
    assert Fr(cnt, 2 ** len(comp)) == Fr(1, 2 ** (4 - 2))
    print("V2 E_{J,b}[term survives nonconstant] = 2^-w[(1+rho)^t-(1-rho)^t] with the polynomial mask over F_8:")
    for o in out: print("   ", o)

# ---------------------------------------------------------------- V3
def v3():
    tests = 0; maxq = 0
    for L in range(1, 6):
        for _ in range(30):
            Bset = [z for z in itertools.product((0, 1), repeat=L) if rng.random() < rng.random()]
            N = 2 * L + 2                                   # s1, s2, x_(i,0), x_(i,1)
            terms = [(True, {**{0: 1, 1: 1}, **{2 + 2 * i + z[i]: 1 for i in range(L)}}) for z in Bset]
            supports = [frozenset(l) for _, l in terms]
            assert len(set(supports)) == len(supports) and all(len(s) == L + 2 for s in supports)
            ones = [1] * N
            assert C_of(terms, ones) == len(Bset)
            # density of F_q = [C <= q] for q = 0 (the smallest set): exact
            if N <= 12:
                acc = sum(1 for x in itertools.product((0, 1), repeat=N) if C_of(terms, x) <= 0)
                assert Fr(acc, 2 ** N) >= Fr(3, 4)
                assert all(C_of(terms, x) == 0 for x in itertools.product((0, 1), repeat=N) if not (x[0] and x[1]))
            lo, hi, queries = 0, 2 ** L, 0                    # least q with F_q(1^N) = 1 is #B
            while lo < hi:
                mid = (lo + hi) // 2; queries += 1
                if C_of(terms, ones) <= mid: hi = mid
                else: lo = mid + 1
            assert lo == len(Bset) and queries <= L + 1; maxq = max(maxq, queries - L); tests += 1
            # upper direction: C(x) is a count of an address predicate with x hardwired
            x = [rng.randint(0, 1) for _ in range(N)]
            assert C_of(terms, x) == sum(1 for j in range(len(terms)) if all(x[v] == s for v, s in terms[j][1].items()))
    print("V3 Proposition B:", tests, "predicates, L = 1..5: distinct supports of width L + 2, C(1^N) = #B, density >= 3/4,",
          "binary search recovers #B with at most L + 1 queries (max queries - L =", maxq, ")")

# ---------------------------------------------------------------- V4
def v4():
    n_inst = 0
    for trial in range(60):
        n = rng.randint(4, 8); terms = rand_instance(n, rng.randint(5, 25), 4)
        w = [sum(Fr(1, 2 ** len(lit)) for en, lit in terms if en and i in lit) for i in range(n)]
        live = [Fr(0)] * n
        for x in itertools.product((0, 1), repeat=n):
            for en, lit in terms:
                if en and all(x[v] == s for v, s in lit.items()):
                    for i in lit: live[i] += Fr(1, 2 ** n)
        assert w == live
        R = sorted(rng.sample(range(n), rng.randint(1, n)))
        lhs = sum(Fr(len([v for v in lit if v in R]), 2 ** len(lit)) for en, lit in terms if en)
        assert lhs == sum(w[i] for i in R); n_inst += 1
        # 2^W w_i is the number of pairs (j, r), r a W-bit string with first |S_j| bits zero
        Wm = 4
        for i in range(n):
            assert 2 ** Wm * w[i] == sum(2 ** (Wm - len(lit)) for en, lit in terms if en and i in lit)
    worst = 0; fail_at = None
    for t in range(0, 200):
        for num in range(1, 400):
            rho = num / 400 / max(t, 1) * 1.2           # rho t ranges over (0, 1.2]
            if rho >= 1: continue
            val = (1 + rho) ** t - (1 - rho) ** t
            if rho * t <= math.log(2):
                assert val <= 4 * rho * t + 1e-12; worst = max(worst, val / (4 * rho * t) if t else 0)
            elif val > 4 * rho * t and fail_at is None: fail_at = (t, rho)
    n, wd = 9, 3; subs = list(itertools.combinations(range(n), wd))
    for x in itertools.product((0, 1), repeat=n):
        assert sum(1 for s in subs if all(x[v] for v in s)) == math.comb(sum(x), wd)
    inc = sum(Fr(1, 2 ** wd) for s in subs if 0 in s); assert inc == Fr(math.comb(n - 1, wd - 1), 2 ** wd)
    for nn in range(3, 40): assert 2 ** (nn - 2) - 1 < 2 ** nn // 4          # programs of length <= n - 3
    print("V4 w_i = expected live incidence and sum_j t_j 2^-w_j = sum_{i in R} w_i on", n_inst, "instances;",
          "(1+rho)^t-(1-rho)^t <= 4 rho t whenever rho t <= ln 2 (max ratio %.3f), first failure found beyond that at" % worst,
          fail_at, "; all-subsets control C(x) = binom(|x|, w) for n = 9, w = 3; density of H_t > 3/4 for every n >= 3")

# ---------------------------------------------------------------- V5
def v5():
    res = []
    for kappa, a, A, k in ((1.0, 2, 1, 1), (1.0, 3, 1, 1), (0.5, 2, 1, 1), (0.5, 3, 2, 5)):
        x = 2
        while True:
            Lb = x ** a; W = x ** a
            u = 2 ** (kappa * x / 2) / 2            # |J| >= n^(kappa/2) / 2
            s = max(2, W) * (2 * x + 1)             # seed: max(2, W) coefficients of 2 log2 n + 1 bits
            rhoW = W * 2 ** (-kappa * x / 2)        # rho <= n^(-kappa/2)
            if u - s - (Lb + 1) >= k * x and rhoW <= math.log(2): break
            x += 1
        res.append("kappa = %s, a = %d, k = %d: log2 n >= %d" % (kappa, a, k, x))
    print("V5 thresholds (all constants 1) for u - s - (L + 1) >= k log2 n and rho W <= ln 2:", "; ".join(res))

v1(); v2(); v3(); v4(); v5()

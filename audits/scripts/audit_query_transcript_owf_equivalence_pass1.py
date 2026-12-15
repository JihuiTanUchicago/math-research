#!/usr/bin/env python3
"""Audit pass 1 (run 252) of proofs/HARDNESS_MAGNIFICATION_QUERY_TRANSCRIPT_OWF_EQUIVALENCE_CHATGPT.md (round 56).
Standard library only. Exact rational arithmetic except where floating point is stated."""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb
random.seed(56252)

# ---------------- T1: Theorem A on an exact toy class ----------------
def T1():
    """Toy 'circuit class' = all 256 tables on N = 8 addresses. eps = 1/4. For a list R of sampled addresses the
    simultaneous event is: every table has |empirical - true| <= eps/4. On that event the verifier logic is checked
    on every robust transcript (Q, z) with |Q| <= 3 distinct addresses: YES => every consistent witness passes,
    NO => no consistent witness passes."""
    N = 8; eps = Fr(1, 4); tables = list(range(1 << N))
    mean = [Fr(bin(t).count("1"), N) for t in tables]
    def emp(t, R): return Fr(sum(t >> a & 1 for a in R), len(R))
    # a list attaining the simultaneous event: every address the same number of times (empirical = true)
    R = list(range(N)) * 2
    assert all(abs(emp(t, R) - mean[t]) <= eps / 4 for t in tables)
    # restrict the class so that robust transcripts exist: tables of weight <= 2 or >= 6 (means <= 1/4, >= 3/4)
    cls = [t for t in tables if bin(t).count("1") <= 2 or bin(t).count("1") >= 6]
    n_yes = n_no = n_amb = 0
    for qn in range(0, 4):
        for Q in itertools.combinations(range(N), qn):
            for z in itertools.product((0, 1), repeat=qn):
                cons = [t for t in cls if all((t >> a & 1) == b for a, b in zip(Q, z))]
                if not cons: continue
                yes = all(mean[t] >= Fr(1, 2) + eps / 2 for t in cons)
                no = all(mean[t] <= Fr(1, 2) - eps / 2 for t in cons)
                passing = [t for t in cons if emp(t, R) > Fr(1, 2)]
                if yes: assert len(passing) == len(cons); n_yes += 1
                elif no: assert not passing; n_no += 1
                else:
                    n_amb += 1   # outside the robust promise: both a passing and a failing witness may exist
    # a bad list: the simultaneous event fails and the verifier can be fooled on a NO transcript
    Rbad = [0] * 16
    fooled = 0
    for t in cls:
        if mean[t] <= Fr(1, 4) and emp(t, Rbad) > Fr(1, 2): fooled += 1
    # the union-bound constant: 2^(L+1) exp(-R eps^2/8) <= 1/12 with R = ceil(Cc (L+1)/eps^2), Cc = 40
    ok = 0
    for L in (1, 5, 50, 1000, 10 ** 5):
        for e in (0.2, 0.01, 1e-4):
            Rn = math.ceil(40 * (L + 1) / e ** 2)
            assert (L + 1) * math.log(2) - Rn * e ** 2 / 8 <= math.log(1 / 12); ok += 1
    print("T1 Theorem A on a toy class (N = 8, eps = 1/4): verifier correct on %d robust YES and %d robust NO transcripts on the simultaneous event; %d transcripts outside the robust promise; control: with a bad sample list %d NO-side tables pass the YES test; constant C = 40 suffices in %d (L, eps) cases" % (n_yes, n_no, n_amb, fooled, ok))

# ---------------- T2: Section 4, exact means and the statistical bound ----------------
def hyper(H, t, q, j):   # P[j ones among q draws without replacement, t ones among H]
    return Fr(comb(t, j) * comb(H - t, q - j), comb(H, q))

def best_adaptive(H, t0, t1, q):
    """exact optimal success of an adaptive q-query predictor of b against the threshold of a uniformly random
    permutation; by exhaustive recursion over (set of queried addresses, answers); addresses are exchangeable
    but the recursion does not assume it."""
    from functools import lru_cache
    def w(tb, k, j):  # number of ways (up to a common factor) that k distinct queried addresses show j ones
        # P[specific answer pattern with j ones on k addresses] = C(H-k, tb-j)/C(H, tb)
        return Fr(comb(H - k, tb - j), comb(H, tb)) if 0 <= tb - j <= H - k else Fr(0)
    @lru_cache(None)
    def val(queried, ones, left):
        k = bin(queried).count("1")
        p0 = w(t0, k, ones) / 2; p1 = w(t1, k, ones) / 2   # joint weights of (b, pattern)
        best = max(p0, p1)
        if left == 0: return best
        for a in range(H):
            if queried >> a & 1:
                continue   # repeated query: cached answer, no information
            v = val(queried | 1 << a, ones + 1, left - 1) + val(queried | 1 << a, ones, left - 1)
            best = max(best, v)
            break   # all new addresses give the same value; checked separately below
        return best
    return val(0, 0, q)

def best_adaptive_full(H, t0, t1, q):
    """same, but the state is the full pattern (address -> answer) and every next address is tried"""
    from functools import lru_cache
    @lru_cache(None)
    def val(pattern, left):
        k = len(pattern); j = sum(b for _, b in pattern)
        def w(tb): return Fr(comb(H - k, tb - j), comb(H, tb)) if 0 <= tb - j <= H - k else Fr(0)
        best = max(w(t0), w(t1)) / 2
        if left == 0: return best
        used = {a for a, _ in pattern}
        for a in range(H):
            if a in used: continue
            v = sum(val(tuple(sorted(pattern + ((a, b),))), left - 1) for b in (0, 1))
            best = max(best, v)
        return best
    return val((), q)

def T2():
    # exact mean of the threshold of a permutation
    n = 0
    for H in (16, 64):
        for _ in range(20):
            P = list(range(H)); random.shuffle(P)
            for e in (1, 3):
                for b in (0, 1):
                    t = H // 2 + (2 * b - 1) * e
                    assert sum(1 for a in range(H) if P[a] < t) == t; n += 1
    # padded address space: the mean over n-bit addresses equals the mean over the active bits
    H = 16; P = list(range(H)); random.shuffle(P); t = 9
    assert sum(1 for a in range(H * 8) if P[a % H] < t) * H == t * H * 8
    # optimal adaptive success = 1/2 + TV(hypergeometric)/2, and the note's chain of bounds
    rows = []
    for H, e, q in ((6, 1, 3), (8, 1, 4), (8, 2, 3)):
        t0, t1 = H // 2 - e, H // 2 + e
        v = best_adaptive_full(H, t0, t1, q)
        tv = sum(abs(hyper(H, t1, q, j) - hyper(H, t0, q, j)) for j in range(q + 1)) / 2
        assert v == Fr(1, 2) + tv / 2 and v == best_adaptive(H, t0, t1, q)
        rows.append((H, e, q, str(v)))
    worst = 0.0; m = 0
    for H in (2 ** 8, 2 ** 12, 2 ** 16):
        for e in (1, H // 64, H // 16):
            for q in (1, 4, 16, 64):
                if q * (q - 1) > H: continue
                t0, t1 = H // 2 - e, H // 2 + e
                # optimal success = 1/2 + TV(hypergeometric)/2 (confirmed exactly above); floating point here
                def lh(t, j):
                    if j > t or q - j > H - t: return 0.0
                    lc = lambda a, b: math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)
                    return math.exp(lc(t, j) + lc(H - t, q - j) - lc(H, q))
                v = 0.5 + sum(abs(lh(t1, j) - lh(t0, j)) for j in range(q + 1)) / 4
                p0, p1 = t0 / H, t1 / H
                chi2 = (p1 - p0) ** 2 / (p0 * (1 - p0))
                tvbin = sum(abs(comb(q, j) * (p1 ** j * (1 - p1) ** (q - j) - p0 ** j * (1 - p0) ** (q - j))) for j in range(q + 1)) / 2
                assert tvbin <= math.sqrt(q * chi2 / 2) + 1e-12
                bound = 0.5 + 0.5 * math.sqrt(q * chi2 / 2) + q * (q - 1) / (2 * H)
                assert v <= 0.5 + tvbin / 2 + q * (q - 1) / (2 * H) + 1e-9 and v <= bound + 1e-9
                worst = max(worst, (v - 0.5) / (bound - 0.5)); m += 1
    # one uniform query predicts b with probability 1/2 + (p1 - p0)/2 >= 1/2 + eps
    print("T2 Section 4: threshold of a permutation has mean exactly t_b/H (%d cases, also with padding); optimal adaptive success equals 1/2 + TV(hypergeometric)/2 by exhaustive recursion over all strategies: (H, e, q, value) = %s" % (n, rows))
    print("   chain success <= 1/2 + TV(binomial)/2 + q(q-1)/(2H) <= 1/2 + sqrt(q chi2/2)/2 + q(q-1)/(2H): %d parameter triples OK (floating point), max ratio of the true advantage to the final bound %.3f" % (m, worst))

# ---------------- T3: Section 5, inversion gives the label ----------------
def T3():
    N = 8; q0 = 4
    S1 = [t for t in range(1 << N) if bin(t).count("1") >= 7]   # label 1, mean >= 7/8 = 1/2 + eps, eps = 3/8
    S0 = [t for t in range(1 << N) if bin(t).count("1") <= 1]   # label 0
    eps = Fr(3, 8)
    assert all(bin(a ^ b).count("1") >= 2 * eps * N for a in S1 for b in S0)
    Qs = list(itertools.product(range(N), repeat=q0))
    def restr(t, Q): return tuple(t >> a & 1 for a in Q)
    bad = 0; succ_adv = Fr(0); succ_half = Fr(0); p_half = Fr(0)
    tot = Fr(1, 2 * len(S1) * len(Qs))
    pair_ok = 0
    for Q in Qs:
        img1 = {}; img0 = {}
        for t in S1: img1.setdefault(restr(t, Q), []).append(t)
        for t in S0: img0.setdefault(restr(t, Q), []).append(t)
        isbad = bool(set(img1) & set(img0)); bad += isbad
        for b, img, other in ((1, img1, img0), (0, img0, img1)):
            for z, pre in img.items():
                mass = tot * len(pre)
                # adversarial full inverter: always succeeds, returns an opposite-label preimage when one exists
                if z not in other: succ_adv += mass
                # partial inverter: succeeds only when z has even weight (then adversarial), else the algorithm guesses
                if sum(z) % 2 == 0:
                    p_half += mass
                    if z not in other: succ_half += mass
                else:
                    succ_half += mass / 2
    pbad = Fr(bad, len(Qs))
    assert 0 < pbad < Fr(1, 2) and succ_adv >= 1 - pbad and succ_half >= Fr(1, 2) + p_half / 2 - pbad
    # pairwise bound and union bound
    for a in S1:
        for b in S0:
            d = bin(a ^ b).count("1")
            assert Fr(N - d, N) ** q0 <= Fr(1) and float(Fr(N - d, N) ** q0) <= math.exp(-2 * float(eps) * q0); pair_ok += 1
    # control: one unpromised seed in S1 (a weight-2 table), the adversarial inverter returns it
    S1c = S1 + [0b00000001]; broken = Fr(0); totc = Fr(1, len(Qs))
    for Q in Qs:
        z = restr(0b00000001, Q)       # challenge generated from label 0, table 0b1
        if any(restr(t, Q) == z for t in S1c): broken += totc   # a label-1 preimage always exists now
    # union bound arithmetic: 2^(2L) exp(-2 eps q0) <= 2^-lambda with q0 = ceil((L + lambda + 1)/eps)
    ub = 0
    for L in (10, 1000, 10 ** 6):
        for lam in (5, 100, 10 ** 4):
            for e in (0.25, 1e-3, 1e-6):
                q = math.ceil((L + lam + 1) / e)
                assert 2 * L * math.log(2) - 2 * e * q <= -lam * math.log(2); ub += 1
    print("T3 Section 5 on a toy sampler pair (N = 8, tables of weight >= 7 / <= 1, eps = 3/8, q0 = 4, all %d lists Q): Pr[bad Q] = %s; adversarial full inverter: predictor success %s >= 1 - Pr[bad Q]; partial inverter with p = %s: success %s >= 1/2 + p/2 - Pr[bad Q] = %s" % (len(Qs), pbad, succ_adv, p_half, succ_half, Fr(1, 2) + p_half / 2 - pbad))
    print("   pairwise agreement bound exp(-2 eps q0): %d pairs OK; union bound with C = 1: %d (L, lambda, eps) cases OK; control with one unpromised seed: an opposite-label preimage exists for the planted challenge with probability %s over Q" % (pair_ok, ub, broken))

# ---------------- T4: parameter arithmetic ----------------
def T4():
    rows = []
    for k in (1, 2, 3):
        for n in (2 ** 6, 2 ** 10, 2 ** 16):
            s = n ** k; eps = n ** -(k + 2.0)
            L = (s + 1) * math.log2(s + n + 2)
            q0 = (L + n + 1) / eps          # lambda <= n
            rows.append((k, n, "%.2e" % (q0 * eps ** 2)))
            assert q0 * eps ** 2 <= 4 * (k + 1) * math.log2(n) / n ** 2
    # all-length padding: lengths t in [lam^B, (lam+1)^B) all map to lam, and there are polynomially many
    for B in (2, 3, 5):
        for lam in (2, 7, 30):
            for t in (lam ** B, (lam + 1) ** B - 1):
                l = int(round(t ** (1.0 / B)))
                while l ** B > t: l -= 1
                while (l + 1) ** B <= t: l += 1
                assert l == lam
    print("T4 q0 eps^2 -> 0: (k, n, q0 eps^2) =", rows, "; floor(t^(1/B)) = lambda exactly on [lambda^B, (lambda+1)^B)")

T1(); T2(); T3(); T4()
print("ALL TESTS PASSED")

#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_KT_TALLY_HIERARCHY_EXTRACTION_CHATGPT.md
(ChatGPT round 49).  Standard library only.
Run: python3 audits/scripts/audit_kt_tally_hierarchy_extraction_pass1.py

S1  Section 2: a length M with v_2(M) = e in every dyadic interval [2^(m-1), 2^m), m >= e + 1.
S2  Theorem A: first falsely answered YES query on the all-YES path (random adaptive reductions).
S3  Theorem A: packed function G(v, j, a) and the restriction to one query table; field widths.
S4  Theorem B: majority over seeds, a seed whose real and fake runs differ; time exponent.
S5  Theorem A and C: the exponent arithmetic with explicit constants (thresholds found numerically).
"""
import math, random, itertools
random.seed(49)
v2 = lambda M: (M & -M).bit_length() - 1


def S1():
    for e in range(0, 12):
        for m in range(1, 26):
            ex = any(v2(M) == e for M in range(1 << (m - 1), min(1 << m, (1 << (m - 1)) + (1 << (e + 2)))))
            ex_full = ex if m > 14 else any(v2(M) == e for M in range(1 << (m - 1), 1 << m))
            assert ex_full == (m >= e + 1), (e, m)
    print("S1 v_2(M) = e has a solution in [2^(m-1), 2^m) exactly for m >= e + 1 (e < 12, m <= 25)")


def S2():
    # a reduction = deterministic function of the answer history: next query (index into a pool) or output
    # realised as a random adaptive tree given by a seeded hash of the history
    cnt = 0; diff = 0
    for trial in range(20000):
        pool = 12; depth = random.randint(1, 7)
        truth = [random.random() < 0.6 for _ in range(pool)]      # true oracle answers (YES = True)
        salt = random.getrandbits(40)
        def nxt(hist):
            r = random.Random(hash((salt, hist)))
            if len(hist) >= depth:
                return ("out", r.getrandbits(1))
            return ("q", r.randrange(pool))
        def run(answer):
            hist = (); qs = []
            while True:
                k, v = nxt(hist)
                if k == "out":
                    return v, qs
                qs.append(v); hist += ((v, answer(v)),)
        out_true, q_true = run(lambda q: truth[q])
        out_yes, q_yes = run(lambda q: True)
        cnt += 1
        if out_true != out_yes:
            diff += 1
            i = next(i for i, q in enumerate(q_yes) if not truth[q])       # must exist
            assert q_yes[:i + 1] == q_true[:i + 1]                        # correctly reached
            assert all(truth[q] for q in q_yes[:i])
        else:
            # no conclusion; the paths may still differ
            pass
    print("S2 %d random adaptive reductions, %d with all-YES output different from the true output: in each the first NO instance on the all-YES path is reached with all earlier answers correct" % (cnt, diff))


def S3():
    # toy packing: m bits for v, K0*m for j and for a
    m, K0 = 3, 2
    tables = {}
    for M in range(1 << (m - 1), 1 << m):
        tables[M] = [[random.getrandbits(1) for _ in range(1 << random.randint(0, K0 * m - 1))] for _ in range(random.randint(1, 5))]
    def G(v, j, a):
        if v not in tables or j >= len(tables[v]) or a >= len(tables[v][j]):
            return 0
        return tables[v][j][a]
    for M, ts in tables.items():
        for j, T in enumerate(ts):
            r = len(T).bit_length() - 1
            assert [G(M, j, a) for a in range(1 << r)] == T               # restriction, high address bits zero
    print("S3 restriction of the packed function to (v, j, high address bits = 0) is the query table (toy, all tables)")
    # widths: number of queries and query length <= c M^2 < 2^(K0 m), r <= D m < K0 m, with K0 = max(D,2)+3
    for D in [1, 2, 3, 7]:
        K0 = max(D, 2) + 3
        for c in [1, 10, 1000, 10 ** 6]:
            m0 = next(m for m in range(1, 400) if all(c * (2 ** mm) ** 2 < 2 ** (K0 * mm) for mm in range(m, m + 50)))
            assert K0 * m0 > D * m0
            print("   D=%d K0=%d c=%d: c M^2 < 2^(K0 m) for all m >= %d" % (D, K0, c, m0)) if c in (1, 10 ** 6) else None


def S4():
    for S in range(1, 200):
        for w in range(0, S // 3 + 1):                 # true-oracle runs wrong on at most S/3 seeds
            f = (S + 1) // 2                           # fake runs wrong on at least half of the seeds
            assert f - w > 0
    # simulation with explicit outputs
    for _ in range(5000):
        S = random.randint(1, 40); ans = random.getrandbits(1)
        w = random.randint(0, S // 3)
        true_out = [1 - ans] * w + [ans] * (S - w); random.shuffle(true_out)
        fake_out = [random.getrandbits(1) for _ in range(S)]
        ones = sum(fake_out); maj = 1 if 2 * ones > S else 0     # tie -> 0 (fixed tie-break)
        if maj != ans:
            assert any(a != b for a, b in zip(true_out, fake_out))
    print("S4 if the majority of the fake runs is wrong and at most a third of the real runs are wrong, some seed has different real and fake outputs (all S < 200; 5000 simulations)")
    print("   time of the seed enumeration: M^(1 + kappa + o(1)); below the clock M^3 for every fixed kappa < 2 (the note asks kappa < 1)")


def S5():
    # Theorem A: CC(T) >= (p/K)^(1/d) - r - 2 with p >= 2^sqrt(alpha m'), m' = log2 M >= m - 1, r <= D m
    for K, d, alpha, D in [(2, 2, 0.5, 2), (10, 3, 0.1, 5), (100, 6, 0.01, 10)]:
        g0 = math.sqrt(alpha) / (2 * d)
        def f(m):       # log domain: log2 of (p/K)^(1/d) against log2 of (2^(g0 sqrt m) + D m + 2) <= max + 1
            lhs = (math.sqrt(alpha * (m - 1)) - math.log2(K)) / d
            return lhs > max(g0 * math.sqrt(m), math.log2(D * m + 2)) + 1
        ms = [m for m in itertools.chain(range(2, 3000), (int(1.01 ** i) for i in range(800, 4000))) if not f(m)]
        print("S5a K=%d d=%d alpha=%g D=%d: (p/K)^(1/d) - Dm - 2 > 2^(gamma0 sqrt m) with gamma0 = sqrt(alpha)/(2d) = %.4f for all tested m > %d" % (K, d, alpha, D, g0, max(ms) if ms else 1))
    # N poly(p(N)) = N^(1+o(1)): c * sqrt(log N)/log N -> 0
    for c in [1, 5, 20]:
        print("S5b p(N)^%d = N^x with x = %s for log2 N = 10^2, 10^4, 10^6" % (c, ["%.3f" % (c * math.ceil(math.sqrt(L)) / L) for L in (100, 10 ** 4, 10 ** 6)]))
    # Theorem C (i) -> (ii): K (2^(g' n^b) + n + 2)^d < 2^(g m^b), m = floor(n/B), g' = g/(2 d B^b)
    for K, d, C, g, b in [(2, 2, 1, 1.0, 1.0), (10, 3, 2, 0.5, 0.5), (100, 6, 3, 0.1, 0.25)]:
        B = C + 3; gp = g / (2 * d * B ** b)
        def ok(n):
            m = n // B
            lhs = math.log2(K) + d * (max(gp * n ** b, math.log2(n + 2)) + 1)     # log2 of K (2 max)^d, an upper bound
            return lhs < g * m ** b
        bad = [n for n in itertools.chain(range(B, 5000), (int(1.01 ** i) for i in range(900, 6000))) if not ok(n)]
        # time: 2^m 2^(C m) m^5 <= 2^n
        tb = [n for n in range(B, 20000) if (C + 1) * (n // B) + 5 * math.log2(max(n // B, 2)) > n]
        print("S5c K=%d d=%d C=%d gamma=%g beta=%g, B=%d, gamma' = gamma/(2 d B^beta) = %.5f: contradiction inequality holds for all tested n > %d; table time 2^((C+1)m) m^5 <= 2^n for n > %d"
              % (K, d, C, g, b, B, gp, max(bad) if bad else B, max(tb) if tb else B))
    # (ii) -> (i): CC >= (KT/K)^(1/d) - n - 2 > 2^(g' n^b / (2d))
    for K, d, gp, b in [(2, 2, 1.0, 1.0), (10, 3, 0.5, 0.5), (100, 6, 0.1, 0.25)]:
        f = lambda n: (gp * n ** b - math.log2(K)) / d > math.log2(2 ** (gp * n ** b / (2 * d)) + n + 2) if gp * n ** b < 900 else True
        bad = [n for n in itertools.chain(range(1, 5000), (int(1.01 ** i) for i in range(900, 3000))) if not f(n)]
        print("S5d K=%d d=%d gamma'=%g beta=%g: (KT/K)^(1/d) - n - 2 > 2^(gamma' n^beta/(2d)) for all tested n > %d" % (K, d, gp, b, max(bad) if bad else 0))
    # padded table: T_N(x) = h(low m bits); restriction to one block is h
    n, m = 9, 3
    h = [random.getrandbits(1) for _ in range(1 << m)]
    T = h * (1 << (n - m))
    assert all(T[x] == h[x & ((1 << m) - 1)] for x in range(1 << n)) and T[: 1 << m] == h
    print("S5e repeated block: T_N(x) = h(x mod 2^m), first block equals h")


if __name__ == "__main__":
    S1(); S2(); S3(); S4(); S5()
    print("ALL TESTS PASSED")

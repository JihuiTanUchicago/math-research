# Auditor script (run 59) for proofs/CLIQUE_THRESHOLD_DEPTH2_CLAUDE.md Sections 12 to 17 (rounds 1102 to 1107; R248 to R251).
# Standard library only; independent of experiments/s31.
# Modes:
#   const   Section 12: normalised constants of the R245 / R246 Clique corollaries, thresholds, and the limit k -> infinity
#   two     Lemma A'' (R248): EXACT Pr_R[g|R depends on both live variables] for k = 2, integer weights with few distinct
#           values (live positions grouped by weight class; big-integer generating functions), maximised over all
#           thresholds, against the intermediate bound of the proof and the final bound 3(k+1)sqrt(k) f^(3/2)/L^2
#   brute   Lemma A'' for k = 3, L <= 4 by complete enumeration (general definition of "depends on >= 2 live variables")
#   eps     R249: the stated bounds are implied by the derived ones; eps range (Section 15)
#   count   R250 / R251: constant terms of the counting inequality in the two circuit models; c = 24; the auditor's
#           supplement (s >= sqrt(L)/(12(k+1)) in the layered model)
#   stair   Section 17: identity Pr = I(f)/L by brute force; staircase circuit evaluated as a circuit, L <= 14
import sys, math, itertools, random
from fractions import Fraction

def lg(x): return math.log2(x) if x < 2 ** 1000 else (x.bit_length() - 1) + math.log2(x >> (x.bit_length() - 53)) - 52

def mode_const():
    rows = []
    for k in range(20, 4001, 2):
        T = 2 ** k; r = 2 ** (k // 2); L = r // k
        N = 2 * r + k * (2 * L + 1); M = N * (N - 1) // 2
        num = T - 2 * (k + 1) ** 2
        g = 0.5 * lg(L) + lg(num) - math.log2(6 * k ** 2 * (k + 1) ** 2)
        w = lg(L) + lg(num) - math.log2(6) - 1.5 * math.log2(k) - 2 * math.log2(k + 1)
        w2 = 1.5 * lg(L) + lg(T - 2 * (k + 1) ** 2 - 2 * k * k * (k + 1)) - math.log2(6 * k ** 2 * (k + 1) ** 2)
        lN = lg(N)
        rows.append((k, lN, g + 4.5 * math.log2(lN) - 2.5 * lN, w + 4.5 * math.log2(lN) - 3 * lN,
                     w2 + 5.5 * math.log2(lN) - 3.5 * lN, g - lN, g - lg(M), w - lg(M), w2 - lg(M)))
    sel = [r for r in rows if r[0] <= 1000]
    print("k in [20,1000] even: min log2 c_g = %.3f, min log2 c_w(R246) = %.3f, min log2 c_w(R248, N^3.5/log^5.5) = %.3f"
          % (min(r[2] for r in sel), min(r[3] for r in sel), min(r[4] for r in sel)))
    print("k = 1000, 2000, 4000: log2 c_g =", ["%.3f" % r[2] for r in rows if r[0] in (1000, 2000, 4000)],
          "; limit = -4.5 - log2(192) = %.3f" % (-4.5 - math.log2(192)))
    for name, idx in (("gate bound > N", 5), ("gate bound > M", 6), ("R246 wire bound > M", 7), ("R248 wire bound > M", 8)):
        f = next(r for r in rows if r[idx] > 0); print("%s first at k = %d (log2 N = %.1f)" % (name, f[0], f[1]))

def bounds_two(k, L, f):                       # f = support sizes per block
    def inner(fi): return Fraction(0) if fi == 0 else sum(min(1.0, (k + 1) / math.sqrt(p - 1)) if p > 1 else 1.0 for p in range(1, fi + 1)) / L
    inter = sum(f[j] / L * inner(f[i]) for i in range(k) for j in range(k) if j != i)
    return float(inter), 3 * (k + 1) * math.sqrt(k) * sum(f) ** 1.5 / L ** 2

def exact_two(cnt):
    """k = 2. cnt[i] = dict weight -> multiplicity in block i (weight 0 allowed). Exact max over thresholds of
    Pr_R[g|R depends on z_1 and z_2], g = [sum v a >= theta]."""
    L = sum(cnt[0].values()); assert L == sum(cnt[1].values())
    tot = sum(w * n for c in cnt for w, n in c.items()); B = 2 * L + 2; mask = (1 << B) - 1
    acc = [0] * (tot + 3)
    for a, na in cnt[0].items():
        if a == 0: continue
        for b, nb in cnt[1].items():
            if b == 0: continue
            gf = 1
            for i, live in ((0, a), (1, b)):
                for w, n in cnt[i].items():
                    gf *= (1 + (1 << (B * w))) ** (n - (1 if w == live else 0))
            pre = [0]
            for s in range(tot + 1): pre.append(pre[-1] + ((gf >> (B * s)) & mask))
            lo_, hi_ = min(a, b), max(a, b)
            def rng(x, y):                     # number of fixed assignments with x <= S < y
                x = max(x, 0); y = min(max(y, 0), tot + 1); return pre[y] - pre[x] if y > x else 0
            for th in range(1, tot + 2):       # depends on both iff theta - S in (0, min] u (max, a + b]
                acc[th] += na * nb * (rng(th - lo_, th) + rng(th - a - b, th - hi_))
    return Fraction(max(acc), L * L * 2 ** (2 * (L - 1)))

def mode_two():
    worst = 0.0
    for L in (16, 64, 256, 1024):
        fams = {
            'majority (all 1)': [{1: L}, {1: L}],
            'weights 1,2,3 equal parts': [{1: L // 4, 2: L // 4, 3: L // 2}, {1: L // 2, 2: L // 4, 3: L // 4}],
            'heavy block 1 (7) / light block 2 (1)': [{7: L}, {1: L}],
            'two-level 1 and 5': [{1: L // 2, 5: L // 2}, {1: L // 2, 5: L // 2}],
            'sparse: f = L/4 each': [{1: L // 4, 0: L - L // 4}, {1: L // 4, 0: L - L // 4}],
            'sparse: f1 = L, f2 = 2': [{1: L}, {3: 2, 0: L - 2}],
            'sparse: f1 = 2, f2 = 2': [{1: 2, 0: L - 2}, {1: 2, 0: L - 2}],
        }
        for name, cnt in fams.items():
            p = float(exact_two(cnt)); f = [L - c.get(0, 0) for c in cnt]
            inter, fin = bounds_two(2, L, f)
            assert p <= inter + 1e-12 and inter <= fin + 1e-12, (L, name, p, inter, fin)
            worst = max(worst, p / inter)
            print("L=%4d %-38s exact max_theta Pr = %.5f  intermediate bound = %.4f  final bound = %.4f  Pr*sqrt(L) = %.3f"
                  % (L, name, p, inter, fin, p * math.sqrt(L)))
    print("two: exact probability <= intermediate bound <= final bound in all cases; max ratio exact/intermediate = %.3f" % worst)

def mode_brute():
    rnd = random.Random(59); k = 3; worst = 0.0; n = 0
    for L in (3, 4):
        for trial in range(14):
            v = [[rnd.choice((0, 0, 1, 1, 2, 3)) for _ in range(L)] for _ in range(k)]
            if trial == 0: v = [[1] * L for _ in range(k)]
            if trial == 1: v = [[1] + [0] * (L - 1), [1] + [0] * (L - 1), [1] * L]
            tot = sum(map(sum, v)); best = 0
            for th in range(1, tot + 1):
                c = 0
                for live in itertools.product(range(L), repeat=k):
                    lw = [v[i][live[i]] for i in range(k)]
                    if sum(1 for x in lw if x) < 2: continue
                    fixed = [v[i][j] for i in range(k) for j in range(L) if j != live[i]]
                    for bits in itertools.product((0, 1), repeat=len(fixed)):
                        S = sum(w for w, b in zip(fixed, bits) if b)
                        val = {z: S + sum(w for w, b in zip(lw, z) if b) >= th for z in itertools.product((0, 1), repeat=k)}
                        dep = sum(1 for i in range(k) if any(val[z] != val[z[:i] + (1 - z[i],) + z[i + 1:]] for z in val))
                        if dep >= 2: c += 1
                best = max(best, c)
            p = best / (L ** k * 2 ** (k * (L - 1))); f = [sum(1 for x in b if x) for b in v]
            inter, fin = bounds_two(k, L, f)
            assert p <= inter + 1e-12, (v, p, inter); n += 1
            if inter > 0: worst = max(worst, p / inter)
    print("brute: k = 3, L = 3, 4, %d weight vectors, all thresholds: exact Pr[depends on >= 2 live] <= intermediate bound; max ratio %.3f" % (n, worst))

def mode_eps():
    bad = 0; n = 0
    for k in (2, 4, 10, 20, 40, 80):
        T = 2.0 ** k
        for e in (1.0, 0.5, 0.1, 1e-2, 1e-4, 1e-8):
            for L in (1, 16, 4096, 2.0 ** (k // 2)):
                # derived: (12 s k(k+1)/(eps sqrt L)) (k^2+k) >= eps^2 T/(8 ln 2) - k^2 - 1 - log2(4/eps)
                der_s = e * math.sqrt(L) * (e * e * T / (8 * math.log(2)) - k * k - 1 - math.log2(4 / e)) / (12 * k * k * (k + 1) ** 2)
                st_s = e ** 3 * math.sqrt(L) * (T / (8 * math.log(2)) - 4 * e ** -2 * ((k + 1) ** 2 + math.log2(8 / e))) / (12 * k * k * (k + 1) ** 2)
                der_w = e * L ** 1.5 * (e * e * T / (8 * math.log(2)) - k * k - 1 - math.log2(4 / e) - 2 * k * (k * k + k)) / (12 * k * k * (k + 1) ** 2)
                st_w = e ** 3 * L ** 1.5 * (T / (8 * math.log(2)) - 4 * e ** -2 * ((k + 1) ** 2 + 2 * k * k * (k + 1) + math.log2(8 / e))) / (12 * k * k * (k + 1) ** 2)
                n += 2; bad += (st_s > der_s * (1 + 1e-12) and st_s > 0) + (st_w > der_w * (1 + 1e-12) and st_w > 0)
    print("eps: stated R249 bound <= bound derived by the auditor in %d of %d cases" % (n - bad, n))
    for k in (20, 40, 80, 160):
        lo, hi = 0.0, 1.0
        for _ in range(200):
            m = (lo + hi) / 2
            if 2.0 ** k / (8 * math.log(2)) > 4 * m ** -2 * ((k + 1) ** 2 + math.log2(8 / m)): hi = m
            else: lo = m
        print("  k = %3d: stated gate bound positive for eps > %.3g = %.1f / sqrt(T) = %.2f k / sqrt(T)" % (k, hi, hi * 2 ** (k / 2), hi * 2 ** (k / 2) / k))

def mode_count():
    print("constant term of the R250 counting inequality (everything not multiplied by S), k = 20:")
    for t in (1, 100, 10 ** 4):
        k = 20
        print("  t = %5d: middle gates read bottom gates only: (k+1)t + k^2 + 2 = %d; displayed (k+1)(t+k+2)+2 = %d; "
              "middle gates also read inputs (the count of the Observation and of the proof): t(k^2+k+1) + k^2 + 2 = %d"
              % (t, (k + 1) * t + k * k + 2, (k + 1) * (t + k + 2) + 2, t * (k * k + k + 1) + k * k + 2))
    # c = 24: layered inequality 6 s k(k+1)(k^2 + k(t+1))/sqrt(L) + (k+1)(t+k+2) + 2 >= T and T >= 4(k+1)(t+k+2)
    worst = 0.0
    for k in range(3, 61):
        T = 2 ** k
        for t in [0, 1, 2, 5, k, 3 * k] + [2 ** j for j in range(3, k)]:
            if T < 4 * (k + 1) * (t + k + 2): continue
            smin_over_sqrtL = (T - (k + 1) * (t + k + 2) - 2) / (6 * k * (k + 1) * (k * k + k * (t + 1)))
            worst = max(worst, (T / (24 * k ** 4)) / (smin_over_sqrtL * max(k, t)))
    print("c = 24: max over 3 <= k <= 60 and t of [T sqrt(L)/(24 k^4)] / [s_min * max(k, t)] = %.3f (<= 1 required)" % worst)
    # supplement: S k^2 + k 2^S + k^2 + 2 >= T forces S >= k/2 for k >= 10
    ok = [k for k in range(2, 300) if all(S * k * k + k * 2 ** S + k * k + 2 < 2 ** k for S in range(0, (k + 1) // 2) if 2 * S < k)]
    print("supplement: 'S k^2 + k 2^S + k^2 + 2 >= 2^k implies S >= k/2' holds for k in", [k for k in range(2, 300) if k not in ok] and
          "all k in [2, 300) except %s" % [k for k in range(2, 300) if k not in ok])
    # R251: the three terms
    print("R251: (I) a s (k^2+k) + a^2 k s W' + a W' (k^2+k+1) + k^2 + 2 >= T with a = 12k(k+1)/sqrt(L); s = 0 leaves "
          "W' >= (T - k^2 - 2) sqrt(L) / (12 k (k+1)(k^2+k+1)): the stated dichotomy omits this branch")

def mode_stair():
    rnd = random.Random(7)
    for L in (3, 5, 8):                        # identity Pr_R[f|R non-constant] = I(f)/L
        for _ in range(20):
            f = [rnd.randint(0, 1) for _ in range(2 ** L)]
            inf = sum(f[x] != f[x ^ (1 << j)] for x in range(2 ** L) for j in range(L))
            nonc = sum(f[x] != f[x | (1 << j)] for j in range(L) for x in range(2 ** L) if not x >> j & 1)
            assert Fraction(nonc, L * 2 ** (L - 1)) == Fraction(inf, 2 ** L) / L
    print("stair: Pr_R[f|R non-constant] = I(f)/L confirmed on 60 random functions (L = 3, 5, 8)")
    for L in (6, 10, 14):
        for m in (1, 2, 3, int(math.sqrt(L)), L + 1):
            cs = list(range(L + 1)) if m == L + 1 else [L // 2 - m // 2 + r for r in range(m)]
            mid = lambda sm: sum((-1) ** r * (sm >= c) for r, c in enumerate(cs)) >= 0.5
            nonc = sum(math.comb(L - 1, S) for S in range(L) if mid(S) != mid(S + 1))
            form = sum(math.comb(L - 1, c - 1) for c in cs if 1 <= c <= L)
            assert nonc == form, (L, m)
    print("stair: the middle gate [sum_r (-1)^r b_r >= 1/2] (r from 0) is non-constant iff S + 1 is a level: confirmed, L = 6, 10, 14")
    for L in (64, 256, 1024, 4096):
        pm = lambda s: math.comb(L - 1, s) / 2 ** (L - 1)
        m = int(math.sqrt(L)); cs = [L // 2 - m // 2 + r for r in range(m)]
        print("  L = %4d: single bottom gate %.4f; m = sqrt(L): middle %.4f, ratio to m * bottom %.3f; m = 4 sqrt(L): middle %.4f"
              % (L, pm(L // 2 - 1), sum(pm(c - 1) for c in cs), sum(pm(c - 1) for c in cs) / (m * max(pm(c - 1) for c in cs)),
                 sum(pm(c - 1) for c in [L // 2 - 2 * m + r for r in range(4 * m)])))

if __name__ == '__main__':
    {'const': mode_const, 'two': mode_two, 'brute': mode_brute, 'eps': mode_eps, 'count': mode_count, 'stair': mode_stair}[sys.argv[1]]()

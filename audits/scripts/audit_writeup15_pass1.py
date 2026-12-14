#!/usr/bin/env python3
"""Audit run 218: write-up Section 15 (R642 TYPE lemma, R644 BOOTSTRAP, R645 thresholds, R646 PLANTED-REDUCTION).
New code, standard library only.  Usage: python3 audits/scripts/audit_writeup15_pass1.py
"""
import itertools, random, math
from fractions import Fraction
random.seed(218)

# ---------- T1: TYPE lemma (R642 (2)) ----------
def det2(rows):                      # determinant over F2 of a list of bitmask rows (square)
    rows = list(rows); n = len(rows)
    for col in range(n):
        piv = next((i for i in range(col, n) if rows[i] >> col & 1), None)
        if piv is None: return 0
        rows[col], rows[piv] = rows[piv], rows[col]
        for i in range(n):
            if i != col and rows[i] >> col & 1: rows[i] ^= rows[col]
    return 1
def T1():
    fails = 0; indep_pairs = 0; via_minor = 0
    for v in range(64):
        for w in range(64):
            v5, w5 = v >> 1, w >> 1          # coordinates 1..5
            want = int(v5 != 0 and w5 != 0 and v5 != w5)
            got = 0
            for (i, j, k1) in itertools.permutations(range(1, 6), 3):
                d = det2([1 << i, 1 << k1, 1 << j, 1, v, w])
                rest = [c for c in range(1, 6) if c not in (i, j, k1)]
                a, b = rest
                minor = ((v >> a & 1) & (w >> b & 1)) ^ ((v >> b & 1) & (w >> a & 1))
                via_minor += (d != minor)
                got |= d
            fails += (got != want); indep_pairs += want
    print("T1 TYPE lemma: 4096 pairs (v,w), failures", fails, "| det != 2x2 minor on the two remaining coordinates:", via_minor,
          "| pairs with a nonzero cofactor:", indep_pairs, "(= 64*64*(31*30)/(32*32) =", 4 * 31 * 30, ")")

# ---------- T2: thresholds of S6 Section 10 item 3 ----------
def T2():
    cls = 1.1 / 31
    print("T2 thresholds: largest type class fraction 1.1/31 = %.4f; a set Delta of fraction beta has a second class with"
          " at least (beta - 1.1/31)/30 of C1: beta = 0.08 -> %.5f, beta = 0.04 -> %.5f" % (cls, (0.08 - cls) / 30, (0.04 - cls) / 30))
    for p in (0.5, 0.2, 0.1, 0.081, 0.05, 0.04):
        out = []
        for beta in (0.08, 0.04):
            if beta < p:
                D = beta * math.log(beta / p) + (1 - beta) * math.log((1 - beta) / (1 - p))
                out.append("beta=%.2f: D(beta,p)=%.5f" % (beta, D))
            else: out.append("beta=%.2f: not < p" % beta)
        print("   p = %.3f  " % p + "; ".join(out))
    # exact TWO-TYPES with the quantitative form: class sizes <= M, |Delta| > M + (t-1)(g-1) => two classes with >= g points
    bad = 0; cases = 0
    for t in (3, 4):
        for sizes in itertools.product(range(0, 5), repeat=t):
            for g in (1, 2):
                M = 4
                tot = sum(sizes)
                if tot > M + (t - 1) * (g - 1) and max(sizes) <= M:
                    cases += 1
                    bad += (sum(1 for x in sizes if x >= g) < 2)
    print("   quantitative TWO-TYPES (intersection profiles, t = 3, 4, class size <= 4):", cases, "cases, failures", bad)

# ---------- T3: R644 (i)-(iv) on trilinear forms ----------
def bias_table(T, N):
    """B[S] = P_{y,z in F2^S}(T(e_g,y,z) = 0 for all g in S); T = list of N matrices (list of N row bitmasks)."""
    B = {}
    for S in range(1 << N):
        subs = [m for m in range(1 << N) if m & ~S == 0]
        cnt = 0
        gs = [g for g in range(N) if S >> g & 1]
        for y in subs:
            # rows r_g = y^T T_g  (bitmask over z)
            rg = []
            for g in gs:
                r = 0
                for j in range(N):
                    if y >> j & 1: r ^= T[g][j]
                rg.append(r & S)
            for z in subs:
                if all(bin(r & z).count("1") % 2 == 0 for r in rg): cnt += 1
        B[S] = Fraction(cnt, len(subs) ** 2)
    return B
def f_q(B, N, q, base=None):
    base = (1 << N) - 1 if base is None else base
    tot = Fraction(0)
    k = bin(base).count("1")
    for S in range(1 << N):
        if S & ~base: continue
        s = bin(S).count("1")
        tot += q ** s * (1 - q) ** (k - s) * B[S]
    return tot
def T3():
    stats = dict(forms=0, mono=0, dele=0, tower=0, boot=0, boot_cases=0, del_sharp=0)
    minratio = 9
    for N, trials in ((3, 60), (4, 40)):
        for t in range(trials):
            dens = random.choice((0.15, 0.3, 0.5))
            T = [[sum((random.random() < dens) << k for k in range(N)) for j in range(N)] for g in range(N)]
            if t == 0: T = [[(1 << 2) if (g == 0 and j == 1) else 0 for j in range(N)] for g in range(N)]   # monomial x0 y1 z2
            if t == 1: T = [[(1 << g) if j == g else 0 for j in range(N)] for g in range(N)]                 # diagonal
            B = bias_table(T, N); stats["forms"] += 1
            full = (1 << N) - 1
            for S in range(1 << N):
                for v in range(N):
                    if S >> v & 1:
                        S0 = S & ~(1 << v)
                        stats["mono"] += (B[S0] < B[S])            # a(S0) <= a(S)  <=>  B(S0) >= B(S)
                        stats["dele"] += (B[S0] > 8 * B[S])        # a(S0) >= a(S) - 3
                        stats["del_sharp"] += (B[S0] == 8 * B[S])
            q1, q2 = Fraction(9, 10), Fraction(7, 10)
            lhs = f_q(B, N, q1 * q2)
            rhs = sum(q1 ** bin(S1).count("1") * (1 - q1) ** (N - bin(S1).count("1")) * f_q(B, N, q2, S1) for S1 in range(1 << N))
            stats["tower"] += (lhs != rhs)
            # BOOTSTRAP logic: c0 = min over restrictions with a > 0 of arank^(q0)/arank; then arank^(q0^2)(T) >= c0^2 arank(T)
            q0 = Fraction(9, 10)
            c0 = 1.0
            for S1 in range(1 << N):
                if B[S1] < 1:
                    r = math.log2(1 / f_q(B, N, q0, S1)) / math.log2(1 / B[S1])
                    c0 = min(c0, r)
            if B[full] < 1:
                stats["boot_cases"] += 1
                a = math.log2(1 / B[full])
                lhs2 = math.log2(1 / f_q(B, N, q0 * q0))
                stats["boot"] += (lhs2 < c0 * c0 * a - 1e-12)
                # f is nonincreasing in q
                stats["boot"] += (f_q(B, N, Fraction(17, 20)) < f_q(B, N, q0))
                minratio = min(minratio, lhs2 / (c0 * c0 * a))
    print("T3 R644:", stats, "| min of arank^(q0^2)/(c0^2 arank) = %.4f (must be >= 1)" % minratio)
    # reference values quoted in R649
    print("   monomial at q=0.9: %.4f (registry 0.699); diagonal: %.4f (registry 0.886)" % (
        math.log2(1 / (1 - 0.9 ** 3 / 4)) / math.log2(4 / 3), math.log2(1 / (1 - 0.9 / 4)) / math.log2(4 / 3)))

# ---------- T4: PLANTED-REDUCTION (R646) ----------
def moebius(tab, m):
    a = list(tab)
    for i in range(m):
        for x in range(1 << m):
            if x >> i & 1: a[x] ^= a[x ^ (1 << i)]
    return a
def T4():
    res = []
    for s, nL, nR, k in ((4, 2, 2, 1), (4, 2, 3, 2), (4, 3, 3, 2), (5, 2, 3, 2), (5, 3, 3, 1), (6, 3, 3, 2), (6, 3, 4, 2), (6, 3, 3, 3)):
        D = (s // 2) * ((s + 1) // 2)
        for rep in range(4):
            L = list(range(nL)); R = list(range(nL, nL + nR)); K = list(range(nL + nR, nL + nR + k))
            n = nL + nR + k
            cross = [(a, b) for a in L for b in R]; idx = {e: i for i, e in enumerate(cross)}
            fixed = {}
            for e in itertools.combinations(range(n), 2):
                if e in idx: continue
                if e[0] in K and e[1] in K: fixed[e] = 1
                else: fixed[e] = int(random.random() < (1.0 if rep == 0 else 0.8))   # K-incident and intra-part edges: conditioned values
            def poly(vertices):
                P = {}
                for Q in itertools.combinations(vertices, s):
                    c = 1; mono = 0
                    for e in itertools.combinations(Q, 2):
                        if e in idx: mono |= 1 << idx[e]
                        else: c &= fixed[e]
                    if c: P[mono] = P.get(mono, 0) ^ 1
                return {m for m, v in P.items() if v}
            Ppl = poly(range(n)); Pnull = poly(L + R)
            top = lambda P: {m for m in P if bin(m).count("1") == D}
            maxdeg_meeting = max([bin(m).count("1") for m in (Ppl ^ Pnull)] or [0])
            ok_top = (top(Ppl) == top(Pnull)); ok_deg = maxdeg_meeting < D
            # derivative check: quadratic part of D_h1 .. D_h(D-2) agrees (only when the cube is small)
            ok_der = None
            m = len(cross)
            if m <= 9 and D - 2 <= 7:
                def table(P):
                    return [sum(1 for mono in P if mono & x == mono) & 1 for x in range(1 << m)]
                tp, tn = table(Ppl), table(Pnull)
                ok_der = True
                for _ in range(6):
                    hs = [random.randrange(1, 1 << m) for _ in range(D - 2)]
                    def der(tab):
                        for h in hs: tab = [tab[x] ^ tab[x ^ h] for x in range(1 << m)]
                        return tab
                    ap, an = moebius(der(tp), m), moebius(der(tn), m)
                    for x in range(1 << m):
                        if bin(x).count("1") >= 2 and ap[x] != an[x]: ok_der = False
            res.append((s, nL, nR, k, D, ok_top, ok_deg, maxdeg_meeting, ok_der))
    bad = [r for r in res if not (r[5] and r[6] and r[8] in (True, None))]
    print("T4 PLANTED-REDUCTION: %d instances (s = 4, 5, 6), failures %d" % (len(res), len(bad)))
    seen = set()
    for r in res:
        key = r[:4]
        if key in seen: continue
        seen.add(key)
        print("   s=%d |L|=%d |R|=%d |K|=%d D=%d: top parts equal %s; max degree of the difference %d < D; derivative check %s" % (r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8]))
    print("   bound of R646: floor((s-1)/2) ceil((s-1)/2) < floor(s/2) ceil(s/2) for s = 2..40:",
          all(((s - 1) // 2) * (s // 2) < (s // 2) * ((s + 1) // 2) for s in range(2, 41)),
          "| multipartite: C(s-1,2) < C(s,2):", all((s - 1) * (s - 2) < s * (s - 1) for s in range(2, 41)))

T1(); T2(); T3(); T4()

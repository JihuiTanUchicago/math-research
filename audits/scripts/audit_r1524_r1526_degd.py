"""Auditor script, run 119 (2026-12-08): Sections 388, 390, 391 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R567 SIGMA-SCALING, R568 DEG-D-BIAS, R569 DEG-D-PLANT). Independent of the author's code (own rank, own
derivative, own enumeration).  Usage: python3 audits/scripts/audit_r1524_r1526_degd.py [V1 V2 V3 V4 V5]

V1  matrix description of 390.1: the quadratic part of D_h1 D_h2 Q computed by brute force (truth table, Moebius
    transform) equals the 'sum over bijections' matrix, d = 4.
V2  DEG-D-BIAS, d = 4, exact: |bias|^4 <= E 2^(-rank M[U,U]/2); also the intermediate inequality
    |bias|^4 <= E_(h1,h2) |E_(nu_2)[(-1)^(Q_2)]| and the pointwise bound |E_(nu_2)[(-1)^(Q_2)]| <= 2^(-rank/2).
V3  DEG-D-PLANT, d = 4, abstract planted set S, exact:
    (a) corrected form   |bias P_K|^4 <= c^(-|S|) E_h 2^(-rank M^P[U,U]/2),  c = (1 - s)(1 - s_2), no rank loss;
    (b) identity          E_(h off S) f(M^(P_K)) = E_h[f(M^P); h_1, h_2 vanish on S] / c^|S|.
V4  the displayed inequality of 391.1 with '(1 + o(1))' read as 1 is false: P = (x_0 + 1) C, C a dense random
    cubic on 60 other coordinates, S = {0}: P_K = 0, |bias P_K| = 1, right side about (1 - s_2) = 0.953 < 1
    (Monte Carlo for the part where a direction hits coordinate 0).
V5  SIGMA-SCALING (388.1) with an independent implementation: sigma_h / |supp h| for random cubics.
"""
import itertools, math, random, sys

P0 = math.exp(-2)


def rank(rows):
    rows = list(rows)
    r = 0
    piv = {}
    for v in rows:
        while v:
            hb = v.bit_length() - 1
            if hb in piv:
                v ^= piv[hb]
            else:
                piv[hb] = v
                r += 1
                break
    return r


def params(p):
    s = 2 * p * (1 - p)
    ps = p * p / (p * p + (1 - p) ** 2)
    s2 = 2 * ps * (1 - ps)
    pss = ps * ps / (ps * ps + (1 - ps) ** 2)
    return s, ps, s2, pss


def truth(N, mons):
    t = [0] * (1 << N)
    masks = [sum(1 << i for i in m) for m in mons]
    for x in range(1 << N):
        v = 0
        for m in masks:
            if x & m == m:
                v ^= 1
        t[x] = v
    return t


def M_bij(N, mons4, h1, h2):
    rows = [0] * N
    for m in mons4:
        for a, b in itertools.combinations(m, 2):
            u, w = [t for t in m if t != a and t != b]
            if ((h1 >> u) & (h2 >> w) & 1) ^ ((h1 >> w) & (h2 >> u) & 1):
                rows[a] ^= 1 << b
                rows[b] ^= 1 << a
    return rows


def sub(rows, U, N):
    idx = [i for i in range(N) if U >> i & 1]
    return [sum(1 << t for t, j in enumerate(idx) if rows[i] >> j & 1) for i in idx]


def V1():
    rng = random.Random(119)
    N = 7
    bad = 0
    for _ in range(40):
        mons = [tuple(sorted(rng.sample(range(N), 4))) for _ in range(rng.randint(1, 6))]
        mons += [tuple(sorted(rng.sample(range(N), rng.randint(1, 3)))) for _ in range(rng.randint(0, 5))]
        mons = [m for m in set(mons) if mons.count(m) % 2]
        t = truth(N, mons)
        for _ in range(8):
            h1 = rng.randrange(1 << N); h2 = rng.randrange(1 << N)
            d = [t[x] ^ t[x ^ h1] ^ t[x ^ h2] ^ t[x ^ h1 ^ h2] for x in range(1 << N)]
            a = d[:]
            for i in range(N):
                for x in range(1 << N):
                    if x >> i & 1:
                        a[x] ^= a[x ^ (1 << i)]
            if any(a[x] and bin(x).count('1') > 2 for x in range(1 << N)):
                bad += 1
            rows = M_bij(N, [m for m in mons if len(m) == 4], h1, h2)
            for i in range(N):
                for j in range(i + 1, N):
                    if a[(1 << i) | (1 << j)] != (rows[i] >> j & 1):
                        bad += 1
    print("V1 matrix of D_h1 D_h2 Q (brute force vs bijection formula), 320 cases: mismatches = %d" % bad)


def exact_case(N, mons, p, S=0):
    """returns bias(P_K)^4 (P_K = P with x_S = 1), E_h 2^(-rank M^P[U,U]/2), the same restricted to h1, h2
    vanishing on S, the corresponding quantity computed for P_K directly, and the intermediate quantities"""
    s, ps, s2, pss = params(p)
    mons4 = [m for m in mons if len(m) == 4]
    # P_K
    free = [i for i in range(N) if not S >> i & 1]
    pk = {}
    for m in mons:
        mm = tuple(i for i in m if not S >> i & 1)
        pk[mm] = pk.get(mm, 0) ^ 1
    pkm = [m for m, v in pk.items() if v]
    t = truth(N, pkm)
    bias = 0.0
    for x in range(1 << N):
        if x & S:
            continue
        k = bin(x).count('1')
        bias += p ** k * (1 - p) ** (len(free) - k) * (1 - 2 * t[x])
    tot = 0.0; van = 0.0
    for h1 in range(1 << N):
        k1 = bin(h1).count('1')
        w1 = s ** k1 * (1 - s) ** (N - k1)
        for h2 in range(1 << N):
            off = bin(h2 & ~h1).count('1')
            w = w1 * 0.5 ** k1 * s2 ** off * (1 - s2) ** (N - k1 - off)
            U = h1 | h2
            f = 2.0 ** (-rank(sub(M_bij(N, mons4, h1, h2), U, N)) / 2)
            tot += w * f
            if not (U & S):
                van += w * f
    return bias ** 4, tot, van, pkm


def direct_PK(N, pkm, p, S):
    """E over directions living on the coordinates off S of 2^(-rank M^(P_K)[U,U]/2)"""
    s, ps, s2, pss = params(p)
    free = [i for i in range(N) if not S >> i & 1]
    n = len(free)
    pos = {v: i for i, v in enumerate(free)}
    m4 = [tuple(pos[i] for i in m) for m in pkm if len(m) == 4]
    tot = 0.0
    for h1 in range(1 << n):
        k1 = bin(h1).count('1')
        w1 = s ** k1 * (1 - s) ** (n - k1)
        for h2 in range(1 << n):
            off = bin(h2 & ~h1).count('1')
            w = w1 * 0.5 ** k1 * s2 ** off * (1 - s2) ** (n - k1 - off)
            tot += w * 2.0 ** (-rank(sub(M_bij(n, m4, h1, h2), h1 | h2, n)) / 2)
    return tot


def V2():
    rng = random.Random(1190)
    N = 7
    worst = 0.0; worst_mid = 0.0; worst_pt = 0.0
    for case in range(16):
        mons = [tuple(sorted(rng.sample(range(N), 4))) for _ in range(rng.choice([1, 2, 4, 8, 16]))]
        mons += [tuple(sorted(rng.sample(range(N), rng.randint(1, 3)))) for _ in range(rng.choice([0, 2, 5]))]
        mons = [m for m in set(mons)]
        p = rng.choice([P0, 0.05, 0.25, 0.5])
        b4, tot, _, _ = exact_case(N, mons, p)
        worst = max(worst, b4 / tot)
        if case < 4:
            # intermediate inequality and pointwise bound, exact
            s, ps, s2, pss = params(p)
            t = truth(N, mons)
            mons4 = [m for m in mons if len(m) == 4]
            mid = 0.0
            for h1 in range(1 << N):
                k1 = bin(h1).count('1')
                w1 = s ** k1 * (1 - s) ** (N - k1)
                for h2 in range(1 << N):
                    off = bin(h2 & ~h1).count('1')
                    w = w1 * 0.5 ** k1 * s2 ** off * (1 - s2) ** (N - k1 - off)
                    U = h1 | h2
                    # nu_2: 1/2 on U, p_** off U
                    e = 0.0
                    wt = [0.5 if U >> i & 1 else None for i in range(N)]
                    for x in range(1 << N):
                        pr = 1.0
                        for i in range(N):
                            if U >> i & 1:
                                pr *= 0.5
                            else:
                                pr *= pss if x >> i & 1 else 1 - pss
                        e += pr * (1 - 2 * (t[x] ^ t[x ^ h1] ^ t[x ^ h2] ^ t[x ^ h1 ^ h2]))
                    f = 2.0 ** (-rank(sub(M_bij(N, mons4, h1, h2), U, N)) / 2)
                    worst_pt = max(worst_pt, abs(e) - f)
                    mid += w * abs(e)
            worst_mid = max(worst_mid, b4 / mid if mid > 0 else 0.0)
    print("V2 DEG-D-BIAS d = 4, N = 7, 16 polynomials: max |bias|^4 / E 2^(-rank/2) = %.4f (must be <= 1)" % worst)
    print("V2 first 4: max |bias|^4 / E|E_nu2 (-1)^Q2| = %.4f (<= 1); max pointwise |E_nu2| - 2^(-rank/2) = %.2e (<= 0)"
          % (worst_mid, worst_pt))


def V3():
    rng = random.Random(1191)
    N = 7
    worst_a = 0.0; worst_old = 0.0; err_b = 0.0
    for case in range(14):
        S = sum(1 << i for i in rng.sample(range(N), rng.choice([1, 2])))
        mons = [tuple(sorted(rng.sample(range(N), 4))) for _ in range(rng.choice([2, 4, 8, 16]))]
        mons += [tuple(sorted(rng.sample(range(N), rng.randint(1, 3)))) for _ in range(rng.choice([0, 2, 5]))]
        mons = [m for m in set(mons)]
        p = rng.choice([P0, 0.05, 0.25])
        s, ps, s2, pss = params(p)
        c = (1 - s) * (1 - s2)
        nS = bin(S).count('1')
        b4, tot, van, pkm = exact_case(N, mons, p, S)
        worst_a = max(worst_a, b4 / (tot / c ** nS))
        d = direct_PK(N, pkm, p, S)
        err_b = max(err_b, abs(d - van / c ** nS))
        worst_old = max(worst_old, b4 / d)
    print("V3 DEG-D-PLANT d = 4, N = 7, |S| in {1, 2}, 14 cases: max |bias P_K|^4 / (c^-|S| E 2^(-rank M^P[U,U]/2)) = %.4f"
          " (<= 1)" % worst_a)
    print("V3 identity E_(off S) f(M^(P_K)) = E[f(M^P); h = 0 on S]/c^|S|: max abs error = %.2e;"
          " DEG-D-BIAS for P_K itself: max ratio %.4f" % (err_b, worst_old))


def V4():
    rng = random.Random(1192)
    n = 60                     # coordinates 1..60 carry C, coordinate 0 is S
    C = {}
    for a, b, c_ in itertools.combinations(range(n), 3):
        if rng.random() < 0.5:
            C[(a, b, c_)] = 1
    pair = {}                  # pair[(a,b)] = bitmask of c with abc in C
    for (a, b, c_) in C:
        for x, y, z in ((a, b, c_), (a, c_, b), (b, c_, a)):
            pair[(x, y)] = pair.get((x, y), 0) | (1 << z)
    s, ps, s2, pss = params(P0)
    c = (1 - s) * (1 - s2)
    # conditional on (h1(0), h2(0)) != (0, 0)
    pA = s * 0.5                       # h1(0) = 1, h2(0) = 1
    pB = s * 0.5                       # h1(0) = 1, h2(0) = 0
    pC = (1 - s) * s2                  # h1(0) = 0, h2(0) = 1
    T = 600
    acc = 0.0; acc2 = 0.0; minrank = 10 ** 9
    for _ in range(T):
        u = rng.random() * (pA + pB + pC)
        a0, b0 = (1, 1) if u < pA else ((1, 0) if u < pA + pB else (0, 1))
        h1 = 0; h2 = 0
        for i in range(n):
            if rng.random() < s:
                h1 |= 1 << i
                if rng.random() < 0.5:
                    h2 |= 1 << i
            elif rng.random() < s2:
                h2 |= 1 << i
        U = h1 | h2
        w = (h2 if a0 else 0) ^ (h1 if b0 else 0)
        idx = [i for i in range(n) if U >> i & 1]
        k = len(idx)
        rows = [0] * (k + 1)           # last index = coordinate 0
        for ia, a in enumerate(idx):
            for ib in range(ia + 1, k):
                b = idx[ib]
                if bin(pair.get((a, b), 0) & w).count('1') & 1:
                    rows[ia] |= 1 << ib
                    rows[ib] |= 1 << ia
        # entries (0, b): monomials {0, b, c, d}: sum over c < d with bcd in C of h1c h2d + h1d h2c
        for ib, b in enumerate(idx):
            e = 0
            for cc in range(n):
                if cc == b or not (h1 >> cc & 1):
                    continue
                key = (min(b, cc), max(b, cc))
                e ^= bin(pair.get(key, 0) & h2).count('1') & 1
            if e:
                rows[ib] |= 1 << k
                rows[k] |= 1 << ib
        r = rank(rows)
        minrank = min(minrank, r)
        f = 2.0 ** (-max(r - 2, 0) / 2)
        acc += f; acc2 += f * f
    mean = acc / T
    se = math.sqrt(max(acc2 / T - mean * mean, 0) / T)
    rhs = (c + (1 - c) * mean) / (1 - s)
    print("V4 P = (x_0 + 1) C, S = {0}: |bias P_K|^4 = 1; E[2^(-(rank - 2)_+/2) | a direction hits 0] = %.5f +- %.5f"
          " (min rank %d, %d samples)" % (mean, se, minrank, T))
    print("V4 right side of 391.1 with (1 + o(1)) = 1: (1 - s)^-1 (c + (1 - c) * that) = %.4f < 1;  1 - s_2 = %.4f;"
          " corrected right side c^-1 E 2^(-rank/2) >= 1" % (rhs, 1 - s2))
    print("V4 constants at p = e^-2: s = %.4f, s_2 = %.4f, s_3 = %.6f; prod_(j>=2) (1 - s_j)^-1 = %.4f"
          % (s, s2, 2 * pss * (1 - pss), 1 / ((1 - s2) * (1 - 2 * pss * (1 - pss)))))


def V5():
    rng = random.Random(1193)
    s = 2 * P0 * (1 - P0)
    for N in (250, 500, 1000, 2000):
        out = []
        for cden in (1, 3, 10):
            vals = []
            for _ in range(5):
                h = [rng.random() < s for _ in range(N)]
                rows = {}
                for _ in range(cden * N):
                    while True:
                        a, b, c_ = rng.randrange(N), rng.randrange(N), rng.randrange(N)
                        if a != b and b != c_ and a != c_:
                            break
                    for i, x, y in ((a, b, c_), (b, a, c_), (c_, a, b)):
                        if h[i]:
                            if h[x]:
                                rows[x] = rows.get(x, 0) ^ (1 << y)
                            if h[y]:
                                rows[y] = rows.get(y, 0) ^ (1 << x)
                vals.append(rank(rows.values()) / max(1, sum(h)))
            out.append("%.3f (%.3f)" % (sum(vals) / 5, min(vals)))
        print("V5 N = %4d: sigma_h/|supp h| mean (min), c = 1, 3, 10: %s" % (N, " | ".join(out)), flush=True)


if __name__ == "__main__":
    todo = sys.argv[1:] or ["V1", "V2", "V3", "V4", "V5"]
    for name in todo:
        globals()[name]()

#!/usr/bin/env python3
"""Second AI audit, run 124: Sections 426 to 432 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(rounds 1561 to 1567: R604 PRIVATE-PAIR-RANK / RANK-SPAN, R605 CYCLE-FLAT, R606 FLAT-LINEAR,
R607 FLAT-LEVEL, R608 LIVE-PIVOT, R609 TRACE-CUBIC, R610 CODE-CUBIC).

Independent of experiments/s41/r156*.py (nothing imported from there). Standard library only.
Run: python3 audits/scripts/audit_r1561_r1567_flat_code.py     (about 1 minute)

Reusable helpers: rank2(rows) rank over F2 of integer rows; link_matrix(P, N, h) = M_h of a cubic
given as a set of bitmask monomials; quad_of_second_derivative(monos, h1, h2) = alternating matrix
of the quadratic part of D_h1 D_h2 P for ANY polynomial (computed from the expansion rule, not from
a block formula); cycle_flat(m, p, q, rng) = the matrix F of R605 with its ingredients;
GF(r) = arithmetic of F_(2^r).
"""
import itertools, random, math, sys

def rank2(rows):
    rows = [r for r in rows if r]
    rk = 0
    while rows:
        piv = rows.pop()
        if not piv:
            continue
        rk += 1
        low = piv & -piv
        rows = [r ^ piv if r & low else r for r in rows]
        rows = [r for r in rows if r]
    return rk

def bits(x):
    i = 0
    while x:
        if x & 1:
            yield i
        x >>= 1
        i += 1

# ---------------------------------------------------------------- cubic links
def link_matrix(P, N, h, S=None):
    """rows (as bitmasks over N coordinates) of M_h = sum_{g in h} Q_g, restricted to S x S."""
    if S is None:
        S = (1 << N) - 1
    rows = [0] * N
    for mono in P:
        if mono & ~S:
            continue
        g = mono & h
        for gi in bits(g):
            rest = mono & ~(1 << gi)
            a, b = list(bits(rest))
            rows[a] ^= 1 << b
            rows[b] ^= 1 << a
    return rows

def E_h(P, N, S):
    """exact E over h subset of S of 2^(-rank M_h[S,S]/2)"""
    Sl = list(bits(S))
    tot = 0.0
    for hm in range(1 << len(Sl)):
        h = 0
        for j, s in enumerate(Sl):
            if hm >> j & 1:
                h |= 1 << s
        tot += 2.0 ** (-rank2(link_matrix(P, N, h, S)) / 2)
    return tot / (1 << len(Sl))

def T1(rng):
    """PRIVATE-PAIR-RANK: pairs on U, private witnesses, everything else arbitrary."""
    worst = 0.0
    cases = 0
    for trial in range(40):
        s = rng.choice([2, 3])
        extra = rng.choice([0, 1, 2])
        N = 3 * s + extra
        U = list(range(2 * s))
        wit = list(range(2 * s, 3 * s))
        P = set()
        for tri in itertools.combinations(range(N), 3):
            inU = [v for v in tri if v in U]
            inW = [v for v in tri if v in wit]
            # forbidden: witness g_i together with a pair of U other than its own
            if len(inW) == 1 and len(inU) == 2:
                continue
            if rng.random() < rng.choice([0.2, 0.5, 0.8]):
                P.add(sum(1 << v for v in tri))
        for i in range(s):
            P.add((1 << (2 * i)) | (1 << (2 * i + 1)) | (1 << wit[i]))
        val = E_h(P, N, (1 << N) - 1)
        bound = 0.75 ** s
        worst = max(worst, val / bound)
        cases += 1
        assert val <= bound + 1e-12, (val, bound)
    print("T1 PRIVATE-PAIR-RANK: %d cubics (s = 2, 3; N <= 11; dense T on U, arbitrary monomials elsewhere), "
          "max E_h / (3/4)^s = %.3f" % (cases, worst))

def T2(rng):
    """RANK-SPAN"""
    worst = 0.0
    cases = 0
    for trial in range(60):
        N = 10
        W = [0, 1, 2]
        U = list(range(3, 3 + rng.choice([5, 6, 7])))
        P = set()
        dens = rng.choice([0.3, 0.5])
        for tri in itertools.combinations(range(N), 3):
            if rng.random() < dens:
                P.add(sum(1 << v for v in tri))
        Um = sum(1 << u for u in U)
        # span of Q_g[U,U], g in W
        mats = []
        for g in W:
            rows = link_matrix(P, N, 1 << g, Um | (1 << g))
            mats.append(tuple(rows[u] & Um for u in U))
        vecs = set()
        minr = None
        for co in range(1, 8):
            m = [0] * len(U)
            for j in range(3):
                if co >> j & 1:
                    m = [a ^ b for a, b in zip(m, mats[j])]
            vecs.add(tuple(m))
            r = rank2(list(m))
            if r > 0:
                minr = r if minr is None else min(minr, r)
        # dimension of the span
        flat = []
        for m in mats:
            v = 0
            for j, row in enumerate(m):
                v |= row << (N * j)
            flat.append(v)
        w = rank2(flat)
        if minr is None:
            continue
        val = E_h(P, N, (1 << N) - 1)
        bound = 2.0 ** (-w) + 2.0 ** (-minr / 4)
        worst = max(worst, val / bound)
        cases += 1
        assert val <= bound + 1e-12
    print("T2 RANK-SPAN: %d random cubics (N = 10, |W| = 3, |U| = 5..7), max E_h / bound = %.3f" % (cases, worst))

# ---------------------------------------------------------------- CYCLE-FLAT
def quad_of_second_derivative(monos, h1, h2):
    """coefficient dict {(k,l): bit} of the quadratic part of D_h1 D_h2 P, P = sum of monomials (tuples
    of variable indices).  Rule: coefficient of z_k z_l in mu(z + c) is prod_{i in mu - {k,l}} c_i, and
    D_h1 D_h2 mu = mu(z+h1+h2) + mu(z+h1) + mu(z+h2) + mu(z)."""
    out = {}
    for mu in monos:
        if len(mu) < 3:
            continue
        for k, l in itertools.combinations(mu, 2):
            rest = [i for i in mu if i != k and i != l]
            c12 = all((h1[i] ^ h2[i]) for i in rest)
            c1 = all(h1[i] for i in rest)
            c2 = all(h2[i] for i in rest)
            v = (c12 + c1 + c2) & 1
            if v:
                out[(k, l)] = out.get((k, l), 0) ^ 1
    return out

def T3(rng):
    """the (A x C) x (B x D) block of M[S,S] from the full expansion of the 4-clique parity"""
    entries = 0
    for m in (2, 3):
        for trial in range(12 if m == 2 else 4):
            n = 4 * m
            A = list(range(m)); B = list(range(m, 2 * m)); C = list(range(2 * m, 3 * m)); D = list(range(3 * m, 4 * m))
            Lv = A + B; Rv = C + D
            edge_val = {}
            for u, v in itertools.combinations(range(n), 2):
                if (u in Lv) == (v in Lv):
                    edge_val[(u, v)] = rng.random() < 0.5
            cross = [(u, v) for u in Lv for v in Rv]
            idx = {e: i for i, e in enumerate(cross)}
            monos = []
            for four in itertools.combinations(range(n), 4):
                ok = True
                mu = []
                for u, v in itertools.combinations(four, 2):
                    if (u, v) in edge_val:
                        if not edge_val[(u, v)]:
                            ok = False
                            break
                    else:
                        mu.append(idx[(u, v)])
                if ok:
                    monos.append(tuple(mu))
            Sset = [rng.random() < 0.6 for _ in cross]
            h1 = [int(Sset[i] and rng.random() < 0.5) for i in range(len(cross))]
            h2 = [int(Sset[i] and rng.random() < 0.5) for i in range(len(cross))]
            Q = quad_of_second_derivative(monos, h1, h2)
            for a in A:
                for c in C:
                    for b in B:
                        for d in D:
                            e, f = idx[(a, c)], idx[(b, d)]
                            got = Q.get((min(e, f), max(e, f)), 0) if (Sset[e] and Sset[f]) else 0
                            GL = edge_val[(a, b)]; GR = edge_val[(c, d)]
                            form = int(Sset[e] and Sset[f] and GL and GR and
                                       ((h1[idx[(a, d)]] & h2[idx[(b, c)]]) ^ (h2[idx[(a, d)]] & h1[idx[(b, c)]])))
                            assert got == form
                            entries += 1
    print("T3 CYCLE-FLAT block formula against the expansion of all 4-sets (m = 2: 12 instances, m = 3: 4): "
          "%d entries, no mismatch" % entries)

def cycle_flat(m, p, q, rng):
    GL = [[rng.random() < p for b in range(m)] for a in range(m)]      # A x B
    GR = [[rng.random() < p for d in range(m)] for c in range(m)]      # C x D
    def edges():
        S = [[rng.random() < q for _ in range(m)] for _ in range(m)]
        U = [[int(S[i][j] and rng.random() < 0.5) for j in range(m)] for i in range(m)]
        V = [[int(S[i][j] and rng.random() < 0.5) for j in range(m)] for i in range(m)]
        return S, U, V
    SAC, _, _ = edges()
    SBD, _, _ = edges()
    SAD, UAD, VAD = edges()
    SBC, UBC, VBC = edges()
    return dict(GL=GL, GR=GR, SAC=SAC, SBD=SBD, SAD=SAD, UAD=UAD, VAD=VAD, SBC=SBC, UBC=UBC, VBC=VBC)

def block(inst, m, a, d, u=None, v=None):
    """rows c, columns b (bitmask over b) of block (a, d); u, v override (U, V)[a, d]"""
    u = inst['UAD'][a][d] if u is None else u
    v = inst['VAD'][a][d] if v is None else v
    rows = []
    for c in range(m):
        r = 0
        if inst['SAC'][a][c] and inst['GR'][c][d]:
            for b in range(m):
                if inst['SBD'][b][d] and inst['GL'][a][b]:
                    if (u & inst['VBC'][b][c]) ^ (v & inst['UBC'][b][c]):
                        r |= 1 << b
        rows.append(r)
    return rows

def full_F(inst, m):
    rows = []
    for a in range(m):
        blks = [block(inst, m, a, d) for d in range(m)]
        for c in range(m):
            r = 0
            for d in range(m):
                r |= blks[d][c] << (m * d)
            rows.append(r)
    return rows

def T5(rng):
    print("T5 mean rank F at p = q = 1/2 (author's table: 1.1, 4.4, 11.8, 22.5):")
    for m, reps in ((4, 400), (6, 300), (8, 200), (10, 80)):
        tot = 0
        e = 0.0
        for _ in range(reps):
            r = rank2(full_F(cycle_flat(m, 0.5, 0.5, rng), m))
            tot += r
            e += 2.0 ** (-r / 2)
        print("   m = %2d: mean rank %.2f, E 2^(-rank/2) = %.3g (%d samples)" % (m, tot / reps, e / reps, reps))

def T6(rng):
    """FLAT-LEVEL, first pivot (no Schur correction): is r_1 >= rank(W_1)/2 with probability >= 1/2 ?
    W_1 = block with (U, V)[a,d] = (1, 0)."""
    for m, q in ((12, 0.5), (12, 0.25), (16, 0.25)):
        good = 0; tot = 0
        for _ in range(1500):
            inst = cycle_flat(m, 0.5, q, rng)
            W = rank2(block(inst, m, 0, 0, 1, 0))
            if W == 0:
                continue
            tot += 1
            if 2 * rank2(block(inst, m, 0, 0)) >= W:
                good += 1
        print("T6 FLAT-LEVEL first block, m = %d, p = 1/2, q = %.2f: P(r_1 >= rank(W_1)/2 | W_1 != 0) = %.3f "
              "(text: >= 1/2; true guarantee q/2 = %.3f; 3q/4 = %.3f)" % (m, q, good / tot, q / 2, 3 * q / 4))

def T7(rng):
    """C1444 at j = 1 along a live pair: min(rank S_1, rank(S_1 + W_1))"""
    m = 16
    zero = 0; tot = 0; zero_v1 = 0; tot_v1 = 0; small_v1 = []
    while tot < 1500:
        inst = cycle_flat(m, 0.5, 0.5, rng)
        u, v = inst['UAD'][0][0], inst['VAD'][0][0]
        if (u, v) == (0, 0):
            continue
        tot += 1
        r_act = rank2(block(inst, m, 0, 0))
        r_tog = rank2(block(inst, m, 0, 0, 1 - u, v))
        if min(r_act, r_tog) == 0:
            zero += 1
        if v == 1:
            tot_v1 += 1
            small_v1.append(min(r_act, r_tog))
            if min(r_act, r_tog) == 0:
                zero_v1 += 1
    print("T7 C1444 at j = 1, live pair, m = 16, p = q = 1/2: P(min(rank S_1, rank(S_1 + W_1)) = 0 | live) = %.3f "
          "(>= 1/3 forced by (U,V) = (1,0)); given V[a,d] = 1: %.3f, mean min-rank %.2f"
          % (zero / tot, zero_v1 / tot_v1, sum(small_v1) / len(small_v1)))

# ---------------------------------------------------------------- finite fields
PRIM = {2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011, 8: 0b100011101}
class GF:
    def __init__(self, r):
        self.r = r; self.poly = PRIM[r]; self.q = 1 << r
        self.trace_tab = [self._trace(x) for x in range(self.q)]
    def mul(self, a, b):
        res = 0
        while b:
            if b & 1:
                res ^= a
            b >>= 1
            a <<= 1
            if a >> self.r & 1:
                a ^= self.poly
        return res
    def _trace(self, x):
        t = 0; y = x
        for _ in range(self.r):
            t ^= y
            y = self.mul(y, y)
        assert t in (0, 1)
        return t
    def tr(self, x):
        return self.trace_tab[x]

def T8(rng):
    # window lemma and rank lemma
    wins = 0; ranks = 0
    for r in (3, 4, 5, 6, 7, 8):
        F = GF(r)
        L = 3 * r
        pw = [1]
        for _ in range(4 * L):
            pw.append(F.mul(pw[-1], 2))
        for g in range(1, F.q):
            seq = [F.tr(F.mul(g, pw[j])) for j in range(3 * L)]
            run = 0
            for s in seq:
                run = run + 1 if s == 0 else 0
                assert run < r
            wins += 1
        if r <= 6:
            for _ in range(30):
                while True:
                    I = [i for i in range(L) if rng.random() < 0.5]
                    J = [j for j in range(L) if rng.random() < 0.5]
                    if rank2([pw[i] for i in I]) == r and rank2([pw[j] for j in J]) == r:
                        break
                for a in range(1, F.q):
                    rows = []
                    for i in I:
                        row = 0
                        for jj, j in enumerate(J):
                            if F.tr(F.mul(a, pw[i + j])):
                                row |= 1 << jj
                        rows.append(row)
                    assert rank2(rows) == r
                    ranks += 1
    print("T8a window lemma: all gamma != 0 for r = 3..8 (%d sequences of length 9r), no r consecutive zeros; "
          "link rank exactly r: %d (I, J, a) with r = 3..6, no failure" % (wins, ranks))
    # exact SPARSE-VDC chain for the trace cubic r = 3, L = 3 (N = 9), p = 1/4, q = 1/2
    r = 3; L = 3; F = GF(r); N = 3 * L
    pw = [1]
    for _ in range(3 * L):
        pw.append(F.mul(pw[-1], 2))
    P = set()
    for i in range(L):
        for j in range(L):
            for k in range(L):
                if F.tr(pw[i + j + k]):
                    P.add((1 << i) | (1 << (L + j)) | (1 << (2 * L + k)))
    p = 0.25; q = 0.5
    bias = 0.0
    for x in range(1 << N):
        val = sum(1 for mono in P if mono & x == mono) & 1
        w = bin(x).count("1")
        bias += (p ** w) * ((1 - p) ** (N - w)) * (-1) ** val
    tot = 0.0
    worst = 0.0
    nspan = 0
    for S in range(1 << N):
        e = E_h(P, N, S)
        tot += e
        parts = [[pw[i] for i in range(L) if S >> (t * L + i) & 1] for t in range(3)]
        if all(rank2(list(pp)) == r for pp in parts):
            nspan += 1
            worst = max(worst, e)
    tot /= (1 << N)
    print("T8b trace cubic r = 3, L = 3, N = 9, p = 1/4, q = 1/2 (exact): bias_p^2 = %.5f <= E_(S,h) 2^(-rank/2) = %.5f;"
          " on the %d spanning S: max E_h = %.4f <= 2^-r + 2^(-r/2) = %.4f (2^-r + 2^-r (1 - 2^-r) = %.4f)"
          % (bias * bias, tot, nspan, worst, 2.0 ** -r + 2.0 ** (-r / 2), 2.0 ** -r + 2.0 ** -r * (1 - 2.0 ** -r)))
    assert bias * bias <= tot + 1e-12 and worst <= 2.0 ** -r + 2.0 ** (-r / 2) + 1e-12

def T9(rng):
    # spanning lemma, exact, for the simplex code [7,3,4] and the extended Hamming code [8,4,4]
    codes = {"[7,3,4]": (3, list(range(1, 8))),
             "[8,4,4]": (4, [0b0001, 0b0010, 0b0100, 0b1000, 0b0111, 0b1011, 0b1101, 0b1110])}
    worst = 0.0
    for name, (r, cols) in codes.items():
        L = len(cols)
        # minimum distance from functionals
        d = min(sum(bin(g & c).count("1") & 1 for c in cols) for g in range(1, 1 << r))
        assert d == 4
        for D in (0, 1, 2):
            for dele in itertools.combinations(range(L), D):
                keep = [c for i, c in enumerate(cols) if i not in dele]
                for q in (0.3, 0.6):
                    fail = 0.0
                    for J in range(1 << len(keep)):
                        sub = [keep[i] for i in range(len(keep)) if J >> i & 1]
                        if rank2(list(sub)) < r:
                            k = len(sub)
                            fail += q ** k * (1 - q) ** (len(keep) - k)
                    bound = ((1 << r) - 1) * (1 - q) ** (d - D)
                    worst = max(worst, fail / bound)
                    assert fail <= bound + 1e-12
    print("T9a spanning lemma, exact, simplex [7,3,4] and extended Hamming [8,4,4], all deletions of D = 0, 1, 2 "
          "coordinates, q = 0.3, 0.6: max P(fail) / bound = %.3f" % worst)
    # planted SPARSE-VDC quantity for the code cubic on the simplex code (field products!), r = 3, L = 7
    r = 3; F = GF(r); cols = list(range(1, 8)); L = 7; N = 3 * L
    P = set()
    for i in range(L):
        for j in range(L):
            for k in range(L):
                if F.tr(F.mul(F.mul(cols[i], cols[j]), cols[k])):
                    P.add((1 << i) | (1 << (L + j)) | (1 << (2 * L + k)))
    worst = 0.0; cnt = 0
    while cnt < 12:
        dele = rng.sample(range(N), 3)
        S = 0
        for v in range(N):
            if v not in dele and rng.random() < 0.5:
                S |= 1 << v
        if bin(S).count("1") > 12:
            continue
        parts = [[cols[i] for i in range(L) if S >> (t * L + i) & 1] for t in range(3)]
        if not all(rank2(list(pp)) == r for pp in parts):
            continue
        e = E_h(P, N, S)
        worst = max(worst, e)
        cnt += 1
        assert e <= 2.0 ** -r + 2.0 ** (-r / 2) + 1e-12
    print("T9b code cubic on the simplex code (r = 3, N = 21), 3 deleted coordinates, 12 spanning S with |S| <= 12: "
          "max E_h = %.4f <= %.4f" % (worst, 2.0 ** -r + 2.0 ** (-r / 2)))
    # rate arithmetic of 432.3
    for q in (0.27, 0.5):
        c = 0.1
        Rtext = c * math.log2(1 / (1 - q)) / 2
        # per unit of L: log2 of 2^r (1-q)^(cL/2) and of 2^(-r)
        lhs = Rtext - (c / 2) * math.log2(1 / (1 - q))
        print("T9c rate, q = %.2f, c = 0.1: with R = c log2(1/(1-q))/2 = %.4f, log2[2^r (1-q)^(cL/2)]/L = %.4f "
              "(needs <= -R = %.4f); with R/2: %.4f <= %.4f"
              % (q, Rtext, lhs, -Rtext, Rtext / 2 - (c / 2) * math.log2(1 / (1 - q)), -Rtext / 2))

if __name__ == "__main__":
    rng = random.Random(1561)
    T1(rng); T2(rng); T3(rng); T5(rng); T6(rng); T7(rng); T8(rng); T9(rng)
    print("done")

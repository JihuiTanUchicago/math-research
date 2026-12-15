#!/usr/bin/env python3
"""Audit pass 1 (run 251) of proofs/MONOTONE_HYPERPLANE_SHARP_THRESHOLD_CROSSING_RANK_CHATGPT.md (round 30).
Standard library only. Exact rational arithmetic where stated."""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb
random.seed(30251)

def I(a, b):  # exact integral of p^a (1-p)^b over [1/4, 1/2]
    s = Fr(0)
    for i in range(b + 1):
        n = a + i + 1
        s += comb(b, i) * (-1) ** i * (Fr(1, 2) ** n - Fr(1, 4) ** n) / n
    return s
def dot(u, v): return bin(u & v).count("1") & 1
def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0: break
        s = (s - 1) & mask

ODD = [v for v in range(16) if bin(v).count("1") % 2 == 1]   # k = 4, r = 8, every 3 columns independent
ALL3 = list(range(1, 8))                                       # k = 3, r = 7, every 2 columns independent

def law_Q0(cols, k):
    """list of (weight, u, e, Hmask)"""
    r = len(cols); out = []
    for e in range(r):
        for u in range(1 << k):
            if dot(u, cols[e]):
                H = sum(1 << i for i in range(r) if not dot(u, cols[i]))
                out.append((Fr(1, r * 2 ** (k - 1)), u, e, H))
    return out

def d0_direct(g, cols, k):
    tot = Fr(0)
    for wgt, u, e, H in law_Q0(cols, k):
        h = bin(H).count("1")
        for X in subsets(H):
            j = bin(X).count("1")
            diff = g(X | (1 << e)) - g(X)
            if diff: tot += wgt * 4 * I(j, h - j) * diff
    return tot

def dnf(terms): return lambda x: int(any((x & t) == t for t in terms))
def rand_dnf(r, nterms, width):
    ts = []
    for _ in range(nterms):
        t = 0
        for i in random.sample(range(r), random.randint(1, width)): t |= 1 << i
        ts.append(t)
    return ts

# ---------------- T1: Section 1 density and transfer inequality ----------------
def T1():
    n = 0
    for cols, k in ((ODD, 4), (ALL3, 3)):
        r = len(cols)
        marg = {}
        for wgt, u, e, H in law_Q0(cols, k): marg[u] = marg.get(u, 0) + wgt
        for u in range(1 << k):
            O = sum(dot(u, c) for c in cols)
            assert marg.get(u, 0) == Fr(2 * O, r) * Fr(1, 2 ** k)
        mn = min(Fr(2 * sum(dot(u, c) for c in cols), r) for u in range(1, 1 << k))
        for _ in range(40):
            f = dnf(rand_dnf(r, 3, 3))
            # E over X of f at fixed p = 1/3 (pointwise in p is stronger)
            p = Fr(1, 3)
            def EX(H):
                h = bin(H).count("1")
                return sum(p ** bin(X).count("1") * (1 - p) ** (h - bin(X).count("1")) * f(X) for X in subsets(H))
            ER = sum(Fr(1, 2 ** k) * EX(sum(1 << i for i in range(r) if not dot(u, cols[i]))) for u in range(1 << k))
            EQ = sum(wgt * EX(H) for wgt, u, e, H in law_Q0(cols, k))
            assert EQ >= mn * (ER - Fr(1, 2 ** k)); n += 1
    print("T1 Q0 marginal of u = (2|O_u|/r) 2^-k exactly (zero at u = 0) on two matrices; E_Q0 f >= c_min (E_R f - 2^-k): %d cases OK" % n)

# ---------------- T2: Section 2 strip-probe weights ----------------
def T2():
    out = []
    for m, a in ((5, 2), (6, 2), (6, 3)):
        assert 2 * a <= m
        r = 2 * m; B1 = (1 << m) - 1; B2 = B1 << m
        pc = [bin(x).count("1") for x in range(1 << r)]
        gv = [int(pc[x & B1] >= a and pc[x & B2] >= a) for x in range(1 << r)]
        Bs = range(1, 1 << r) if m == 5 else random.sample(range(1, 1 << r), 150)
        worst = None
        for B in Bs:
            mt = min(pc[x & B] for x in range(1 << r) if gv[x])
            mf = max(pc[x & B] for x in range(1 << r) if not gv[x])
            b1, b2 = pc[B & B1], pc[B & B2]
            if b1 < b2: b1, b2 = b2, b1
            assert mt == max(b1 - (m - a), 0) + max(b2 - (m - a), 0)
            assert mf == b1 + min(b2, a - 1)
            assert mf - mt >= min(b1, m - a) - 1
            sl = mf - mt - (min(b1, m - a) - 1)
            worst = sl if worst is None else min(worst, sl)
        out.append((m, a, len(Bs), worst))
    print("T2 m_true, m_false formulas exact and m_false - m_true >= min(b1, m-a) - 1 by brute force over inputs: (m, a, #B, min slack) =", out)

# ---------------- T3: covariance formula and sqrt(h) bound ----------------
def T3():
    n = 0; mx = 0.0
    for h in (3, 5, 6):
        for _ in range(60):
            tt = [random.randint(0, 1) for _ in range(1 << h)]  # arbitrary Boolean function
            for p in (Fr(1, 4), Fr(1, 3), Fr(1, 2)):
                def P(x, q): j = bin(x).count("1"); return q ** j * (1 - q) ** (h - j)
                Eg = sum(P(x, p) * tt[x] for x in range(1 << h))
                Egw = sum(P(x, p) * tt[x] * bin(x).count("1") for x in range(1 << h))
                cov = Egw - Eg * h * p
                # exact derivative of the polynomial F
                der = sum(tt[x] * (bin(x).count("1") * p ** max(bin(x).count("1") - 1, 0) * (1 - p) ** (h - bin(x).count("1")) if bin(x).count("1") else 0) for x in range(1 << h)) \
                    - sum(tt[x] * ((h - bin(x).count("1")) * p ** bin(x).count("1") * (1 - p) ** (h - bin(x).count("1") - 1) if h - bin(x).count("1") else 0) for x in range(1 << h))
                assert der == cov / (p * (1 - p))
                bound = math.sqrt(h) / (2 * math.sqrt(p * (1 - p)))
                assert abs(float(der)) <= bound + 1e-12
                mx = max(mx, abs(float(der)) / bound); n += 1
    print("T3 F'(p) = Cov(g,|X|)/(p(1-p)) exactly and |F'| <= sqrt(h)/(2 sqrt(p(1-p))): %d (function, p) cases OK, max ratio %.3f" % (n, mx))

# ---------------- T4: Section 3 certificates ----------------
def T4():
    res = []
    for m, a, b in ((8, 2, 4), (9, 1, 3), (7, 2, 3)):
        n = m + 1; Bm = (1 << m) - 1; x0 = 1 << m
        pc = lambda x: bin(x).count("1")
        g = lambda x: int(pc(x & Bm) >= b or ((x & x0) and pc(x & Bm) >= a))
        minpos = min(min(pc(S & Bm) for S in subsets(x) if g(S)) for x in range(1 << n) if g(x))
        full = (1 << n) - 1
        # negative certificate = set Z of zero coordinates of x with g(full ^ Z) = 0
        minneg = min(min(pc(Z & Bm) for Z in subsets(full ^ x) if not g(full ^ Z)) for x in range(1 << n) if not g(x))
        assert minpos == a and minneg == m - b + 1
        res.append((m, a, b, minpos, minneg))
    print("T4 Section 3: every positive certificate has >= a ones in B and every negative certificate >= m-b+1 zeros in B (both attained): (m, a, b, min pos, min neg) =", res)
    # profile F(z) = z + exponentially small, and derivative, for larger m (floats, exact binomials)
    worst = 0; worstd = 0
    for m in (160, 640, 2560):
        a = math.ceil(m / 16); b = math.ceil(m / 3)
        for z in (0.125, 0.15, 0.2, 0.25):
            lp = [math.lgamma(m + 1) - math.lgamma(j + 1) - math.lgamma(m - j + 1) + j * math.log(z) + (m - j) * math.log(1 - z) for j in range(m + 1)]
            pm = [math.exp(v) for v in lp]
            up = sum(pm[b:]); lo = sum(pm[a:])
            F = up + z * (lo - up)
            # dF/dz = (lo - up) + (1-z) m Pr[Bin(m-1,z) = b-1] + z m Pr[Bin(m-1,z) = a-1]
            def pm1(j): return math.exp(math.lgamma(m) - math.lgamma(j + 1) - math.lgamma(m - j) + j * math.log(z) + (m - 1 - j) * math.log(1 - z))
            dF = (lo - up) + (1 - z) * m * pm1(b - 1) + z * m * pm1(a - 1)
            if m >= 640: worst = max(worst, abs(F - z)); worstd = max(worstd, abs(dF - 1))
    print("   |F - z| <= %.2e and |dF/dz - 1| <= %.2e for m in {640, 2560}, z in [1/8, 1/4] (dF/dp = (1/2) dF/dz)" % (worst, worstd))

# ---------------- T5: Section 4 ingredients ----------------
def T5():
    alpha = math.log(16 / 3) / (2 * math.log(4))
    rows = []
    for m in (10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5):
        L = math.ceil(math.log(m) / (2 * math.log(4))); thr = math.ceil(3 * m / 16)
        assert 0.25 ** L <= m ** -0.5 + 1e-15
        ratio = (3 / 16) ** L / m ** (-alpha)
        assert 3 / 16 <= ratio <= 1 + 1e-12
        mxd = 0
        for z in [0.125 + 0.125 * i / 200 for i in range(201)]:
            def tail(mm, zz, t0):
                return sum(math.exp(math.lgamma(mm + 1) - math.lgamma(j + 1) - math.lgamma(mm - j + 1) + j * math.log(zz) + (mm - j) * math.log(1 - zz)) for j in range(t0, min(mm, t0 + 4000) + 1)) if m <= 10 ** 4 else None
            if m > 10 ** 4: break
            Tb = tail(m, z, thr)
            dT = m * math.exp(math.lgamma(m) - math.lgamma(thr) - math.lgamma(m - thr + 1) + (thr - 1) * math.log(z) + (m - thr) * math.log(1 - z))
            assert dT <= math.sqrt(m) / (2 * math.sqrt(z * (1 - z))) + 1e-9
            dF = 1 - z ** L * Tb + (1 - z) * L * z ** (L - 1) * Tb + (1 - z) * z ** L * dT
            mxd = max(mxd, abs(dF))
            assert 0 <= (1 - z) * z ** L * Tb <= m ** -0.5
        rows.append((m, L, round(ratio, 3), round(mxd, 3)))
    print("T5a alpha = %.4f; z^L <= m^-1/2 on z <= 1/4; z0^L / m^-alpha in [3/16, 1]; max |dF/dz| on [1/8,1/4]: (m, L, ratio, max dF/dz; 0 = not computed) =" % alpha, rows)
    # width-w DNF / CNF derivative inequalities, exact
    n = 0
    for _ in range(150):
        r = 7; w = random.randint(1, 3); ts = rand_dnf(r, random.randint(1, 6), w)
        wmax = max(bin(t).count("1") for t in ts)
        f = dnf(ts)
        cnf = lambda x, ts=ts: int(all(x & t for t in ts))   # CNF with the same sets as clauses
        for z in (Fr(1, 8), Fr(3, 16), Fr(1, 4)):
            for fn, kind in ((f, "dnf"), (cnf, "cnf")):
                Hv = Fr(0); der = Fr(0)
                for x in range(1 << r):
                    j = bin(x).count("1"); pr = z ** j * (1 - z) ** (r - j)
                    Hv += pr * fn(x)
                    for i in range(r):
                        if not x >> i & 1 and fn(x | 1 << i) != fn(x):
                            der += pr / (1 - z)      # Russo: sum_i Pr[i pivotal]
                if kind == "dnf": assert z * der <= wmax * Hv
                else: assert (1 - z) * der <= wmax * (1 - Hv)
                n += 1
    print("T5b z H' <= w H (monotone DNF) and (1-z) H' <= w (1-H) (monotone CNF), exact, %d cases OK" % n)
    # identity (2) on ODD (t = 3): h on <= 3 coordinates; control with 4 dependent coordinates
    ok = 0; bad = 0; tot4 = 0
    def Hprod(f, S, z):
        s = Fr(0)
        for x in subsets(S):
            j = bin(x).count("1"); s += z ** j * (1 - z) ** (bin(S).count("1") - j) * f(x)
        return s
    for S in itertools.combinations(range(8), 3):
        Sm = sum(1 << i for i in S)
        for ts in ([Sm], [1 << S[0], (1 << S[1]) | (1 << S[2])], [(1 << S[0]) | (1 << S[1]), (1 << S[1]) | (1 << S[2]), (1 << S[0]) | (1 << S[2])], [1 << S[0]], [1 << S[0], 1 << S[1], 1 << S[2]]):
            f = dnf(ts)
            assert d0_direct(f, ODD, 4) == Fr(8, 8) * (Hprod(f, Sm, Fr(1, 4)) - Hprod(f, Sm, Fr(1, 8))); ok += 1
    for S in itertools.combinations(range(8), 4):
        if ODD[S[0]] ^ ODD[S[1]] ^ ODD[S[2]] ^ ODD[S[3]] == 0:
            Sm = sum(1 << i for i in S); f = dnf([Sm]); tot4 += 1
            if d0_direct(f, ODD, 4) != Hprod(f, Sm, Fr(1, 4)) - Hprod(f, Sm, Fr(1, 8)): bad += 1
    print("T5c identity (2) d0(h) = (8/r)(H(1/4) - H(1/8)) exact for %d monotone h on 3 coordinates (t = 3); control: AND of 4 dependent columns violates it in %d of %d cases" % (ok, bad, tot4))
    # section 4 application: g = x0 OR (V AND T) small analogue, |d0(g) - d0(x0)| <= (8/r) max_z (1-z) z^L Tbar
    g = dnf([1, 2 | 4]); x0 = dnf([1])
    lhs = abs(d0_direct(g, ODD, 4) - d0_direct(x0, ODD, 4))
    ext = lambda z: (1 - z) * z * z
    assert lhs == abs(ext(Fr(1, 4)) - ext(Fr(1, 8))) and lhs <= max(ext(Fr(1, 4)), ext(Fr(1, 8)))
    print("   toy g = x0 OR (x1 AND x2): |d0(g) - d0(x0)| = |E(1/4) - E(1/8)| = %s with E(z) = (1-z) z^2" % lhs)

# ---------------- T6: Section 5 chain identity and Theorem (4) ----------------
def rand_dag(r, ngates):
    gates = []
    for i in range(ngates):
        a = random.randrange(r + i); b = random.randrange(r + i)
        gates.append((random.choice("AO"), a, b))
    return gates
def eval_dag(r, gates, x, cuts=None):
    v = [x >> i & 1 for i in range(r)]
    for idx, (op, a, b) in enumerate(gates):
        if cuts and idx in cuts: v.append(cuts[idx](x))
        else: v.append(v[a] & v[b] if op == "A" else v[a] | v[b])
    return v
def T6():
    nch = 0; ncase = 0; strict = 0; ctrl0 = 0; ctrlsum = 0; maxratio = Fr(0); fanout = 0
    for trial in range(60):
        cols, k = random.choice(((ODD, 4), (ALL3, 3))); r = len(cols)
        gates = rand_dag(r, random.randint(4, 9))
        used = [a for _, a, b in gates] + [b for _, a, b in gates]
        if any(used.count(i) > 1 for i in range(r, r + len(gates))): fanout += 1
        cutidx = random.sample(range(len(gates) - 1), random.randint(1, min(3, len(gates) - 1)))
        cuts = {}
        for c in cutidx:
            mode = random.random()
            if mode < 0.5:   # perturbation of the true gate function: OR / AND with a random DNF
                extra = dnf(rand_dnf(r, 1, 2)); orig = (lambda x, c=c: eval_dag(r, gates, x)[r + c])
                cuts[c] = (lambda x, o=orig, ex=extra: o(x) | ex(x)) if mode < 0.25 else (lambda x, o=orig, ex=extra: o(x) & ex(x))
            else: cuts[c] = dnf(rand_dnf(r, random.randint(1, 3), 3))
        g = lambda x: eval_dag(r, gates, x)[-1]
        gt = lambda x: eval_dag(r, gates, x, cuts)[-1]
        sum_id = Fr(0); sum_id_t = Fr(0); bound = Fr(0); bound0 = Fr(0)
        for wgt, u, e, H in law_Q0(cols, k):
            Hl = [i for i in range(r) if H >> i & 1]; h = len(Hl)
            pih = [4 * comb(h, j) * I(j, h - j) for j in range(h + 1)]
            assert sum(pih) == 1 and all(q <= Fr(4, h + 1) for q in pih)
            C = [sum(pih[:a]) for a in range(h + 2)]
            for perm in itertools.permutations(Hl):
                nch += 1
                chain = [0]
                for i in perm: chain.append(chain[-1] | 1 << i)
                def ranks(b, cc):
                    # recursion: input ranks, max at AND, min at OR, direct rank at cuts
                    tau = []
                    for i in range(r):
                        if i == e: tau.append(0 if b else h + 1)
                        elif H >> i & 1: tau.append(perm.index(i) + 1)
                        else: tau.append(h + 1)
                    direct = []
                    for j in range(h + 1): direct.append(eval_dag(r, gates, chain[j] | (b << e), cc))
                    for idx, (op, a, bb) in enumerate(gates):
                        dr = next((j for j in range(h + 1) if direct[j][r + idx]), h + 1)
                        if cc and idx in cc: tau.append(dr)
                        else:
                            tau.append(max(tau[a], tau[bb]) if op == "A" else min(tau[a], tau[bb]))
                            assert tau[-1] == dr
                    return tau
                t0, t1 = ranks(0, None), ranks(1, None)
                s0, s1 = ranks(0, cuts), ranks(1, cuts)
                assert t1[-1] <= t0[-1] and s1[-1] <= s0[-1]
                M0 = max(max(t0[r + c] - s0[r + c], 0) for c in cutidx)
                M1 = max(max(s1[r + c] - t1[r + c], 0) for c in cutidx)
                S0 = sum(max(t0[r + c] - s0[r + c], 0) for c in cutidx); S1 = sum(max(s1[r + c] - t1[r + c], 0) for c in cutidx)
                # induction claim at every vertex
                for vtx in range(r + len(gates)):
                    assert t0[vtx] <= s0[vtx] + M0 and s1[vtx] <= t1[vtx] + M1
                lhs = (C[t0[-1]] - C[t1[-1]]) - (C[s0[-1]] - C[s1[-1]])
                rhs = Fr(4, h + 1) * (M0 + M1)
                assert lhs <= rhs
                if lhs > 0: strict += 1; maxratio = max(maxratio, lhs / rhs)
                if lhs > Fr(4, h + 1) * M0: ctrl0 += 1
                if S0 + S1 > M0 + M1: ctrlsum += 1
                f = Fr(1, math.factorial(h))
                sum_id += wgt * f * (C[t0[-1]] - C[t1[-1]]); sum_id_t += wgt * f * (C[s0[-1]] - C[s1[-1]])
                bound += wgt * f * rhs
        assert sum_id == d0_direct(g, cols, k) and sum_id_t == d0_direct(gt, cols, k)
        assert sum_id - sum_id_t <= bound
        ncase += 1
    print("T6 Section 5: pi_h sums to 1 and pi_h(j) <= 4/(h+1); rank recursion (max / min, common chain) equals direct evaluation at every uncut gate; identity (3) equals the direct d0 for g and for the cut circuit; vertexwise induction and the chainwise inequality lhs <= (4/(h+1))(M0+M1): %d circuits (%d with fan-out > 1 at an internal gate), %d chains OK; lhs > 0 on %d chains (max lhs/rhs = %s); control: lhs > (4/(h+1)) M0 alone on %d chains (M1 is needed); sum over cuts exceeds the maximum on %d chains (the maximum is a real saving)" % (ncase, fanout, nch, strict, maxratio, ctrl0, ctrlsum))

T1(); T2(); T3(); T4(); T5(); T6()
print("ALL TESTS PASSED")

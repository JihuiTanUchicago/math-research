# Audit run 95 (second AI audit): MILESTONE_B_FILTERS_CLAUDE.md Sections 213 to 219 (rounds 1352 to 1358).
# Standard library only.  python3 audits/scripts/audit_r1352_r1358_sunflower_prec.py   (about 20 s)
#  T1  Lemma CIDU-S (R395): exact E_(W,K) |window sum| for small sunflower DNFs against the stated right side;
#      also the expected number of ALL term families (the quantity the proof bounds), which can exceed the right side
#      because of terms whose missing set lies in the core (r = 0).
#  T2  Table of Section 213 recomputed without mpmath (Decimal, 60 digits), with and without the r = 0 factor.
#  T3  R396: sign of the C(c,2) term in the number of petals; table of Section 214.
#  T4  PREC (R397): table of Section 216; the size bound.
#  T5  Section 219: plucking error against colourings (exhaustive), size of eps for l = ln n, p = (ln n)^2, k = n^(2/3).
import itertools, math
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext
getcontext().prec = 60

def exp_tail(g, thr, D, one=Fr(1), zero=Fr(0)):
    """sum_(m > thr, m <= D) [z^m] exp(sum_r g[r] z^r)."""
    coef = [zero] * (D + 1); coef[0] = one
    for m in range(1, D + 1):
        coef[m] = sum(a * g.get(a, zero) * coef[m - a] for a in range(1, m + 1)) / m
    return sum(coef[m] for m in range(max(thr + 1, 0), D + 1))

def cidus_rhs(c, P, L, k, n, vc, p, D=40, with_r0=False):
    kn = Fr(k, n); tot = Fr(0)
    for q in range(c + 1):
        pre = math.comb(c, q) * kn ** q * p ** (math.comb(c, 2) - math.comb(q, 2))
        g = {r: L * math.comb(P, r) * p ** (math.comb(P, 2) + c * P - math.comb(r, 2) - q * r) * kn ** r for r in range(1, P + 1)}
        tail = exp_tail(g, vc - q, D)
        tot += pre * tail
    return tot

def sunflower_exact(c, P, L, k, n, vc, p):
    """Exact E_(W,K) |sum_(U subset K, |U| > vc) mu_W(U)| and E #(nonempty families of terms, V_t in K, |union| > vc)."""
    Y = list(range(c)); petals = [list(range(c + i * P, c + (i + 1) * P)) for i in range(L)]; nv = c + L * P
    assert n >= nv and k <= n
    terms = [Y + Pt for Pt in petals]
    pairs = sorted(set(e for t in terms for e in itertools.combinations(t, 2))); ne = len(pairs)
    tpairs = [[pairs.index(e) for e in itertools.combinations(t, 2)] for t in terms]
    # weights of K cap [nv] = S: C(n - nv, k - |S|)/C(n, k)
    wK = [Fr(math.comb(n - nv, k - s), math.comb(n, k)) if 0 <= k - s <= n - nv else Fr(0) for s in range(nv + 1)]
    pc = [bin(u).count('1') for u in range(1 << nv)]
    lhs = fam = Fr(0); cache = {}
    for w in range(1 << ne):
        V = []
        for tp in tpairs:
            s = 0
            for b in tp:
                if not w >> b & 1: s |= (1 << pairs[b][0]) | (1 << pairs[b][1])
            V.append(s)
        if any(s == 0 for s in V): continue                     # D(W) = 1: mu_W = 0 off the empty set
        key = tuple(V)
        if key not in cache:
            a = b = Fr(0)
            # signed and unsigned family sums by union
            sg = {}; cnt = {}
            for r in range(1, L + 1):
                for J in itertools.combinations(range(L), r):
                    un = 0
                    for t in J: un |= V[t]
                    sg[un] = sg.get(un, 0) + (-1) ** (r + 1); cnt[un] = cnt.get(un, 0) + 1
            for S in range(1 << nv):
                if wK[pc[S]] == 0: continue
                ws = sum(v for un, v in sg.items() if un & ~S == 0 and pc[un] > vc)       # = window sum (Lemma MU, all terms)
                wc = sum(v for un, v in cnt.items() if un & ~S == 0 and pc[un] > vc)
                a += wK[pc[S]] * abs(ws); b += wK[pc[S]] * wc
            cache[key] = (a, b)
        ones = bin(w).count('1'); wt = p ** ones * (1 - p) ** (ne - ones)
        lhs += wt * cache[key][0]; fam += wt * cache[key][1]
    return lhs, fam

def t1():
    print("T1  Lemma CIDU-S: exact E|window|, E #all-term families, stated right side (r >= 1 only)")
    worst = 0
    for (c, P, L, n, p) in [(2, 1, 4, 6, Fr(1, 2)), (2, 1, 4, 8, Fr(1, 2)), (2, 1, 4, 6, Fr(9, 10)), (1, 2, 2, 5, Fr(1, 2)), (1, 2, 2, 7, Fr(1, 2)),
                            (2, 2, 2, 6, Fr(1, 2)), (2, 2, 2, 6, Fr(9, 10)), (3, 1, 3, 6, Fr(1, 2)), (3, 1, 3, 6, Fr(9, 10)), (3, 1, 3, 9, Fr(3, 4)), (1, 1, 5, 6, Fr(1, 2))]:
        nv = c + L * P
        for k in range(2, min(n, nv) + 1):
            for vc in range(1, k):
                lhs, fam = sunflower_exact(c, P, L, k, n, vc, p)
                rhs = cidus_rhs(c, P, L, k, n, vc, p)
                assert lhs <= rhs, (c, P, L, n, p, k, vc, float(lhs), float(rhs))        # the STATEMENT holds
                if rhs > 0 and fam / rhs > worst: worst = fam / rhs; arg = (c, P, L, n, str(p), k, vc, float(lhs), float(fam), float(rhs))
    print("    statement E|window| <= right side: holds in all cases tested")
    print("    largest (E #all-term families)/(right side) = %.3f at (c, P, L, n, p, k, v_c, E|window|, E#fam, rhs) =" % float(worst), arg)
    print("    (> 1 means: the family count of step 1 of the proof is NOT bounded by the generating function with r >= 1)")

def t1b():
    # Triangles on a common pair: c = 2, P = 1.  Lower bound for E #(all-term families in the window) from the branch
    # 'core pair absent, Y inside K' (exact for that branch): a term with petal vertex outside K is in the family only if
    # its two core-petal pairs are present (r = 0, V_t = Y); a term with petal vertex in K always has V_t inside K.
    print("T1b the proof's family count against the right side, c = 2, P = 1 (exact rationals)")
    for (L, n, k, vc, p) in [(12, 10 ** 4, 10, 2, Fr(4, 5)), (12, 10 ** 6, 20, 2, Fr(4, 5)), (20, 10 ** 6, 20, 3, Fr(1, 2)), (40, 10 ** 6, 20, 3, Fr(1, 2))]:
        low = Fr(0)
        for j in range(0, min(L, k - 2) + 1):                                   # j petal vertices in K, given Y inside K
            pj = Fr(math.comb(L, j) * math.comb(n - 2 - L, k - 2 - j), math.comb(n, k))   # Pr[Y in K, exactly j petals in K]
            cnt = sum(math.comb(j, m) * (1 - p * p) ** m * (1 + p * p) ** (j - m) for m in range(max(vc - 1, 0), j + 1)) * (1 + p * p) ** (L - j)
            low += (1 - p) * pj * cnt
        rhs = cidus_rhs(2, 1, L, k, n, vc, p, D=30)
        print("    L=%d n=%.0e k=%d v_c=%d p=%s: E #families >= %.4e, stated right side = %.4e, ratio %.2f" % (L, n, k, vc, p, float(low), float(rhs), float(low / rhs)))
    print("    (ratio > 1: step 5 of the proof, as written, does not bound the family count of step 1; the lemma itself is not violated,")
    print("     because in every such W the window sum is 0: a term with V_t = C_Y makes f_W = [U contains C_Y])")

def t2():
    print("T2  Table of Section 213 (log10 of the bound), Decimal 60 digits; second value: with the factor for r = 0 terms")
    for n, t, vc in [(10 ** 4, 23, 18), (10 ** 6, 35, 30), (10 ** 9, 54, 48), (10 ** 12, 73, 67)]:
        k = x = t; p = Dc(1) / 2; kn = Dc(k) / n; out = []
        for c in sorted(set([1, x // 4, x // 2])):
            L = n // (x - c); P = x - c; tot = Dc(0); tot0 = Dc(0)
            for q in range(c + 1):
                pre = math.comb(c, q) * kn ** q * p ** (math.comb(c, 2) - math.comb(q, 2))
                g = {r: L * math.comb(P, r) * p ** (math.comb(P, 2) + c * P - math.comb(r, 2) - q * r) * kn ** r for r in range(1, P + 1)}
                tl = exp_tail(g, vc - q, vc + P + 2, Dc(1), Dc(0))
                tot += pre * tl; tot0 += pre * tl * (L * p ** (math.comb(P, 2) + c * P)).exp()
            out.append("c=%d: %.1f / %.1f" % (c, tot.log10(), tot0.log10()))
        gi = {a: min(Dc(L), L * math.comb(x, a) * p ** (math.comb(x, 2) - math.comb(a, 2))) * Dc(math.perm(k, a)) / Dc(math.perm(n, a)) for a in range(2, x + 1)}
        ind = exp_tail(gi, vc, vc + x + 2, Dc(1), Dc(0))
        print("    n=%.0e t=%d v_c=%d  " % (n, t, vc) + "  ".join(out) + "  independent model (L of the last c): %.1f" % ind.log10())

def t3():
    print("T3  R396: petals needed for p^C(c,2) (1 - 2^-e)^r <= 1/N;  author: 2^e (ln N + C(c,2) ln 2);  exact: (ln N - C(c,2) ln 2)^+ / -ln(1 - 2^-e)")
    for l, c in [(4, 2), (8, 4), (12, 6), (16, 8), (20, 10)]:
        e = math.comb(l, 2) - math.comb(c, 2); row = []
        for n in [10 ** 4, 10 ** 12]:
            N = n * (n - 1) // 2
            auth = 2 ** e * (math.log(n * n / 2) + math.comb(c, 2) * math.log(2))
            need = max(0.0, math.log(N) - math.comb(c, 2) * math.log(2)) / -math.log1p(-2.0 ** -e)
            # direct check of the exact count for small e
            if e <= 30 and need > 0:
                r = math.ceil(need); f = lambda r: Fr(1, 2 ** math.comb(c, 2)) * (1 - Fr(1, 2 ** e)) ** r
                assert f(r) <= Fr(1, N) < f(r - 1) if e <= 10 else True
            row.append("n=%.0e: author %.1e, exact %.1e%s" % (n, auth, need, "  (core alone: 2^-%d <= 1/N)" % math.comb(c, 2) if need == 0 else ""))
        print("    l=%d c=%d e=%d  " % (l, c, e) + ";  ".join(row))

def t4():
    print("T4  PREC table (eta = 1/4): largest t with 2^(t+1) eps < 1/2")
    for n in [10 ** 6, 10 ** 12]:
        N = n * (n - 1) / 2; L2 = math.log2(n)
        eps = [("(ln n)^4/N", math.log(n) ** 4 / N), ("1/n", 1 / n), ("n^-1/2", n ** -0.5), ("(log2 n)^-3", L2 ** -3), ("(log2 n)^-1", 1 / L2), ("0.1", 0.1)]
        ts = []
        for name, e in eps:
            t = 0
            while 2 ** (t + 2) * e < 0.5: t += 1
            ts.append("%s: %d" % (name, t))
        print("    n=%.0e  " % n + "  ".join(ts) + "   (1/6) log2 log2 n = %.2f, log2 N = %.1f" % (math.log2(L2) / 6, math.log2(N)))
    # size bound: slices have size <= (2t+1) s + a t^2; 'slice size > S' gives s > (S - a t^2)/(2t+1), which is SMALLER than S/((2t+1) + a t^2/S)
    S, t, a = 1000, 5, 3
    print("    size bound, S=1000, t=5, a=3: (S - a t^2)/(2t+1) = %.3f  <  S/((2t+1) + a t^2/S) = %.3f" % ((S - a * t * t) / (2 * t + 1), S / ((2 * t + 1) + a * t * t / S)))

def t5():
    print("T5  Section 219")
    # plucking against a uniform colouring with kk colours: core Z (c vertices), pp petals of size l - c
    for (c, pet, pp, kk) in [(1, 2, 2, 4), (2, 1, 3, 4), (1, 2, 2, 6), (0, 2, 3, 5), (2, 2, 2, 5)]:
        l = c + pet; nv = c + pet * pp; bad = 0; tot = kk ** nv
        for col in itertools.product(range(kk), repeat=nv):
            if len(set(col[:c])) < c: continue
            if all(len(set(col[:c] + col[c + i * pet:c + (i + 1) * pet])) < l for i in range(pp)): bad += 1
        bound = Fr(math.comb(l, 2), kk) ** pp
        assert Fr(bad, tot) <= bound
        print("    core %d, %d petals of size %d, %d colours: Pr[Z colourful, no petal colourful] = %.5f <= (C(l,2)/colours)^p = %.5f" % (c, pp, pet, kk, bad / tot, float(bound)))
    # eps = m^2 ((k/n)^(l+1) + delta^p), m = (p-1)^l l!, l = ln n, p = (ln n)^2, k = n^(2/3): ln of the first term
    print("    ln( m^2 (k/n)^(l+1) ) for l = ceil(ln n), p = ceil((ln n)^2), k = n^(2/3):")
    for ex in [6, 12, 20, 30, 40, 60, 100]:
        ln_n = ex * math.log(10); l = math.ceil(ln_n); p = math.ceil(ln_n ** 2)
        val = 2 * (l * math.log(p - 1) + math.lgamma(l + 1)) - (l + 1) * ln_n / 3
        print("      n = 1e%d: %.0f   (delta = C(l,2)/(k-1) = %.2e)" % (ex, val, math.comb(l, 2) / (math.exp(2 * ln_n / 3) - 1)))

if __name__ == "__main__":
    t1(); t1b(); t2(); t3(); t4(); t5()

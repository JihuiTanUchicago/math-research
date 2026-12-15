#!/usr/bin/env python3
"""Second AI audit, run 256: proofs/HARDNESS_MAGNIFICATION_SECRET_SHARING_MASK_LEAKAGE_CHATGPT.md (round 48).
Python 3 standard library only.  Vectors over F_2 are bitmask integers.
T1 Lemma A (syndrome recovery), linear and affine case, with a control.
T2 Theorem C (full support => conjunction), exhaustive over small linear schemes, with a control.
T3 Section 5 (both constant fills, direction space proper) and Proposition D (completion from the W oracle).
T4 zero-fill sandwich is a pointwise identity (checked on random partial tables).
T5 parameter arithmetic of Theorem B and Proposition D, including the count of copies (m t against nu t).
"""
import random, itertools, math
from fractions import Fraction
rnd = random.Random(256)
par = lambda x: bin(x).count("1") & 1

def span(vs):
    S = {0}
    for v in vs:
        if v not in S:
            S |= {s ^ v for s in S}
    return S

def perp(S, t):
    return [h for h in range(1 << t) if all(par(h & s) == 0 for s in S)]

# ---- common toy model: t slots, seed of d bits, design sets S_a (size ell, pairwise intersections <= rho)
DESIGN = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]   # d = 6, ell = 3, rho = 1
D, ELL, RHO = 6, 3, 1
assert all(len(set(a) & set(b)) <= RHO for a, b in itertools.combinations(DESIGN, 2))

def restrict(z, S):            # z|S as an ELL-bit integer
    return sum(((z >> c) & 1) << i for i, c in enumerate(S))

def Y(F, kmap, z):             # the encryption pad Y_j(z) in F_2^t
    return sum(F[kmap[a]][restrict(z, DESIGN[a])] << a for a in range(len(kmap)))

def recover(member, t, h, astar, offset, advice):
    """Lemma A decoder: returns the truth table of F_{k(astar)} from a membership oracle member(z, xi)."""
    out = []
    Sstar = DESIGN[astar]
    for u in range(1 << ELL):
        z = sum(((u >> i) & 1) << c for i, c in enumerate(Sstar))      # other seed coordinates zero
        xi = next(x for x in range(1 << t) if member(z, x))            # support never empty
        val = par(h & xi) ^ offset
        for a in range(t):
            if a != astar and (h >> a) & 1:
                common = [c for c in DESIGN[a] if c in Sstar]
                key = tuple((z >> c) & 1 for c in common)              # at most RHO bits of u
                val ^= advice[a][key]
        out.append(val)
    return out

def make_advice(F, kmap, t, astar):
    adv = {}
    Sstar = DESIGN[astar]
    for a in range(t):
        if a == astar: continue
        common = [c for c in DESIGN[a] if c in Sstar]
        tab = {}
        for bits in itertools.product((0, 1), repeat=len(common)):
            z = sum(b << c for b, c in zip(bits, common))
            tab[bits] = F[kmap[a]][restrict(z, DESIGN[a])]
        assert len(tab) <= 1 << RHO
        adv[a] = tab
    return adv

def t1():
    t, q, m = 4, 2, 3
    ok = bad = tested = ctrl_fail = ctrl = 0
    aff_ok = aff = 0
    for _ in range(600):
        cols = [rnd.randrange(1 << t) for _ in range(1 + q)]          # G(b, r) = b*cols[0] + sum r_i cols[i]
        V = span(cols[1:]); L = span(cols)
        F = [[rnd.randrange(2) for _ in range(1 << ELL)] for _ in range(m)]
        kmap = [rnd.randrange(m) for _ in range(t)]
        W = lambda z, xi: (xi ^ Y(F, kmap, z)) in L
        for h in perp(L, t):
            if h == 0: continue
            for astar in range(t):
                if (h >> astar) & 1:
                    tested += 1
                    got = recover(W, t, h, astar, 0, make_advice(F, kmap, t, astar))
                    if got == F[kmap[astar]]: ok += 1
                    else: bad += 1
        # control: a vector h outside L^perp
        nonchecks = [h for h in range(1, 1 << t) if h not in perp(L, t)]
        if nonchecks:
            h = rnd.choice(nonchecks); astar = next(a for a in range(t) if (h >> a) & 1)
            ctrl += 1
            if recover(W, t, h, astar, 0, make_advice(F, kmap, t, astar)) != F[kmap[astar]]: ctrl_fail += 1
        # affine case: Z_b = [xi + Y in u0 + V], u0 = b*cols[0]
        for b in (0, 1):
            u0 = cols[0] * b
            Lb = {u0 ^ v for v in V}
            Zb = lambda z, xi: (xi ^ Y(F, kmap, z)) in Lb
            for h in perp(V, t):
                if h == 0: continue
                for astar in range(t):
                    if (h >> astar) & 1:
                        aff += 1
                        if recover(Zb, t, h, astar, par(h & u0), make_advice(F, kmap, t, astar)) == F[kmap[astar]]:
                            aff_ok += 1
    print("T1 Lemma A: linear case %d/%d exact recoveries (failures %d); affine case (Z_0, Z_1) %d/%d; "
          "control (h not a parity check): recovery wrong in %d of %d trials; advice per slot <= 2^rho = %d bits"
          % (ok, tested, bad, aff_ok, aff, ctrl_fail, ctrl, 1 << RHO))
    assert bad == 0 and aff_ok == aff and ctrl_fail > 0

def set_partitions(xs):
    if not xs:
        yield []; return
    first, rest = xs[0], xs[1:]
    for p in set_partitions(rest):
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]
        yield [[first]] + p

def t2():
    total = full = conj = nonconj_ctrl = perfect_checked = 0
    for t in (1, 2, 3, 4):
        for q in range(0, 4):
            if t * (1 + q) > 16: continue
            partitions = list(set_partitions(list(range(t))))
            for colsT in itertools.product(range(1 << t), repeat=1 + q):
                g, rc = colsT[0], colsT[1:]
                V = span(rc)
                if g in V: continue                       # full party set must reconstruct b
                total += 1
                surj = len(V) * 2 == 1 << t
                for P in partitions:
                    masks = [sum(1 << c for c in blk) for blk in P]
                    rec = {}
                    for T in range(1 << len(P)):
                        M = sum(masks[i] for i in range(len(P)) if (T >> i) & 1)
                        VT = span([c & M for c in rc])
                        rec[T] = (g & M) not in VT        # view determines b  <=> g_T not in V_T
                        # perfectness of linear schemes (either reconstruct, or identical view distributions):
                        # if g_T in V_T the views for b = 0, 1 are V_T and g_T + V_T = V_T, uniform on both.
                    if surj:
                        full += 1
                        mand = [i for i in range(len(P)) if not rec[(1 << len(P)) - 1 - (1 << i)]]
                        mm = sum(1 << i for i in mand)
                        assert mand, "mandatory set empty"
                        assert all(rec[T] == ((T & mm) == mm) for T in rec), (colsT, P)
                        conj += 1
                    else:
                        minimal = [T for T in rec if rec[T] and not any(rec[T2] for T2 in rec if T2 != T and T2 & T == T2)]
                        if len(minimal) > 1: nonconj_ctrl += 1
    # explicit brute-force check of perfectness on the two examples of the text
    def views(cols, t, M, b):
        q = len(cols) - 1
        d = {}
        for r in range(1 << q):
            s = (cols[0] if b else 0)
            for i in range(q):
                if (r >> i) & 1: s ^= cols[1 + i]
            d[s & M] = d.get(s & M, 0) + 1
        return d
    andc = (0b10, 0b11)      # shares (r, b + r): bit0 = r, bit1 = b + r
    orc = (0b11,)            # shares (b, b)
    a_single = all(views(andc, 2, M, 0) == views(andc, 2, M, 1) for M in (1, 2))
    a_full = set(views(andc, 2, 3, 0)) | set(views(andc, 2, 3, 1)) == {0, 1, 2, 3}
    o_supp = set(views(orc, 2, 3, 0)) | set(views(orc, 2, 3, 1))
    print("T2 Theorem C: %d linear schemes (t <= 4, up to 3 random bits) correct on the full set; with every set "
          "partition into parties: %d (scheme, partition) pairs of full support, all %d are conjunctions of a "
          "nonempty mandatory set; control: %d pairs without full support have >= 2 minimal authorised sets; "
          "AND example: full support %s, single parties private %s; OR example support %s"
          % (total, full, conj, nonconj_ctrl, a_full, a_single, sorted(o_supp)))
    assert full == conj and nonconj_ctrl > 0 and a_full and a_single and o_supp == {0, 3}

def t3():
    t, q, m, nu = 4, 2, 3, 3
    inst = allactive = 0; pts = 0; orq = 0
    for _ in range(400):
        F = [[rnd.randrange(2) for _ in range(1 << ELL)] for _ in range(m)]
        forms = []
        for j in range(nu):
            while True:
                cols = [rnd.randrange(1 << t) for _ in range(1 + q)]
                V = span(cols[1:])
                if cols[0] not in V: break
            kmap = [rnd.randrange(m) for _ in range(t)]
            forms.append((cols, V, span(cols), kmap))
        inst += 1
        # Section 5: direction space proper; C_0 = Z_1 and C_1 = 1 - Z_0 are completions
        for (cols, V, L, kmap) in forms:
            assert len(V) < 1 << t and len(perp(V, t)) > 1
            for z in range(1 << D):
                y = Y(F, kmap, z)
                for xi in range(1 << t):
                    s = xi ^ y
                    Z0 = s in V; Z1 = (s ^ cols[0]) in V
                    assert not (Z0 and Z1)
                    if Z0 or Z1:
                        label = 1 if Z1 else 0
                        assert int(Z1) == label and 1 - int(Z0) == label
                    pts += 1
        # Proposition D: active set of the full mask
        choice = {}
        for j, (cols, V, L, kmap) in enumerate(forms):
            for h in perp(L, t):
                if h == 0: continue
                for a in range(t):
                    if (h >> a) & 1 and kmap[a] not in choice:
                        choice[kmap[a]] = (j, h, a)
        used = {k for f in forms for k in f[3]}
        if set(choice) != used: continue
        allactive += 1
        W = lambda j, z, xi: (xi ^ Y(F, forms[j][3], z)) in forms[j][2]
        # W-oracle circuit for F_k: OR of the queries with h.xi = 1, then XOR of the small tables
        Fhat = {}
        for k, (j, h, astar) in choice.items():
            adv = make_advice(F, forms[j][3], t, astar)
            tab = []
            for u in range(1 << ELL):
                z = sum(((u >> i) & 1) << c for i, c in enumerate(DESIGN[astar]))
                val = int(any(W(j, z, xi) for xi in range(1 << t) if par(h & xi)))
                assert val == par(h & Y(F, forms[j][3], z)); orq += 1
                for a in range(t):
                    if a != astar and (h >> a) & 1:
                        val ^= adv[a][tuple((z >> c) & 1 for c in DESIGN[a] if c in DESIGN[astar])]
                tab.append(val)
            Fhat[k] = tab
            assert tab == F[k]
        # completion: decode the shares with the recovered F_k and apply the reconstruction functional
        for j, (cols, V, L, kmap) in enumerate(forms):
            rec = next(h for h in perp(V, t) if par(h & cols[0]))          # h.s = b on L_j
            for z in range(1 << D):
                y = sum(Fhat[kmap[a]][restrict(z, DESIGN[a])] << a for a in range(t))
                for xi in range(1 << t):
                    s = xi ^ y
                    if s in L:
                        assert par(rec & s) == (0 if s in V else 1)
    print("T3 Section 5: %d instances (3 formulas each), %d addresses: supports of the two labels disjoint, "
          "direction space proper, zero fill = Z_1 and one fill = 1 - Z_0 agree with the labels on the support. "
          "Proposition D: %d instances with every used variable active; OR over the queries with h.xi = 1 equals "
          "h.Y in all %d cases; the W-oracle circuits recover every F_k and the completion agrees with the "
          "labels on the whole support" % (inst, pts, allactive, orq))
    assert allactive > 20

def t4():
    n = 6; cnt = 0
    for _ in range(2000):
        mask = [rnd.randrange(2) for _ in range(1 << n)]
        comp = [rnd.randrange(2) for _ in range(1 << n)]
        part = [c if mk else None for c, mk in zip(comp, mask)]
        Z = [c & mk for c, mk in zip(comp, mask)]                     # completion AND mask
        assert all(p is None or p == zz for p, zz in zip(part, Z))     # Z is a completion
        assert Z == [(p or 0) for p in part]                           # and it is the zero fill
        cnt += 1
    print("T4 zero fill = (any completion) AND mask, and the zero fill is itself a completion: %d random partial tables" % cnt)

def t5():
    rows = []
    for e in (16, 64, 256, 1024, 4096, 2 ** 14, 2 ** 16):          # m = 2^e
        for wexp in (0, 1):                                         # wmax = 1 or m
            lm = e; Delta = int(math.isqrt(e)); lw = wexp * e
            ll = 4 * (lm + math.log2(Delta) + lw)                   # log2 lambda, lambda = (m Delta wmax)^4
            lrho = (lw + ll) / 2                                    # log2 2^rho = log2 sqrt(wmax lambda)
            t = Delta * Delta + Delta
            ell = 2 * (lw + ll); d = 10 * ell
            lnu = ll / 2                                            # nu = sqrt(lambda), the largest value allowed
            logN = lnu + d + t
            # Theorem B: Delta^2 sqrt(wmax lambda) / lambda
            thmB = 2 * math.log2(Delta) + lrho - ll
            target = ll - math.log2(ll)                             # log2 (lambda / log lambda)
            def lsum(*xs): 
                M = max(xs); return M + math.log2(sum(2 ** (x - M) for x in xs))
            core = lsum(t + math.log2(logN), math.log2(t * (1 + lrho)) + lrho)
            cost_mt = lsum(lm + math.log2(t) + core, lnu + math.log2(t * (lnu + 1)))
            cost_nut = lsum(lnu + math.log2(t) + core, lnu + math.log2(t * (lnu + 1)))
            rows.append((e, wexp, thmB, cost_mt - target, cost_nut - target))
    print("T5 parameters (log2 of ratios; m = 2^e, lambda = (m Delta wmax)^4, nu = sqrt(lambda), 2^rho = sqrt(wmax lambda), t = Delta^2 + Delta):")
    print("     e      wmax  Delta^2 2^rho/lambda   Prop D cost/(lambda/log lambda), m t copies   same with nu t copies")
    for e, wexp, a, b, c in rows:
        print("  %6d   %4s   %12.1f   %28.1f   %28.1f" % (e, "m" if wexp else "1", a, b, c))
    # asymptotically: first two columns -> -infinity; third column does not (it grows like log2 of polylog factors)
    assert rows[-1][2] < -1000 and rows[-1][3] < -1000 and rows[-1][4] > 0 and rows[-2][4] > 0
    # counting bound of Theorem B: union over 2^m subsets
    for mm in (1, 5, 50):
        assert Fraction(2 ** mm, 2 ** (2 * mm)) == Fraction(1, 2 ** mm)
    print("   union bound: 2^m subsets, each failing with probability < 2^(-2m): total < 2^(-m)")

t1(); t2(); t3(); t4(); t5()
print("ALL TESTS PASSED")

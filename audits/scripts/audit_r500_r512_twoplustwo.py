#!/usr/bin/env python3
"""Second AI audit, run 54: independent checks for rounds 500 to 512 of
proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md (2 + 2 additivity, R091).

Standard library only. Nothing is imported from experiments/.
Algebra: exterior algebra over F2 = squarefree commutative algebra with x^2 = 0;
a polynomial is a set of bitmask monomials; a linear form is a bitmask of variables.

Modes (python3 audit_r500_r512_twoplustwo.py <mode>):
  table    deficiency table of round 507, killer counts, shape classification
  rank4    case (iii) rank 4 of round 509, for ALL pairs (K1, K2) of 2-dim killers,
           isotropic and symplectic kernels, without SAT (annihilator method)
  diag     diagonal graph killers of round 507: first order (FO)
  control  planted 3-pair decompositions must pass FO and the second-order test SO
  graph    graph killers of round 508: counts, FO, and SO on FO survivors
           (optional arguments: number of sampled planes, number of SO-tested survivors)
"""
import sys, itertools, random, time

A6 = [(0, 2, 4), (0, 2, 5), (0, 3, 5), (1, 2, 5), (1, 3, 4)]
B6 = [(0, 4, 5), (1, 2, 3)]


def poly(monos, shift=0):
    P = set()
    for m in monos:
        b = 0
        for i in m:
            b |= 1 << (i + shift)
        P ^= {b}
    return P


def pmul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                m = a | b
                if m in R:
                    R.remove(m)
                else:
                    R.add(m)
    return R


def bits(x):
    i = 0
    while x:
        if x & 1:
            yield i
        x >>= 1
        i += 1


def lin(mask):
    return {1 << i for i in bits(mask)}


def substitute(T, sub):
    """sub: variable index -> linear form mask (variables not in sub unchanged)."""
    R = set()
    cache = {}
    for m in T:
        P = {0}
        for i in bits(m):
            if i not in cache:
                cache[i] = lin(sub[i]) if i in sub else {1 << i}
            P = pmul(P, cache[i])
        R ^= P
    return R


def rref(vs):
    """Reduced basis; pivot = lowest set bit, each pivot bit occurs in one vector only."""
    bas = []
    for v in vs:
        for b in bas:
            if v & (b & -b):
                v ^= b
        if v:
            low = v & -v
            bas = [b ^ v if b & low else b for b in bas]
            bas.append(v)
    return sorted(bas)


def reduce_mod(T, K):
    """Returns (B, T') where B = rref(K) and T' is T after x_pivot := y + rest;
    the variable index of the pivot now stands for the basis form B[i]."""
    B = rref(K)
    sub = {}
    for b in B:
        p = (b & -b).bit_length() - 1
        sub[p] = b
    return B, substitute(T, sub)


def modk(T, K):
    """T modulo the ideal of K, as a polynomial in the non-pivot variables."""
    B, T2 = reduce_mod(T, K)
    piv = 0
    for b in B:
        piv |= b & -b
    return {m for m in T2 if not m & piv}


def kdata(T, K):
    """None if K is not a killer. Otherwise (B, pivmask, C, t): C[i] forced quadric of B[i]
    (set of masks in the non-pivot variables), t[(i, j)] linear form mask (K-degree 2 part)."""
    B, T2 = reduce_mod(T, K)
    piv = 0
    pl = []
    for b in B:
        piv |= b & -b
        pl.append(b & -b)
    C = [set() for _ in B]
    t = {}
    for m in T2:
        y = m & piv
        if y == 0:
            return None
        c = bin(y).count("1")
        if c == 1:
            C[pl.index(y)] ^= {m ^ y}
        elif c == 2:
            i, j = sorted(pl.index(1 << k) for k in bits(y))
            t[(i, j)] = t.get((i, j), 0) ^ (m ^ y)
    return B, piv, C, t


def vec(P):
    v = 0
    for m in P:
        v |= 1 << m
    return v


def add(bas, v):
    while v:
        h = v.bit_length() - 1
        if h in bas:
            v ^= bas[h]
        else:
            bas[h] = v
            return True
    return False


def inspan(bas, v):
    while v:
        h = v.bit_length() - 1
        if h in bas:
            v ^= bas[h]
        else:
            return False
    return True


def nullspace(vs):
    """Basis of {c : sum c_i vs[i] = 0} as bitmasks over indices."""
    m = len(vs)
    bas = {}
    out = []
    for i, v in enumerate(vs):
        w = (v << m) | (1 << i)
        while True:
            h = w.bit_length() - 1
            if h < m:
                out.append(w)
                break
            if h in bas:
                w ^= bas[h]
            else:
                bas[h] = w
                break
    return out


def subspaces(n, d):
    seen = set()
    vecs = range(1, 1 << n)

    def rec(basis, start):
        if len(basis) == d:
            seen.add(tuple(rref(basis)))
            return
        for v in vecs:
            if len(rref(basis + [v])) == len(basis) + 1:
                rec(basis + [v], 0)
    # canonical enumeration through rref keys (small n only)
    if d == 0:
        return [()]
    for combo in itertools.combinations(vecs, d):
        r = rref(list(combo))
        if len(r) == d:
            seen.add(tuple(r))
    return sorted(seen)


def ess(T, n):
    """Number of essential variables of a cubic: rank of v -> d_v T."""
    bas = {}
    r = 0
    for i in range(n):
        d = {m ^ (1 << i) for m in T if m >> i & 1}
        if add(bas, vec(d)):
            r += 1
    return r


def ess_space(T, varlist):
    """Forms (masks) spanning the essential space of T (in the listed variables)."""
    ds = [vec({m ^ (1 << i) for m in T if m >> i & 1}) for i in varlist]
    ns = nullspace(ds)  # dual vectors killing T
    forms = []
    for f in range(1, 1 << len(varlist)):
        if all(bin(f & d).count("1") % 2 == 0 for d in ns):
            forms.append(sum(1 << varlist[k] for k in bits(f)))
    return rref(forms)


# ---------------------------------------------------------------- table
def mode_table():
    for name, T in (("A", poly(A6)), ("B", poly(B6))):
        print("cubic", name, "ess =", ess(T, 6))
        for p in range(0, 4):
            hist = {}
            for K in subspaces(6, p):
                T2 = modk(T, list(K))
                e = ess(T2, 6)
                dfc = (6 - p) - e
                hist[dfc] = hist.get(dfc, 0) + 1
            print("  p =", p, "deficiency histogram", dict(sorted(hist.items())))
        k4 = sum(1 for K in subspaces(6, 4) if not modk(T, list(K)))
        print("  killers of dimension 4:", k4)
    # shape classification from the table (nonzero reductions, c >= 3)
    dfc = {"A": {0: {0}, 1: {0}, 2: {1, 4}, 3: {0, 3}}, "B": {0: {0}, 1: {0, 2}, 2: {1, 4}, 3: {0, 3}}}
    for d in (3, 4, 5, 6):
        for T1, T2 in (("A", "A"), ("A", "B"), ("B", "A"), ("B", "B")):
            shapes = []
            for a in range(0, 4):
                for b in range(0, 4):
                    c = d - a - b
                    if c < 3:
                        continue
                    # nonzero reductions: ess_i = (6 - p) - delta in [3, c]
                    ok1 = any(3 <= (6 - a) - x <= c for x in dfc[T1][a])
                    ok2 = any(3 <= (6 - b) - x <= c for x in dfc[T2][b])
                    # both reductions must be the same cubic: equal ess
                    e1 = {(6 - a) - x for x in dfc[T1][a] if 3 <= (6 - a) - x <= c}
                    e2 = {(6 - b) - x for x in dfc[T2][b] if 3 <= (6 - b) - x <= c}
                    if ok1 and ok2 and e1 & e2:
                        shapes.append((a, b, c))
            print("dim", d, T1 + "+" + T2, "possible graph shapes (a, b, c):", shapes)


# ---------------------------------------------------------------- rank 4
def killers2(T):
    out = []
    for K in subspaces(6, 2):
        kd = kdata(T, list(K))
        if kd:
            out.append(kd)
    return out


def relabel(P, varlist, shift):
    """Rename the listed variables to shift, shift + 1, ..."""
    pos = {v: shift + k for k, v in enumerate(varlist)}
    R = set()
    for m in P:
        R.add(sum(1 << pos[i] for i in bits(m)))
    return R


QUAD8 = [(1 << i) | (1 << j) for i in range(8) for j in range(i + 1, 8)]


LIMIT_N = 10


def is_product(W):
    """W in Lambda^4 of 8 variables. Decide W = A * B with quadrics A, B.
    If W = A B then A W = 0 (A^2 = 0), so A lies in the annihilator N; enumerate N."""
    if not W:
        return True, 0
    prods = [vec(pmul({q}, W)) for q in QUAD8]
    ns = nullspace(prods)
    dimN = len(ns)
    if dimN > LIMIT_N:
        return None, dimN  # undecided by this method within the time box
    wv = vec(W)
    for c in range(1, 1 << dimN):
        a = 0
        for k in bits(c):
            a ^= ns[k]
        Aq = {QUAD8[k] for k in bits(a)}
        bas = {}
        for q in QUAD8:
            add(bas, vec(pmul({q}, Aq)))
        if inspan(bas, wv):
            return True, dimN
    return False, dimN


def mode_rank4():
    kA = killers2(poly(A6))
    kB = killers2(poly(B6))
    print("2-dim killers: A", len(kA), " B", len(kB))
    alt = []  # nondegenerate alternating forms on F2^4: bits over pairs (j<k)
    pairs = list(itertools.combinations(range(4), 2))
    for w in range(1, 64):
        g = dict(zip(pairs, [(w >> i) & 1 for i in range(6)]))
        pf = (g[(0, 1)] & g[(2, 3)]) ^ (g[(0, 2)] & g[(1, 3)]) ^ (g[(0, 3)] & g[(1, 2)])
        if pf:
            alt.append(g)
    assert len(alt) == 28
    planes = subspaces(4, 2)
    assert len(planes) == 35
    # self-test of is_product on planted products and on a known non-product
    rnd = random.Random(1)
    for _ in range(20):
        Aq = {q for q in QUAD8 if rnd.random() < 0.5}
        Bq = {q for q in QUAD8 if rnd.random() < 0.5}
        assert is_product(pmul(Aq, Bq))[0] in (True, None)
    assert not is_product(poly([(0, 1, 2, 3), (4, 5, 6, 7)]))[0]  # strength 2
    for n1, L1, n2, L2 in (("A", kA, "A", kA), ("A", kA, "B", kB), ("B", kB, "B", kB)):
        t0 = time.time()
        iso_bad = 0
        sym_bad = 0
        zeroW = 0
        undec = 0
        cnt = 0
        dims = {}
        seen = {}
        for (B1, piv1, C1, _) in L1:
            v1 = [i for i in range(6) if not piv1 >> i & 1]
            c1 = [relabel(c, v1, 0) for c in C1]
            for (B2, piv2, C2, _) in L2:
                v2 = [i for i in range(6) if not piv2 >> i & 1]
                c2 = [relabel(c, v2, 4) for c in C2]
                C = c1 + c2  # forced quadrics of the basis of K1 + K2, 8 complement variables
                key = tuple(sorted(tuple(sorted(c)) for c in C1)) + ("|",) + tuple(sorted(tuple(sorted(c)) for c in C2))
                cnt += 1
                if key in seen:
                    continue  # same forced quadrics in the same order of blocks: same tests
                seen[key] = 1
                Cf = {}
                for f in range(1, 16):  # C is linear on K^*
                    P = set()
                    for k in bits(f):
                        P ^= C[k]
                    Cf[f] = P
                # isotropic kernel: plane R of K^* (annihilator of <l3, m3>), complement s1, s2
                for R in planes:
                    r1, r2 = R
                    span = {r1, r2, r1 ^ r2}
                    comp = [f for f in range(1, 16) if f not in span]
                    s1 = comp[0]
                    s2 = next(f for f in comp if f != s1 and (f ^ s1) not in span)
                    bas = {}
                    for q in QUAD8:
                        add(bas, vec(pmul({q}, Cf[r1])))
                        add(bas, vec(pmul({q}, Cf[r2])))
                    if inspan(bas, vec(pmul(Cf[s1], Cf[s2]))):
                        iso_bad += 1
                # symplectic kernel
                for g in alt:
                    W = set()
                    for (j, k), bit in g.items():
                        if bit:
                            W ^= pmul(C[j], C[k])
                    if not W:
                        zeroW += 1
                    isp, dn = is_product(W)
                    dims[dn] = dims.get(dn, 0) + 1
                    if isp is None:
                        undec += 1
                    elif isp:
                        sym_bad += 1
        print("%s+%s: %d killer pairs (%d distinct forced-quadric data); isotropic slots NOT excluded: %d of %d;"
              " symplectic W zero: %d, W a product: %d, undecided (annihilator too large): %d, of %d; annihilator dimensions %s; %.0f s"
              % (n1, n2, cnt, len(seen), iso_bad, 35 * len(seen), zeroW, sym_bad, undec, 28 * len(seen),
                 dict(sorted(dims.items())), time.time() - t0))


# ---------------------------------------------------------------- FO / SO on 6-dim killers
PAIRS6 = list(itertools.combinations(range(6), 2))
PIDX = {p: i for i, p in enumerate(PAIRS6)}


def matchings(items):
    if not items:
        yield []
        return
    a = items[0]
    for k in range(1, len(items)):
        b = items[k]
        rest = items[1:k] + items[k + 1:]
        for m in matchings(rest):
            yield [(a, b)] + m


MATCH = [sum(1 << PIDX[p] for p in m) for m in matchings(list(range(6)))]
assert len(MATCH) == 15


def fullrank(pi):
    pf = 0
    for m in MATCH:
        if pi & m == m:
            pf ^= 1
    return pf


def fo(C):
    """All alternating pi (bitmask over PAIRS6) with sum pi_jk C_j C_k = 0; returns (count, full-rank list)."""
    prods = [vec(pmul(C[j], C[k])) for (j, k) in PAIRS6]
    ns = nullspace(prods)
    full = []
    for c in range(1, 1 << len(ns)):
        pi = 0
        for k in bits(c):
            pi ^= ns[k]
        if fullrank(pi):
            full.append(pi)
    return 1 << len(ns), full


def so(C, t, compvars, pi):
    """Second-order test, basis-free form. Unknown linear forms n_jl (j, l in 0..5) in the complement.
    (L) K-degree 2: n_jl + n_lj = t_jl (j < l).
    (S) K-degree 1: for every l: sum_{j != k} pi_jk C_j n_kl = 0 in Lambda^3 of the complement.
    Returns True if the linear system is consistent."""
    nv = len(compvars)
    def u(j, l, v):
        return (j * 6 + l) * nv + v
    CONST = 1 << (36 * nv)
    rows = []
    for j in range(6):
        for l in range(j + 1, 6):
            tt = t.get((j, l), 0)
            for v, x in enumerate(compvars):
                r = (1 << u(j, l, v)) | (1 << u(l, j, v))
                if tt >> x & 1:
                    r |= CONST
                rows.append(r)
    for l in range(6):
        eq = {}
        for (j, k) in PAIRS6:
            if not pi >> PIDX[(j, k)] & 1:
                continue
            for (jj, kk) in ((j, k), (k, j)):
                for q in C[jj]:
                    for v, x in enumerate(compvars):
                        if not q >> x & 1:
                            M = q | (1 << x)
                            eq[M] = eq.get(M, 0) ^ (1 << u(kk, l, v))
        rows.extend(eq.values())
    bas = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if r == CONST:
                return False
            if h == 36 * nv:
                # eliminate on the highest unknown instead of the constant bit
                h = (r ^ CONST).bit_length() - 1
            if h in bas:
                r ^= bas[h]
            else:
                bas[h] = r
                break
    return True


def analyse(T, K, so_too=True):
    kd = kdata(T, K)
    if kd is None:
        return None
    B, piv, C, t = kd
    compvars = [i for i in range(12) if not piv >> i & 1]
    nsol, full = fo(C)
    if not full:
        return ("FO", nsol, 0, 0)
    if not so_too:
        return ("FOpass", nsol, len(full), None)
    passed = sum(1 for pi in full if so(C, t, compvars, pi))
    return ("SO" if passed == 0 else "SURVIVES", nsol, len(full), passed)


def mode_diag():
    for name, T6 in (("A", A6), ("B", B6)):
        T = poly(T6) ^ poly(T6, 6)
        K = [(1 << i) | (1 << (i + 6)) for i in range(6)]
        print("diagonal killer of %s+%s:" % (name, name), analyse(T, K, so_too=False))


def inv6(rows):
    """Inverse of a 6 x 6 matrix over F2 given as row bitmasks (bit c = column c)."""
    aug = [(r << 6) | (1 << i) for i, r in enumerate(rows)]
    for c in range(6):
        p = next(i for i in range(c, 6) if aug[i] >> (6 + c) & 1)
        aug[c], aug[p] = aug[p], aug[c]
        for i in range(6):
            if i != c and aug[i] >> (6 + c) & 1:
                aug[i] ^= aug[c]
    return [a & 63 for a in aug]


def mode_control():
    rnd = random.Random(7)
    ok = 0
    for trial in range(12):
        while True:
            forms = [rnd.randrange(1, 1 << 12) for _ in range(6)]
            if len(rref(forms)) == 6:
                break
        p, q, r, s = [lin(rnd.randrange(1, 1 << 12)) for _ in range(4)]
        extra = {m for m in QUAD12 if rnd.random() < 0.2}
        Aq = [pmul(p, q), pmul(p, r), set()]
        Bq = [pmul(r, s), pmul(q, s), extra]
        S = set()
        T = set()
        for i in range(3):
            S ^= pmul(Aq[i], Bq[i])
            T ^= pmul(lin(forms[2 * i]), Bq[i]) ^ pmul(lin(forms[2 * i + 1]), Aq[i])
        assert not S
        kd = kdata(T, forms)
        assert kd is not None
        B, piv, C, t = kd
        compvars = [i for i in range(12) if not piv >> i & 1]
        # pi of the planted pairing in the basis B: express forms in B
        coords = []
        for f in forms:
            c = 0
            for i, b in enumerate(B):
                if f & (b & -b):
                    c |= 1 << i
            coords.append(c)
        # C = X^T (B_1, A_1, B_2, A_2, ...) with X the coordinate rows of (l_1, m_1, ...), so in the
        # basis B the pairing is pi = Y J Y^T with Y = X^{-1} (an alternating form on K^*).
        Y = inv6(coords)
        pi = 0
        for (j, k) in PAIRS6:
            v = 0
            for i in range(3):
                v ^= ((Y[j] >> (2 * i)) & (Y[k] >> (2 * i + 1)) & 1) ^ ((Y[k] >> (2 * i)) & (Y[j] >> (2 * i + 1)) & 1)
            if v:
                pi ^= 1 << PIDX[(j, k)]
        nsol, full = fo(C)
        assert pi in full, "planted pairing fails FO"
        assert so(C, t, compvars, pi), "planted pairing fails SO"
        ok += 1
    print("planted decompositions passing FO and SO: %d of 12" % ok)


QUAD12 = [(1 << i) | (1 << j) for i in range(12) for j in range(i + 1, 12)]


def gl3():
    out = []
    for rows in itertools.product(range(1, 8), repeat=3):
        if len(rref(list(rows))) == 3:
            out.append(rows)
    assert len(out) == 168
    return out


def side(T6, P, shift):
    """Reduction of the 6-variable cubic modulo P: (lifted basis of the essential space, other
    non-pivot directions), all as masks shifted to the block."""
    B, T2 = reduce_mod(poly(T6), list(P))
    piv = 0
    for b in B:
        piv |= b & -b
    T2 = {m for m in T2 if not m & piv}
    nonpiv = [i for i in range(6) if not piv >> i & 1]
    E = ess_space(T2, nonpiv)
    return [e << shift for e in E], [(1 << i) << shift for i in nonpiv], [b << shift for b in B]


def mode_graph(nplanes, nso):
    rnd = random.Random(11)
    G = gl3()
    for n1, T1, n2, T2 in (("A", A6, "B", B6), ("B", B6, "B", B6)):
        T = poly(T1) ^ poly(T2, 6)
        planes = []
        for P in subspaces(6, 2):
            Tr = modk(poly(T1), list(P))
            if Tr and ess(Tr, 6) == 3:
                planes.append(P)
        forms1 = [P for P in subspaces(6, 1) if ess(modk(poly(T2), list(P)), 6) == 3]
        print("%s+%s shape (2,1): planes of deficiency 1 in %s: %d; forms of deficiency 2 in %s: %d"
              % (n1, n2, n1, len(planes), n2, len(forms1)))
        sample = planes if nplanes >= len(planes) else rnd.sample(planes, nplanes)
        stats = {}
        for P1 in sample:
            P2 = rnd.choice(forms1)
            E1, _, K1 = side(T1, P1, 0)
            E2, _, K2 = side(T2, P2, 6)
            res = {}
            for th in G:
                K = K1 + K2 + [E1[i] ^ sum(E2[k] for k in bits(th[i])) for i in range(3)]
                Kc = K1 + K2
                for i in range(3):
                    f = E1[i]
                    for k in bits(th[i]):
                        f ^= E2[k]
                    Kc.append(f)
                a = analyse(T, Kc, so_too=False)
                assert a is not None, "not a killer"
                res[a[0]] = res.get(a[0], 0) + 1
            key = tuple(sorted(res.items()))
            stats[key] = stats.get(key, 0) + 1
        print("   per plane (168 killers each), FO outcome histogram over %d planes:" % len(sample), stats)
        # SO on FO survivors, sampled
        done = 0
        surv = 0
        npi = 0
        tries = 0
        while done < nso and tries < 20000:
            tries += 1
            P1 = rnd.choice(planes)
            P2 = rnd.choice(forms1)
            E1, _, K1 = side(T1, P1, 0)
            E2, _, K2 = side(T2, P2, 6)
            th = rnd.choice(G)
            Kc = K1 + K2
            for i in range(3):
                f = E1[i]
                for k in bits(th[i]):
                    f ^= E2[k]
                Kc.append(f)
            a = analyse(T, Kc, so_too=False)
            if a[0] == "FO":
                continue
            a = analyse(T, Kc)
            done += 1
            npi += a[2]
            if a[0] == "SURVIVES":
                surv += 1
        print("   SO on %d sampled FO-passing killers (%d full-rank pi in all): surviving SO: %d" % (done, npi, surv))
    # B+B (1,1)
    T = poly(B6) ^ poly(B6, 6)
    E1, N1, K1 = side(B6, (1,), 0)
    E2, N2, K2 = side(B6, (1,), 6)
    W1 = [w for w in (N1[0], N1[1], N1[2], N1[3], N1[0] ^ N1[1]) ]
    # non-pivot variables outside the essential space
    def outside(E, N):
        span = set()
        for c in range(8):
            v = 0
            for k in bits(c):
                v ^= E[k]
            span.add(v)
        allv = set()
        for c in range(1, 1 << len(N)):
            v = 0
            for k in bits(c):
                v ^= N[k]
            allv.add(v)
        reps = {}
        for v in allv - span:
            cl = min(v ^ s for s in span)
            reps[cl] = 1
        return sorted(reps), sorted(span)
    O1, S1 = outside(E1, N1)
    O2, S2 = outside(E2, N2)
    assert len(O1) == 3 and len(O2) == 3
    allk = set()
    counts = {}
    passing = []
    t0 = time.time()
    for th in G:
        g = []
        for i in range(3):
            f = E1[i]
            for k in bits(th[i]):
                f ^= E2[k]
            g.append(f)
        for w1 in O1:
            for w2 in O2:
                for e in S2:
                    Kc = K1 + K2 + g + [w1 ^ w2 ^ e]
                    key = tuple(rref(Kc))
                    assert len(key) == 6
                    allk.add(key)
                    a = analyse(T, Kc, so_too=False)
                    assert a is not None
                    counts[a[0]] = counts.get(a[0], 0) + 1
                    if a[0] != "FO":
                        passing.append((Kc, a[2]))
    print("B+B shape (1,1): %d killers generated, %d distinct; FO outcome %s; %.0f s"
          % (sum(counts.values()), len(allk), counts, time.time() - t0))
    hist = {}
    for _, n in passing:
        hist[n] = hist.get(n, 0) + 1
    print("   full-rank FO solutions per FO-passing killer:", dict(sorted(hist.items())))
    sample = passing if nso >= len(passing) else rnd.sample(passing, nso)
    surv = 0
    t0 = time.time()
    for Kc, _ in sample:
        if analyse(T, Kc)[0] == "SURVIVES":
            surv += 1
    print("   SO on %d of the %d FO-passing killers: surviving SO: %d; %.0f s" % (len(sample), len(passing), surv, time.time() - t0))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "table"
    if mode == "table":
        mode_table()
    elif mode == "rank4":
        mode_rank4()
    elif mode == "diag":
        mode_diag()
    elif mode == "control":
        mode_control()
    elif mode == "graph":
        mode_graph(int(sys.argv[2]) if len(sys.argv) > 2 else 12, int(sys.argv[3]) if len(sys.argv) > 3 else 40)

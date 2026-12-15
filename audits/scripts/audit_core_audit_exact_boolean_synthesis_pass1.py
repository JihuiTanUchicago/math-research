#!/usr/bin/env python3
"""Second AI audit, run 256: proofs/HARDNESS_MAGNIFICATION_CORE_AUDIT_EXACT_BOOLEAN_SYNTHESIS_CHATGPT.md (round 61).
Python 3 standard library only.  ANF = set of bitmask monomials; truth tables = lists / ints.
V1 Theorem C for d = 2..5: Cauchy-Binet identity (2), matching formula (3), no constant Boolean difference.
V2 normal form behind the bound M >= n/2 (random XOR-AND circuits), and the d = 4 data of Section 5.
V3 Theorem B, formula (1), against a direct search for n = 3 (all 256 functions).
V4 Section 3: the tuple relation with a nonadaptive verifier (total, and the witness contains the old answer).
"""
import itertools, random
rnd = random.Random(61)

def mobius(tt, n):                      # truth table <-> ANF coefficients (involution)
    a = list(tt)
    for i in range(n):
        b = 1 << i
        for x in range(1 << n):
            if x & b: a[x] ^= a[x ^ b]
    return a

def anf_mul(P, Q):                      # Boolean ring: monomial product = union
    R = set()
    for p in P:
        for q in Q:
            R ^= {p | q}
    return R

def det2(M, d):                         # determinant over F_2 of a list of row bitmasks
    M = list(M); 
    for c in range(d):
        piv = next((r for r in range(c, d) if (M[r] >> c) & 1), None)
        if piv is None: return 0
        M[c], M[piv] = M[piv], M[c]
        for r in range(c + 1, d):
            if (M[r] >> c) & 1: M[r] ^= M[c]
    return 1

def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r

def matchings(vs):
    if not vs:
        yield []; return
    v, rest = vs[0], vs[1:]
    for m in matchings(rest): yield m
    for i, w in enumerate(rest):
        for m in matchings(rest[:i] + rest[i + 1:]): yield [(v, w)] + m

def family(d):
    pairs = list(itertools.combinations(range(d), 2))
    n = d + len(pairs)
    pidx = {p: d + i for i, p in enumerate(pairs)}
    cols = [1 << i for i in range(d)] + [(1 << i) | (1 << j) for i, j in pairs]     # columns of A
    ymask = [sum(1 << a for a in range(n) if (cols[a] >> i) & 1) for i in range(d)]   # y_i as a linear form in x
    return pairs, n, pidx, cols, ymask

def v1():
    for d in (2, 3, 4, 5):
        pairs, n, pidx, cols, ymask = family(d)
        # F_d := degree-d part of prod y_i, ANF in x
        P = {0}
        for i in range(d):
            P = anf_mul(P, {1 << a for a in range(n) if (ymask[i] >> a) & 1})
        F = {mo for mo in P if bin(mo).count("1") == d}
        # coefficients = det(A_S)
        cnt = 0
        for S in itertools.combinations(range(n), d):
            rows = [sum(((cols[a] >> i) & 1) << c for c, a in enumerate(S)) for i in range(d)]
            mo = sum(1 << a for a in S)
            assert det2(rows, d) == (mo in F); cnt += 1
        # (2): F(x) = det(A diag(x) A^T) at every Boolean point
        coef = [0] * (1 << n)
        for mo in F: coef[mo] = 1
        ttF = mobius(coef, n)
        par = lambda v: bin(v).count("1") & 1
        ttG = [0] * (1 << n)            # table of F in (y,z) coordinates: index u = (y, z)
        for x in range(1 << n):
            y = [par(x & ymask[i]) for i in range(d)]
            M = [0] * d
            for i in range(d): M[i] |= y[i] << i
            for (i, j) in pairs:
                if (x >> pidx[(i, j)]) & 1:
                    M[i] |= 1 << j; M[j] |= 1 << i
            assert det2(M, d) == ttF[x]
            u = sum(y[i] << i for i in range(d)) | (x >> d << d)
            ttG[u] = ttF[x]
        # (3): ANF in (y,z) = sum over matchings
        anfG = {u for u, c in enumerate(mobius(ttG, n)) if c}
        want = set()
        for m in matchings(list(range(d))):
            covered = {v for e in m for v in e}
            want.add(sum(1 << pidx[e] for e in m) | sum(1 << i for i in range(d) if i not in covered))
        ok3 = anfG == want
        assert ok3
        # no nonzero direction with constant Boolean difference (certificate: two points with different differences)
        const_dirs = []
        for v in range(1, 1 << n):
            c0 = ttG[0] ^ ttG[v]
            if all((ttG[u] ^ ttG[u ^ v]) == c0 for u in range(1 << n)) if d <= 4 else \
               not any((ttG[u] ^ ttG[u ^ v]) != c0 for u in range(1 << n)):
                const_dirs.append(v)
        # control: the product P itself (a function of the d forms y_i) has 2^(n-d) - 1 such directions
        ttP = [int(u & ((1 << d) - 1) == (1 << d) - 1) for u in range(1 << n)]
        ctrl = sum(1 for v in range(1, 1 << n)
                   if len({ttP[u] ^ ttP[u ^ v] for u in range(1 << n)}) == 1) if d <= 4 else None
        print("V1 d = %d, n = %d: %d monomials of degree d in F_d (all %d coefficients = det(A_S)); F_d = det(A diag(x) A^T) "
              "on all %d points; ANF in (y,z) = %d matching monomials: %s; nonzero directions with constant difference: %d "
              "(control, the product P: %s); bound ceil(n/2) = %d against d - 1 = %d"
              % (d, n, len(F), cnt, 1 << n, len(want), ok3, len(const_dirs), ctrl, (n + 1) // 2, d - 1))
        if d >= 3: assert not const_dirs
        else: assert const_dirs
        if d == 4:
            assert len(F) == 125
            ypairs = pairs
            rows = []
            for (i, j) in ypairs:                # row: y-quadratic y_i y_j ; column: z pair
                r = 0
                for c, (k, l) in enumerate(pairs):
                    mo = (1 << i) | (1 << j) | (1 << pidx[(k, l)])
                    if mo in anfG: r |= 1 << c
                rows.append(r)
            quart = [mo for mo in anfG if bin(mo).count("1") == 4]
            print("   d = 4 data: 125 quartic monomials in x: True; only quartic monomial in (y,z): %s; mixed cubic rows "
                  "(y-pairs 12,13,14,23,24,34 against z-pairs 12,...,34, first pair = lowest bit): %s, rank %d"
                  % (quart == [0b1111], rows, rank2(rows)))
            assert quart == [0b1111] and rank2(rows) == 6 and rows == [32, 16, 8, 4, 2, 1]

def v2():
    n, M, trials = 7, 3, 3000
    for _ in range(trials):
        # wires: constant, n inputs, then AND outputs; each AND input = random affine combination of earlier wires
        forms = []                       # original-input linear parts of the 2M AND inputs
        def run(x):
            vals = [1] + [(x >> i) & 1 for i in range(n)]
            for g in range(M):
                a = sum(vals[i] for i in range(len(vals)) if (sel[g][0] >> i) & 1) & 1
                b = sum(vals[i] for i in range(len(vals)) if (sel[g][1] >> i) & 1) & 1
                vals.append(a & b)
            return sum(vals[i] for i in range(len(vals)) if (outsel >> i) & 1) & 1
        sel = [(rnd.randrange(1 << (1 + n + g)), rnd.randrange(1 << (1 + n + g))) for g in range(M)]
        outsel = rnd.randrange(1 << (1 + n + M))
        for g in range(M):
            for s in sel[g]: forms.append((s >> 1) & ((1 << n) - 1))
        v = next(v for v in range(1, 1 << n) if all(bin(v & f).count("1") % 2 == 0 for f in forms))   # 2M < n
        tt = [run(x) for x in range(1 << n)]
        assert len({tt[x] ^ tt[x ^ v] for x in range(1 << n)}) == 1
    print("V2 normal form: %d random XOR-AND circuits with n = %d, M = %d (2M < n): the direction killed by the 2M "
          "input linear forms always has a constant Boolean difference" % (trials, n, M))

def v3():
    n = 3; N = 8; FULL = 255
    xs = [sum(((x >> i) & 1) << x for x in range(N)) for i in range(n)]
    A = set()
    for c in range(16):
        t = FULL if c & 1 else 0
        for i in range(n):
            if (c >> (i + 1)) & 1: t ^= xs[i]
        A.add(t)
    def span_tt(S):
        R = {0}
        for s in S:
            if s not in R: R |= {r ^ s for r in R}
        return R
    # direct search: p first-layer ANDs of affine forms, r second-layer ANDs of elements of span(A, first gates)
    direct = {}
    first = sorted({a & b for a in A for b in A})
    seenS1 = {}
    for p in range(0, 4):
        for gs in itertools.combinations(first, p):
            S1 = frozenset(span_tt(list(A) + list(gs)))
            if S1 in seenS1 and seenS1[S1] <= p: continue
            seenS1[S1] = min(p, seenS1.get(S1, 99))
    for S1, p in seenS1.items():
        prods = {u & w for u in S1 for w in S1}
        reach = set(S1); r = 0
        while True:
            for f in reach:
                if direct.get(f, 99) > p + r: direct[f] = p + r
            if len(reach) == 256 or r == 3: break
            reach = {f ^ q for f in reach for q in prods}; r += 1
    # formula (1): W generated by decomposable quadratics, H_W = A + W, bivectors T on H_W, rank by elimination
    quad = {}                                    # homogeneous quadratic part l1 ^ l2 as a truth table
    lin = [t for t in A if not (t & 1)]          # linear forms (value 0 at x = 0)
    def qpart(tt):
        co = mobius([(tt >> x) & 1 for x in range(N)], n)
        co = [c if bin(m).count("1") == 2 else 0 for m, c in enumerate(co)]
        return sum(b << x for x, b in enumerate(mobius(co, n)))
    decomp = sorted({qpart(a & b) for a in lin for b in lin} - {0})
    Ws = {frozenset(span_tt(gs)) for k in range(0, 4) for gs in itertools.combinations(decomp, k)}
    formula = {}
    nT = 0
    for W in Ws:
        dimW = len(W).bit_length() - 1
        # basis of H_W: affine basis then a basis of W
        basis = [FULL] + xs[:]
        cur = span_tt(basis)
        for w in sorted(W):
            if w not in cur:
                basis.append(w); cur = span_tt(basis)
        H = cur; k = len(basis)
        prs = list(itertools.combinations(range(k), 2))
        img = [basis[i] & basis[j] for i, j in prs]
        best = {}
        for T in range(1 << len(prs)):
            nT += 1
            val = 0; rows = [0] * k
            for e, (i, j) in enumerate(prs):
                if (T >> e) & 1:
                    val ^= img[e]; rows[i] |= 1 << j; rows[j] |= 1 << i
            rk = rank2(rows)
            assert rk % 2 == 0
            if best.get(val, 99) > rk: best[val] = rk
        for val, rk in best.items():
            for h in H:
                f = val ^ h
                c = dimW + rk // 2
                if formula.get(f, 99) > c: formula[f] = c
    agree = all(direct.get(f, 99) == formula.get(f, 98) for f in range(256))
    hist = {}
    for f in range(256): hist[formula[f]] = hist.get(formula[f], 0) + 1
    print("V3 Theorem B, n = 3: %d subspaces W generated by decomposable quadratics, %d bivectors T enumerated (all ranks even); "
          "formula (1) = direct search over circuits of AND-depth <= 2 for all 256 functions: %s; cost histogram %s"
          % (len(Ws), nT, agree, dict(sorted(hist.items()))))
    assert agree

def v4():
    dom = 4; cnt = 0
    keys = [(s, a) for s in range(3) for a in range(dom)]
    for _ in range(20000):
        f = {k: rnd.randrange(dom) for k in keys}
        sols = [(A, B, C) for A in range(dom) for B in range(dom) for C in range(dom)
                if f[(0, 0)] == A and f[(1, A)] == B and f[(2, B)] == C]
        assert len(sols) == 1 and sols[0][2] == f[(2, f[(1, f[(0, 0)])])]
        cnt += 1
    print("V4 Section 3: %d random oracles: the relation f(0,0) = A, f(1,A) = B, f(2,B) = C has exactly one witness, its "
          "queries depend on the witness only, and its third component is the pointer value" % cnt)

v1(); v2(); v3(); v4()
print("ALL TESTS PASSED")

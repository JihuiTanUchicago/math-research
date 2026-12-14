#!/usr/bin/env python3
"""Second AI audit, run 236: proofs/HARDNESS_MAGNIFICATION_CUBIC_DIVIDED_POWER_VNP_TRANSFER_CHATGPT.md
(ChatGPT round 63).  Python 3 standard library only.  Usage: python3 audit_cubic_divided_power_vnp_pass1.py
Exterior algebra over F2 = squarefree commutative algebra; an element is a set of bitmask monomials.
T1 Section 2 (additivity, GL-equivariance for d = 2, 3, failure for d = 1, gamma_j(lB) = gamma_j(AB) = 0)
T2 Theorem A on zero relations drawn from the full solution space of sum A_i B_i = 0 (t = 2, 3)
T3 exhaustive t = 1, dim W = 6: which T in Lambda^3 W of the four S6-types have sigma(aT) <= 1
T4 Section 6 Step 1 (constraint systems -> labelled exact cover) and Step 2 (gadget), end to end for HC_3, HC_4
"""
import random, itertools, sys
from itertools import combinations
rnd = random.Random(236063)

def mul(X, Y):
    Z = set()
    for a in X:
        for b in Y:
            if a & b == 0:
                Z ^= {a | b}
    return Z
def add(X, Y): return set(X) ^ set(Y)
def gammas(H, jmax):
    """coefficients of u^0..u^jmax of prod_I (1 + u x_I)"""
    G = [set() for _ in range(jmax + 1)]; G[0] = {0}
    for I in H:
        for j in range(jmax, 0, -1):
            G[j] ^= mul(G[j - 1], {I})
    return G
def rand_form(n, d, p=0.5):
    return {sum(1 << i for i in c) for c in combinations(range(n), d) if rnd.random() < p}
def transvect(H, i, j):
    """x_i -> x_i + x_j"""
    Z = set()
    for I in H:
        Z ^= {I}
        if (I >> i) & 1 and not (I >> j) & 1:
            Z ^= {(I ^ (1 << i)) | (1 << j)}
    return Z

def T1():
    ok = True
    # additivity
    for _ in range(40):
        n = 9; H = rand_form(n, 3, .15); K = rand_form(n, 3, .15)
        gH, gK, gS = gammas(H, 3), gammas(K, 3), gammas(add(H, K), 3)
        for j in range(4):
            s = set()
            for p in range(j + 1): s ^= mul(gH[p], gK[j - p])
            ok &= (s == gS[j])
    print("T1a additivity gamma_j(H+K), cubic n=9, 40 trials:", ok)
    ok = True; nz = 0
    for d in (2, 3):
        for _ in range(60):
            n = 8 if d == 2 else 9
            H = rand_form(n, d, .2); i, j = rnd.sample(range(n), 2)
            g = gammas(H, 3); g2 = gammas(transvect(H, i, j), 3)
            for k in range(4):
                tk = set()
                # transvection as algebra map on gamma_k(H)
                for I in g[k]:
                    tk ^= {I}
                    if (I >> i) & 1 and not (I >> j) & 1: tk ^= {(I ^ (1 << i)) | (1 << j)}
                ok &= (tk == g2[k]); nz += bool(g2[k]) and k >= 2
    print("T1b transvection equivariance d=2,3, 120 trials (nonzero gamma_k, k>=2 seen %d times):" % nz, ok)
    # degree one control: H = x0, transvection gives x0 + x1, gamma_2 = x0 x1 != 0 = image of gamma_2(x0)
    print("T1c degree-one control: gamma_2(x0+x1) =", gammas({1, 2}, 2)[2], "(nonzero, as the note says)")
    ok = True
    for _ in range(100):
        n = rnd.choice((8, 10, 12)); A = rand_form(n, 2, rnd.choice((.2, .5))); B = rand_form(n, 2, rnd.choice((.2, .5)))
        g = gammas(mul(A, B), 3); ok &= (not g[2] and not g[3])
        l = rand_form(n, 1); g = gammas(mul(l, B), 2); ok &= not g[2]
    print("T1d gamma_j(AB) = 0 (j=2,3) and gamma_2(lB) = 0, 100 trials:", ok)

# ---------- linear algebra over F2 with int bit vectors
def nullspace(rows, ncols):
    """rows: list of ints (bit c = coefficient of unknown c). returns basis of solutions"""
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv: r ^= piv[h]
            else: piv[h] = r; break
    # back substitution: reduce
    hs = sorted(piv)
    for h in hs:
        for h2 in hs:
            if h2 > h and (piv[h2] >> h) & 1: piv[h2] ^= piv[h]
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = 1 << f
        for h in hs:
            if (piv[h] >> f) & 1: v |= 1 << h
        basis.append(v)
    return basis

def T2():
    for t, n, trials in ((2, 9, 60), (3, 12, 30)):
        pairs = list(combinations(range(n), 2)); pm = [(1 << a) | (1 << b) for a, b in pairs]
        quart = {sum(1 << i for i in c): k for k, c in enumerate(combinations(range(n), 4))}
        bad = 0; nzt = 0; dims = []; ctrl = 0
        for tr in range(trials):
            # A_i of mixed ranks, some sharing factors, to make the solution space large
            A = []
            for i in range(t):
                style = rnd.randrange(3)
                if style == 0: Ai = rand_form(n, 2, .5)
                elif style == 1: Ai = mul(rand_form(n, 1), rand_form(n, 1))
                else: Ai = add(mul(rand_form(n, 1), rand_form(n, 1)), mul(rand_form(n, 1), rand_form(n, 1)))
                A.append(Ai)
            if tr % 3 == 0 and t >= 2: A[1] = add(A[0], mul(rand_form(n, 1), rand_form(n, 1)))
            # unknowns B_i (t * C(n,2)); equations: sum A_i B_i = 0
            rows = [0] * len(quart)
            for i in range(t):
                for k, m in enumerate(pm):
                    for I in mul(A[i], {m}):
                        rows[quart[I]] ^= 1 << (i * len(pm) + k)
            ns = nullspace(rows, t * len(pm)); dims.append(len(ns))
            for rep in range(4):
                v = 0
                for b in ns:
                    if rnd.random() < .5: v ^= b
                B = [{pm[k] for k in range(len(pm)) if (v >> (i * len(pm) + k)) & 1} for i in range(t)]
                z = set()
                for i in range(t): z ^= mul(A[i], B[i])
                assert not z
                T = set()
                for i in range(t):
                    T ^= mul(rand_form(n, 1), B[i]); T ^= mul(rand_form(n, 1), A[i])
                g = gammas(T, t + 1)
                bad += bool(g[t + 1]); nzt += bool(g[t])
                # control: same slices with B replaced by random quadratics (no zero relation)
                T2_ = set()
                for i in range(t):
                    T2_ ^= mul(rand_form(n, 1), rand_form(n, 2, .5)); T2_ ^= mul(rand_form(n, 1), A[i])
                ctrl += bool(gammas(T2_, t + 1)[t + 1])
        print("T2 t=%d n=%d: %d instances, solution-space dims min %d max %d; gamma_(t+1)(T) != 0: %d (must be 0);"
              " gamma_t(T) != 0: %d; control without zero relation gamma_(t+1) != 0: %d"
              % (t, n, trials * 4, min(dims), max(dims), bad, nzt, ctrl))

def T3():
    n = 6
    pm = [(1 << a) | (1 << b) for a, b in combinations(range(n), 2)]
    cub = {sum(1 << i for i in c): k for k, c in enumerate(combinations(range(n), 3))}
    quart = {sum(1 << i for i in c): k for k, c in enumerate(combinations(range(n), 4))}
    # multiplication tables
    qq = [[quart.get(a | b, -1) if a & b == 0 else -1 for b in pm] for a in pm]   # pair*pair -> quartic index
    lq = [[cub[(1 << i) | m] if not (m >> i) & 1 else -1 for m in pm] for i in range(n)]  # x_i * pair -> cubic index
    def lin_times(v):  # images x_i * Q for Q given as 15-bit vector -> list of 6 cubic vectors (20 bit)
        out = []
        for i in range(n):
            c = 0
            for k in range(15):
                if (v >> k) & 1 and lq[i][k] >= 0: c ^= 1 << lq[i][k]
            out.append(c)
        return out
    LT = [lin_times(v) for v in range(1 << 15)]
    def tri(*ts):
        v = 0
        for t in ts: v ^= 1 << cub[sum(1 << i for i in t)]
        return v
    targets = {"x012 (one edge)": tri((0, 1, 2)), "x012+x345 (disjoint)": tri((0, 1, 2), (3, 4, 5)),
               "x012+x034 (share 1)": tri((0, 1, 2), (0, 3, 4)), "x012+x013 (share 2)": tri((0, 1, 2), (0, 1, 3))}
    found = {k: 0 for k in targets}; npairs = 0
    for A in range(1 << 15):
        # matrix of B -> A*B : column k = A * pm[k]
        rows = [0] * 15
        for k in range(15):
            for k2 in range(15):
                if (A >> k2) & 1 and qq[k2][k] >= 0: rows[qq[k2][k]] ^= 1 << k
        ns = nullspace(rows, 15)
        if len(ns) > 9 and A != 0: raise SystemExit("unexpected kernel")
        # echelon basis of {m A}
        baseA = {}
        for c in LT[A]:
            while c:
                h = c.bit_length() - 1
                if h in baseA: c ^= baseA[h]
                else: baseA[h] = c; break
        for comb in range(1 << len(ns)):
            if A == 0 and comb >= 1 << 15: break
            B = 0
            for i, b in enumerate(ns):
                if (comb >> i) & 1: B ^= b
            if B < A: continue          # (A,B) and (B,A) give the same set {lB + mA}
            npairs += 1
            base = dict(baseA)
            for c in LT[B]:
                while c:
                    h = c.bit_length() - 1
                    if h in base: c ^= base[h]
                    else: base[h] = c; break
            for name, tv in targets.items():
                c = tv
                while c:
                    h = c.bit_length() - 1
                    if h in base: c ^= base[h]
                    else: break
                if c == 0: found[name] += 1
    print("T3 exhaustive, dim W = 6: unordered pairs {A,B} with AB = 0:", npairs)
    for name in targets:
        print("   T = %-22s number of pairs {A,B} with T in {lB + mA}: %d  -> sigma(aT) %s"
              % (name, found[name], "<= 1" if found[name] else ">= 2"))

# ---------- exact cover with labels (MRV search), returns list of sorted label tuples
def exact_covers(universe, sets):
    """sets: list of (frozenset, label). returns list of tuples of chosen set indices"""
    occ = {u: [] for u in universe}
    for k, (s, _) in enumerate(sets):
        for u in s: occ[u].append(k)
    res = []; covered = set(); chosen = []
    sys.setrecursionlimit(100000)
    def rec():
        if len(covered) == len(universe):
            res.append(tuple(sorted(chosen))); return
        best = None; bl = None
        for u in universe:
            if u in covered: continue
            c = [k for k in occ[u] if not (sets[k][0] & covered)]
            if best is None or len(c) < len(bl):
                best, bl = u, c
                if len(c) <= 1: break
        for k in bl:
            covered.update(sets[k][0]); chosen.append(k)
            rec()
            chosen.pop(); covered.difference_update(sets[k][0])
    rec()
    return res

def step1(nvars, constraints, weights):
    """constraints: list of (tuple of distinct variables, set of allowed assignments (tuples));
    weights: dict var -> label for the choice b = 1.  Returns (universe, sets)."""
    U = [("v", i) for i in range(nvars)] + [("w", c) for c in range(len(constraints))]
    for c, (vs, _) in enumerate(constraints):
        for i in vs: U += [("u", i, c, 0), ("u", i, c, 1)]
    S = []
    for i in range(nvars):
        for b in (0, 1):
            s = {("v", i)} | {("u", i, c, b) for c, (vs, _) in enumerate(constraints) if i in vs}
            S.append((frozenset(s), weights.get(i) if b == 1 else None))
    for c, (vs, allowed) in enumerate(constraints):
        for beta in allowed:
            S.append((frozenset({("w", c)} | {("u", i, c, 1 - bi) for i, bi in zip(vs, beta)}), None))
    return U, S

def step2(U, S):
    """labelled exact cover -> simple 3-uniform hypergraph (vertices, list of (triple, label))"""
    V = [(u, k) for u in U for k in range(3)]; E = []
    for e, (s, lab) in enumerate(S):
        bd = [(u, k) for u in sorted(s, key=repr) for k in range(3)]; l = len(bd); h = len(s)
        a = [("a", e, j) for j in range(l)]; b = [("b", e, j) for j in range(l)]; c = [("c", e, j) for j in range(l)]
        V += a + b + c
        for j in range(l):
            E.append((frozenset({bd[j], a[j], b[j]}), ("S1", e, lab) if j == 0 else None))
            E.append((frozenset({a[j], b[(j + 1) % l], c[j]}), None))
        for k in range(h):
            E.append((frozenset({c[3 * k], c[3 * k + 1], c[3 * k + 2]}), None))
    assert len(set(t for t, _ in E)) == len(E) and all(len(t) == 3 for t, _ in E) and len(V) % 3 == 0
    return V, E

def T4():
    # (i) random labelled exact-cover instances through the gadget
    tot = 0; ok = True
    for _ in range(60):
        nu = rnd.randint(1, 5); U = list(range(nu))
        S = [(frozenset(rnd.sample(U, rnd.randint(1, nu))), "s%d" % k) for k in range(rnd.randint(1, 7))]
        if rnd.random() < .5: S.append((S[0][0], "dup"))      # identical labelled sets
        orig = sorted(exact_covers(U, S))
        V, E = step2(U, S)
        pms = exact_covers(V, E)
        rec = sorted(tuple(sorted(E[k][1][1] for k in pm if E[k][1] is not None)) for pm in pms)
        ok &= (rec == orig); tot += len(orig)
    print("T4a gadget (Step 2): 60 random labelled instances, %d covers in total, bijection:" % tot, ok)
    # (ii) random constraint systems through Step 1
    ok = True; tot = 0
    for _ in range(60):
        nv = rnd.randint(1, 6); cons = []
        for _c in range(rnd.randint(0, 5)):
            vs = tuple(rnd.sample(range(nv), rnd.randint(1, min(3, nv))))
            allowed = {beta for beta in itertools.product((0, 1), repeat=len(vs)) if rnd.random() < .6}
            cons.append((vs, allowed))
        sat = sorted(tuple(i for i in range(nv) if x[i]) for x in itertools.product((0, 1), repeat=nv)
                     if all(tuple(x[i] for i in vs) in al for vs, al in cons))
        U, S = step1(nv, cons, {i: i for i in range(nv)})
        cov = exact_covers(U, S)
        got = sorted(tuple(sorted(S[k][1] for k in cv if S[k][1] is not None)) for cv in cov)
        ok &= (got == sat); tot += len(sat)
    print("T4b Step 1: 60 random constraint systems, %d satisfying assignments in total, weighted bijection:" % tot, ok)
    # (iii) end to end: HC_r for r = 3, 4 with a gate-level verifier (degree constraints, successor chain)
    for r in (3, 4):
        arcs = [(i, j) for i in range(r) for j in range(r) if i != j]
        var = {a: k for k, a in enumerate(arcs)}; nv = len(arcs); cons = []
        def exactly_one(vs):
            cons.append((tuple(vs), {b for b in itertools.product((0, 1), repeat=len(vs)) if sum(b) == 1}))
        for i in range(r):
            exactly_one([var[(i, j)] for j in range(r) if j != i])
            exactly_one([var[(j, i)] for j in range(r) if j != i])
        # position bits p[s][v] = "the walk from vertex 0 is at v after s steps"; gates determine them uniquely
        pos = {}
        for s in range(1, r + 1):
            for v in range(r):
                pos[(s, v)] = nv; nv += 1
        for v in range(r):   # step 1: p[1][v] = b[0][v]
            if v == 0: cons.append(((pos[(1, 0)],), {(0,)}))
            else: cons.append(((pos[(1, v)], var[(0, v)]), {(0, 0), (1, 1)}))
        for s in range(2, r + 1):
            for v in range(r):
                # p[s][v] = OR_w (p[s-1][w] AND b[w][v]) through auxiliary AND gates
                ands = []
                for w in range(r):
                    if w == v: continue
                    g = nv; nv += 1; ands.append(g)
                    cons.append(((g, pos[(s - 1, w)], var[(w, v)]),
                                 {(x & y, x, y) for x in (0, 1) for y in (0, 1)}))
                cons.append(((pos[(s, v)],) + tuple(ands),
                             {(int(any(b)),) + b for b in itertools.product((0, 1), repeat=len(ands))}))
        for s in range(1, r):       # no premature return
            cons.append(((pos[(s, 0)],), {(0,)}))
        cons.append(((pos[(r, 0)],), {(1,)}))   # output: back at the start after r steps
        U, S = step1(nv, cons, {var[a]: a for a in arcs})
        V, E = step2(U, S)
        pms = exact_covers(V, E)
        mons = sorted(tuple(sorted(E[k][1][2] for k in pm if E[k][1] is not None and E[k][1][2] is not None)) for pm in pms)
        hc = []
        for perm in itertools.permutations(range(1, r)):
            cyc = (0,) + perm
            hc.append(tuple(sorted((cyc[i], cyc[(i + 1) % r]) for i in range(r))))
        print("T4c HC_%d end to end: %d Boolean variables, %d constraints, exact cover with %d sets, hypergraph with"
              " %d vertices (m = %d) and %d triples; perfect matchings %d; monomials equal the %d Hamiltonian cycles,"
              " each once: %s" % (r, nv, len(cons), len(S), len(V), len(V) // 3, len(E), len(pms), len(hc),
                                  mons == sorted(hc)))

if __name__ == "__main__":
    T1(); T2(); T4(); T3()

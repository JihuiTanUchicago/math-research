#!/usr/bin/env python3
"""Audit run 165, second item: proofs/SLICE_STRENGTH_FQ_CLAUDE.md lines 589 to 633 (rounds 584 to 588).
t1: R113 cases (a), (b): the stated restrictions send <r> - S2 to <r-1> (random instances, several primes).
t2: round 586, r = 3 singleton supports: the stated restriction gives <2> (all instances over F_2, F_3, random F_7).
t3: round 587: the substitution and the three remainder coefficients (random values mod a large prime).
t4: R138 instance: supports of p0, q0, s0 are pairwise disjoint (consistency of R113 (a), (b) with R138).
t5: R114 (i), (ii), (iv) on random k-partite hypergraphs, and the counterexample to the antichain claim of (iii).
Standard library only."""
import itertools, random
rng = random.Random(165)

def unit(r, p):
    return {(l, l, l): 1 for l in range(r)}
def add_rank1(T, a, b, c, coef, p):
    for l, x in enumerate(a):
        if not x: continue
        for m, y in enumerate(b):
            if not y: continue
            for n, z in enumerate(c):
                if z:
                    T[(l, m, n)] = (T.get((l, m, n), 0) + coef * x * y * z) % p
def minus_S2(r, p, p0, p1, q0, q1, s0, s1):
    T = unit(r, p)
    add_rank1(T, p1, q0, s0, -1, p); add_rank1(T, p0, q1, s0, -1, p); add_rank1(T, p0, q0, s1, -1, p)
    return {k: v for k, v in T.items() if v % p}
def restrict(T, A, B, C, p):
    """T'[a,b,c] = sum A[a][l] B[b][m] C[c][n] T[l,m,n]: the trilinear form evaluated on the rows."""
    out = {}
    for (l, m, n), v in T.items():
        for a, ra in enumerate(A):
            if not ra[l]: continue
            for b, rb in enumerate(B):
                if not rb[m]: continue
                for c, rc in enumerate(C):
                    if rc[n]:
                        out[(a, b, c)] = (out.get((a, b, c), 0) + v * ra[l] * rb[m] * rc[n]) % p
    return {k: v for k, v in out.items() if v}
def E(r, m): return [1 if l == m else 0 for l in range(r)]
def hyper_rows(r, a, i, p):
    """basis e_m - (a_m / a_i) e_i (m != i) of the kernel of the linear form a."""
    inv = pow(a[i], p - 2, p)
    rows = []
    for m in range(r):
        if m == i: continue
        v = E(r, m); v[i] = (-a[m] * inv) % p; rows.append(v)
    return rows
def rv(r, p): return [rng.randrange(p) for _ in range(r)]

def t1():
    n = 0
    for p in (2, 3, 5, 7):
        for _ in range(300):
            r = rng.randint(2, 6)
            # (a): p0 = 0, S2 = p1 q0 s0
            p1, q0, s0 = rv(r, p), rv(r, p), rv(r, p)
            if any(p1):
                i = next(l for l in range(r) if p1[l])
                T = minus_S2(r, p, [0] * r, p1, q0, rv(r, p), s0, rv(r, p))
                keep = [E(r, m) for m in range(r) if m != i]
                assert restrict(T, hyper_rows(r, p1, i, p), keep, keep, p) == unit(r - 1, p); n += 1
            # (b): common index i of supp p0 and supp q0
            p0, q0 = rv(r, p), rv(r, p); i = rng.randrange(r)
            p0[i] = rng.randrange(1, p); q0[i] = rng.randrange(1, p)
            T = minus_S2(r, p, p0, rv(r, p), q0, rv(r, p), rv(r, p), rv(r, p))
            keep = [E(r, m) for m in range(r) if m != i]
            assert restrict(T, hyper_rows(r, p0, i, p), hyper_rows(r, q0, i, p), keep, p) == unit(r - 1, p); n += 1
    print('t1: R113 (a), (b): restriction equals <r-1> in', n, 'instances (p = 2, 3, 5, 7; r <= 6)')

def t2():
    n = 0
    for p, inst in ((2, None), (3, None), (7, 400)):
        r = 3
        cases = itertools.product(itertools.product(range(p), repeat=3), repeat=3) if inst is None else \
            ((tuple(rv(3, p)), tuple(rv(3, p)), tuple(rv(3, p))) for _ in range(inst))
        for p1, q1, s1 in cases:
            i, j, k = 0, 1, 2
            T = minus_S2(r, p, E(3, i), list(p1), E(3, j), list(q1), E(3, k), list(s1))
            # y restricted to Y_j = 0: rows e_i, e_k; x rows dual to the forms X_i, X_k - q1_k X_i; z rows dual to Z_i - q1_i Z_k, Z_k
            A = [[1, 0, q1[k] % p], [0, 0, 1]]         # X = t1 (e_i + q1_k e_k) + t2 e_k : X_i = t1, X_k - q1_k X_i = t2
            C = [[1, 0, 0], [q1[i] % p, 0, 1]]         # Z = u1 e_i + u2 (q1_i e_i + e_k): Z_i - q1_i Z_k = u1, Z_k = u2
            B = [E(3, i), E(3, k)]
            assert restrict(T, A, B, C, p) == unit(2, p); n += 1
    print('t2: round 586, r = 3: restriction equals <2> in', n, 'instances (all 512 over F_2, all 19683 over F_3, 400 over F_7)')

def t3():
    P = 1000003; n = 0
    for _ in range(200):
        pp, q, s = rv(4, P), rv(4, P), rv(4, P); lam = rng.randrange(1, P)
        T = minus_S2(4, P, E(4, 0), pp, E(4, 1), q, E(4, 2), s)
        # rows: images of the primed basis vectors (X'1, X'2, X'3), (Y'1, Y'2, Y'3), (Z'1, Z'2, Z'3)
        A = [E(4, 1), E(4, 2), [lam, 0, 0, 1]]
        B = [[0, 1, pp[2], (lam * s[3]) % P], E(4, 2), E(4, 3)]
        C = [E(4, 1), [0, pp[1], 1, (lam * q[3]) % P], E(4, 3)]
        R = restrict(T, A, B, C, P)
        pred = {(0, 0, 0): 1, (1, 1, 1): 1, (2, 2, 2): 1}
        def put(k, v):
            v %= P
            if v: pred[k] = (pred.get(k, 0) + v) % P
        put((2, 1, 1), -lam * q[2]); put((2, 0, 0), -lam * s[1])
        put((2, 0, 1), -(lam * lam * s[3] * q[3] + lam * (q[1] + s[2] + pp[0] + q[2] * pp[2] + s[1] * pp[1]) + pp[3]))
        pred = {k: v for k, v in pred.items() if v % P}
        assert R == pred, (R, pred); n += 1
    print('t3: round 587: substituted tensor equals <3> plus exactly the three stated remainder terms in', n, 'random instances mod', P)

def t4():
    u, v = [1, 0, 0, 0, 0], [1, 0, 1, 1, 1]; u1, v1 = [0, 0, 1, 0, 1], [0, 1, 1, 0, 1]; w, w1 = [0, 0, 1, 1, 1], [0, 1, 0, 1, 0]
    # S = u u' w + u v' w' + v u' w' : p0 = u, p1 = v, q0 = u', q1 = v', s0 = w', s1 = w
    sup = lambda a: {l for l in range(5) if a[l]}
    print('t4: R138 instance: supp p0, q0, s0 =', sup(u), sup(u1), sup(w1), 'pairwise disjoint:',
          not (sup(u) & sup(u1) or sup(u) & sup(w1) or sup(u1) & sup(w1)))

def min_cover(cells):
    best = [len(cells) + 1]
    def rec(rem, k):
        if not rem: best[0] = min(best[0], k); return
        if k + 1 >= best[0]: return
        c = rem[0]
        for i in range(len(c)): rec([d for d in rem if d[i] != c[i]], k + 1)
    rec(list(cells), 0); return best[0]
def t5():
    n = 0; bad_iii = 0
    for _ in range(150):
        k = rng.choice((3, 4)); sizes = [rng.randint(2, 3) for _ in range(k)]
        allE = list(itertools.product(*[range(s) for s in sizes]))
        H = rng.sample(allE, rng.randint(2, min(7, len(allE))))
        cells = [e + (('p',) + e,) for e in H]
        V = [(i, a) for i in range(k) for a in range(sizes[i])]
        vcH = next(t for t in range(len(V) + 1) for C in itertools.combinations(V, t)
                   if all(any((i, e[i]) in C for i in range(k)) for e in H))
        assert min_cover(cells) == vcH                     # (i)
        # (ii) labelling: generic injective vertex labels, private = - sum ; injective on private indices
        lab = {x: rng.randrange(10 ** 9) for x in V}
        priv = [-sum(lab[(i, e[i])] for i in range(k)) for e in H]
        assert len(set(priv)) == len(H)
        # (iv) zero set of x -> T(x, .) over F_q is { x : zero set of x is a vertex cover }: count over F_3
        q = 3; cnt = 0
        for x in itertools.product(range(q), repeat=len(V)):
            val = dict(zip(V, x))
            if all(any(val[(i, e[i])] == 0 for i in range(k)) for e in H): cnt += 1
        pred = sum((q - 1) ** (len(V) - t) for t in range(len(V) + 1) for C in itertools.combinations(V, t)
                   if all(any((i, e[i]) in C for i in range(k)) for e in H))
        assert cnt == pred
        if len({e[:2] for e in H}) < len(H): bad_iii += 1  # two hyperedges with the same vertices in parts 1, 2
        n += 1
    print('t5: R114 (i) sc = VC, (ii) private labels injective, (iv) zero-set count over F_3: ok on', n,
          'random hypergraphs (k = 3, 4);', bad_iii, 'of them have two hyperedges equal on parts 1, 2 (projection of (iii) not an antichain)')

t1(); t2(); t3(); t4(); t5()

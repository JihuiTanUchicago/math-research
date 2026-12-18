#!/usr/bin/env python3
"""Second pass on proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_06.md (LB22, LB23).
Standard library only.  Exterior algebra over F_2 = squarefree commutative
algebra; an element is a frozenset of bitmask monomials.

T1  positive controls for LB22 and for the K_J test of LB23: planted
    rank-six lifts of quartics with gamma_2 = 0 (two families), n = 12.
T2  negative controls: generic rank-six lifts (gamma_2 != 0); planes J not
    inside the support.
T3  sigma(Q'') >= 2 for the form Q'' of LB23 WITHOUT Theorem M: complete
    kernel of F -> F Q'' on quadrics, then Q'' in F.Lambda^2 for every F.
T4  rank loss of a bivector under a quotient by a line is at most 2
    (corollary of LB23), random alternating matrices.
"""
import random, itertools, sys
rng = random.Random(20261218)

def mul(a, b):
    out = set()
    for m in a:
        for k in b:
            if not m & k:
                out ^= {m | k}
    return frozenset(out)
def add(a, b): return frozenset(set(a) ^ set(b))
def gamma2(q):
    q = sorted(q); out = set()
    for i in range(len(q)):
        for j in range(i + 1, len(q)):
            if not q[i] & q[j]:
                out ^= {q[i] | q[j]}
    return frozenset(out)
def vec(a):
    v = 0
    for m in a: v |= 1 << m
    return v
def reduce_basis(vs):
    """echelon basis keyed by leading bit; returns dict"""
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return piv
def in_span(piv, v):
    while v:
        h = v.bit_length() - 1
        if h not in piv: return False
        v ^= piv[h]
    return True
def rank(vs): return len(reduce_basis(vs))
def kernel(images):
    """images[i] = image (int) of basis vector i; kernel as index masks"""
    piv = {}; ker = []
    for i, v in enumerate(images):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]; c ^= piv[h][1]
            else:
                piv[h] = (v, c); break
        if not v: ker.append(c)
    return ker

def rand_lin(n, vars_):
    while True:
        s = frozenset(1 << i for i in vars_ if rng.random() < .5)
        if s: return s
def rand_quad(n, vars_):
    return frozenset(m for m in ((1 << i) | (1 << j) for i, j in itertools.combinations(vars_, 2)) if rng.random() < .5)

def K_J(n, Q, A, B):
    pairs = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(n), 2)]
    W = mul(mul(Q, A), B)
    ker = kernel([vec(mul(W, frozenset([p]))) for p in pairs])
    return [frozenset(pairs[i] for i in range(len(pairs)) if c >> i & 1) for c in ker]
def Q_in_mu(Q, K):
    prods = [vec(mul(K[i], K[j])) for i in range(len(K)) for j in range(i + 1, len(K))]
    return in_span(reduce_basis(prods), vec(Q))

def planted(family, n=12):
    x = [frozenset([1 << i]) for i in range(n)]
    if family == 1:      # Q = x0 (l1 B1 + l2 B2 + l3 B3)
        rest = range(1, n)
        S = []
        for _ in range(3):
            S += [mul(x[0], rand_lin(n, rest)), rand_quad(n, rest)]
    elif family == 2:    # Q = x0x1 ab + x1x2 de + x0x2 fg, not divisible by a variable
        rest = range(3, n)
        l = [rand_lin(n, range(n)) for _ in range(6)]
        S = [mul(x[0], l[0]), mul(x[1], l[1]), mul(x[1], l[2]), mul(x[2], l[3]), mul(x[2], l[4]), mul(x[0], l[5])]
    else:                # generic
        S = [rand_quad(n, range(n)) for _ in range(6)]
    Q = frozenset()
    for i in (0, 2, 4): Q = add(Q, mul(S[i], S[i + 1]))
    return Q, S

def span_elems(S, coeffs):
    out = frozenset()
    for i, c in enumerate(coeffs):
        if c: out = add(out, S[i])
    return out

def T1T2(n=12, inst=4, planes=25):
    for fam in (1, 2, 3):
        tot = dict(inst=0, g2zero=0, tri_fail=0, planes=0, S_in_K=0, Q_in=0, outJ=0, outJ_S_in_K=0, outJ_Qin=0)
        dims = {}
        for _ in range(inst):
            while True:
                Q, S = planted(fam, n)
                if rank([vec(s) for s in S]) == 6 and Q: break
            tot['inst'] += 1
            g2 = gamma2(Q)
            tot['g2zero'] += (len(g2) == 0)
            # trilinear identity on all basis triples
            QA = [mul(Q, s) for s in S]
            for i in range(6):
                for j in range(6):
                    QAB = mul(QA[i], S[j])
                    for k in range(6):
                        if mul(QAB, S[k]): tot['tri_fail'] += 1
            Sb = reduce_basis([vec(s) for s in S])
            for _ in range(planes):
                while True:
                    ca = [rng.randrange(2) for _ in range(6)]; cb = [rng.randrange(2) for _ in range(6)]
                    if any(ca) and any(cb) and ca != cb: break
                A, B = span_elems(S, ca), span_elems(S, cb)
                K = K_J(n, Q, A, B)
                tot['planes'] += 1
                dims[len(K)] = dims.get(len(K), 0) + 1
                Kb = reduce_basis([vec(k) for k in K])
                tot['S_in_K'] += all(in_span(Kb, vec(s)) for s in S)
                tot['Q_in'] += Q_in_mu(Q, K)
            # planes not inside S
            for _ in range(6):
                A, B = rand_quad(n, range(n)), rand_quad(n, range(n))
                K = K_J(n, Q, A, B)
                Kb = reduce_basis([vec(k) for k in K])
                tot['outJ'] += 1
                tot['outJ_S_in_K'] += all(in_span(Kb, vec(s)) for s in S)
                tot['outJ_Qin'] += Q_in_mu(Q, K) if len(K) < 40 else -10**6
        print('T1/T2 family', fam, tot, 'dim K_J histogram', dict(sorted(dims.items())), flush=True)

def T3():
    # variables x0,y0,y2,z0,z1,z2,w0,w1 -> bits 0..7
    x0, y0, y2, z0, z1, z2, w0, w1 = (1 << i for i in range(8))
    Q = frozenset([x0|y0|z0|w0, x0|y0|z1|w0, x0|y2|z2|w1])
    n = 8
    pairs = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(n), 2)]
    ker = kernel([vec(mul(Q, frozenset([p]))) for p in pairs])
    print('T3 dim ker(F -> F Q\'\') on quadrics:', len(ker), flush=True)
    assert len(ker) <= 22
    hits = 0
    for mask in range(1, 1 << len(ker)):
        c = 0
        for i in range(len(ker)):
            if mask >> i & 1: c ^= ker[i]
        F = frozenset(pairs[i] for i in range(len(pairs)) if c >> i & 1)
        img = reduce_basis([vec(mul(F, frozenset([p]))) for p in pairs])
        if in_span(img, vec(Q)): hits += 1
    print('T3 quadrics F with F Q\'\' = 0 tested:', (1 << len(ker)) - 1, '; Q\'\' in F.Lambda^2:', hits, '(0 means sigma(Q\'\') >= 2)')
    # control: a genuine product must be found
    P = frozenset([x0|y0|z0|w0, x0|y0|z1|w0])   # = (x0 y0)(w0 (z0+z1))
    ker = kernel([vec(mul(P, frozenset([p]))) for p in pairs])
    print('T3 control (a product): dim kernel', len(ker), end=' ')
    F = frozenset([x0|y0])
    img = reduce_basis([vec(mul(F, frozenset([p]))) for p in pairs])
    print('; product found by the same test:', in_span(img, vec(P)))

def alt_rank(M, n):
    rows = [sum(M[i][j] << j for j in range(n)) for i in range(n)]
    return rank(rows)
def T4(trials=3000):
    worst = 0; hist = {}
    for _ in range(trials):
        n = rng.randrange(4, 15)
        M = [[0] * n for _ in range(n)]
        r = rng.randrange(1, n // 2 + 1)
        # random alternating matrix of rank 2r by congruence of the standard one
        P = [[rng.randrange(2) for _ in range(n)] for _ in range(n)]
        J = [[0] * n for _ in range(n)]
        for i in range(r): J[2 * i][2 * i + 1] = J[2 * i + 1][2 * i] = 1
        PJ = [[sum(P[i][k] & J[k][j] for k in range(n)) & 1 for j in range(n)] for i in range(n)]
        M = [[sum(PJ[i][k] & P[j][k] for k in range(n)) & 1 for j in range(n)] for i in range(n)]
        r0 = alt_rank(M, n)
        # quotient by a random line: bivector pushed forward by a surjection L: F^n -> F^(n-1); L M L^T
        v = [rng.randrange(2) for _ in range(n)]
        if not any(v): continue
        p = max(i for i in range(n) if v[i])
        # L kills v: e_p -> sum_{i != p, v_i = 1} e_i ; other e_i -> e_i
        idx = [i for i in range(n) if i != p]
        L = [[(1 if j == i else 0) ^ (1 if (j == p and v[i]) else 0) for j in range(n)] for i in idx]
        LM = [[sum(L[i][k] & M[k][j] for k in range(n)) & 1 for j in range(n)] for i in range(n - 1)]
        N = [[sum(LM[i][k] & L[j][k] for k in range(n)) & 1 for j in range(n - 1)] for i in range(n - 1)]
        r1 = alt_rank(N, n - 1)
        hist[r0 - r1] = hist.get(r0 - r1, 0) + 1
        worst = max(worst, r0 - r1)
    print('T4 rank loss under a quotient by a line, histogram:', dict(sorted(hist.items())), 'max', worst)

if __name__ == '__main__':
    T3(); T4(); T1T2()

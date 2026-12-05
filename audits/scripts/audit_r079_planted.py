#!/usr/bin/env python3
"""Auditor test (run 52): execute the reverse argument of R079
(proofs/LOWER_BOUND_PROGRAM_CLAUDE_01.md, round 466, general-field form of
round 471) on planted lifts over F_p, p odd.

A lift is a pair (psi, G): psi_1..psi_rho quadrics on V = X + Y, G a
symmetric invertible matrix (= Omega^{-1}), T = sum G_ab psi_a (x) psi_b,
mu(T) = sum G_ab psi_a psi_b.  Planted: Qhat = F1 G1 + sum A_i (B_i + H_i)
plus one kernel element (ab)(cd) - (ac)(bd) with mixed linear forms (so that
gamma, beta, K, R are nonzero), then a random change of basis of H.
The script performs steps (ii) to (iv) literally: R, M = im R#, K,
D = im K#, lambda_i, h_i, isotropy, Witt completion, and the final identity
Q_X = 2 sum A_i alpha(h'_i) + mu((alpha (x) alpha) Omega_0^{-1}).
The rank thresholds are NOT tested (they are trivial in these sizes); an
instance where P meets D + M is skipped and counted.
Usage: python3 audit_r079_planted.py [p] [trials] [seed]
"""
import sys, random, itertools
sys.dont_write_bytecode = True
p = int(sys.argv[1]) if len(sys.argv) > 1 else 7
TR = int(sys.argv[2]) if len(sys.argv) > 2 else 200
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
NX, NY, K, = 3, 5, 2
N = NX + NY
inv = lambda a: pow(a % p, p - 2, p)

def padd(f, g, c=1):
    h = dict(f)
    for m, v in g.items():
        w = (h.get(m, 0) + c * v) % p
        if w: h[m] = w
        else: h.pop(m, None)
    return h
def pmul(f, g):
    h = {}
    for m, v in f.items():
        for n, w in g.items():
            k = tuple(sorted(m + n)); h[k] = (h.get(k, 0) + v * w) % p
    return {k: v for k, v in h.items() if v}
def lin(vars_):  # random linear form
    return {(v,): random.randrange(p) for v in vars_ if True}
def quad(vars_):
    return {m: c for m in itertools.combinations_with_replacement(vars_, 2)
            for c in [random.randrange(p)] if c}
XV, YV = list(range(NX)), list(range(NX, N))
def part(f, dx):  # part of X-degree dx
    return {m: v for m, v in f.items() if sum(1 for i in m if i < NX) == dx}
XM = list(itertools.combinations_with_replacement(XV, 2))
YM = list(itertools.combinations_with_replacement(YV, 2))
def vec(f, mons): return [f.get(m, 0) for m in mons]

def rref(rows):
    rows = [r[:] for r in rows]; piv = []; r = 0
    nc = len(rows[0]) if rows else 0
    for c in range(nc):
        q = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if q is None: continue
        rows[r], rows[q] = rows[q], rows[r]
        iv = inv(rows[r][c]); rows[r] = [x * iv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c); r += 1
    return rows[:r], piv
def rank(rows): return len(rref(rows)[1]) if rows else 0
def solve(Arows, b):  # x with A x = b or None
    if not Arows: return []
    n = len(Arows[0])
    R, piv = rref([r + [bb] for r, bb in zip(Arows, b)])
    if n in piv: return None
    x = [0] * n
    for row, c in zip(R, piv): x[c] = row[n]
    return x
def matinv(A):
    n = len(A)
    R, piv = rref([A[i] + [int(i == j) for j in range(n)] for i in range(n)])
    assert piv == list(range(n))
    return [r[n:] for r in R]
def mm(A, B): return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A]
def tr(A): return [list(c) for c in zip(*A)]

def one():
    A = [quad(XV) for _ in range(K)]
    if rank([vec(a, XM) for a in A]) < K: return 'degenerate'
    B = [quad(YV) for _ in range(K)]
    H = [quad(XV) for _ in range(K)]
    F1, G1 = quad(XV), quad(XV)
    QX = pmul(F1, G1)
    for a, h in zip(A, H): QX = padd(QX, pmul(a, h))
    Qhat = dict(QX)
    for a, b in zip(A, B): Qhat = padd(Qhat, pmul(a, b))
    a, b, c, d = (lin(XV + YV) for _ in range(4))
    psi = [F1, G1]
    for i in range(K): psi += [A[i], padd(B[i], H[i])]
    psi += [pmul(a, b), pmul(c, d), pmul(a, c), pmul(b, d)]
    rho = len(psi); h2 = inv(2)
    G = [[0] * rho for _ in range(rho)]
    for i in range(0, rho - 4, 2): G[i][i + 1] = G[i + 1][i] = h2
    G[rho - 4][rho - 3] = G[rho - 3][rho - 4] = h2
    G[rho - 2][rho - 1] = G[rho - 1][rho - 2] = (-h2) % p
    # scramble: psi' = C psi, G' = C^-T G C^-1
    while True:
        C = [[random.randrange(p) for _ in range(rho)] for _ in range(rho)]
        if rank(C) == rho: break
    Ci = matinv(C)
    psi2 = []
    for row in C:
        f = {}
        for cf, q in zip(row, psi): f = padd(f, q, cf)
        psi2.append(f)
    psi = psi2; G = mm(mm(tr(Ci), G), Ci)
    allm = list(itertools.combinations_with_replacement(range(N), 2))
    if rank([vec(f, allm) for f in psi]) < rho: return 'degenerate'
    tot = {}
    for i in range(rho):
        for j in range(rho):
            if G[i][j]: tot = padd(tot, pmul(psi[i], psi[j]), G[i][j])
    assert tot == Qhat, 'not a lift'
    al = [part(f, 2) for f in psi]; ga = [part(f, 1) for f in psi]; be = [part(f, 0) for f in psi]
    # K and D
    bm = [vec(f, YM) for f in be]                       # rho x |YM|
    Kmat = mm(mm(tr(bm), G), bm)                        # |YM| x |YM|
    # check K in ker mu_Y
    s = {}
    for i in range(rho):
        for j in range(rho):
            if G[i][j]: s = padd(s, pmul(be[i], be[j]), G[i][j])
    assert not s, '(0,4) part'
    # R = (2,2) part of sum G gamma gamma, as matrix XM x YM; compare with definition
    gg = {}
    for i in range(rho):
        for j in range(rho):
            if G[i][j]: gg = padd(gg, pmul(ga[i], ga[j]), G[i][j])
    def as_mat(f):
        M_ = [[0] * len(YM) for _ in XM]
        for m, v in f.items():
            M_[XM.index(tuple(i for i in m if i < NX))][YM.index(tuple(i for i in m if i >= NX))] = v
        return M_
    Rm = as_mat(gg)
    am = [vec(f, XM) for f in al]
    lhs = mm(tr([vec(x, XM) for x in A]), [vec(y, YM) for y in B])
    two = mm(mm(tr(am), G), bm)
    Rdef = [[(l - 2 * t) % p for l, t in zip(r1, r2)] for r1, r2 in zip(lhs, two)]
    assert Rdef == Rm, 'step (ii)'
    DM = [r for r in Kmat if any(r)] + [r for r in Rm if any(r)]
    Bv = [vec(y, YM) for y in B]
    if rank(DM + Bv) < rank(DM) + K: return 'P meets D+M'
    STAT.append(rank(DM))
    Rb, _ = rref(DM) if DM else ([], [])
    lam = []
    for i in range(K):
        x = solve(Rb + Bv, [0] * len(Rb) + [int(i == l) for l in range(K)])
        assert x is not None
        lam.append(x)
    # h_i = 2 G lambda_i(beta)
    hs = []
    for i in range(K):
        lb = [sum(x * y for x, y in zip(lam[i], row)) % p for row in bm]
        hs.append([2 * sum(G[a_][b_] * lb[b_] for b_ in range(rho)) % p for a_ in range(rho)])
    def alpha(h):
        f = {}
        for cf, q in zip(h, al): f = padd(f, q, cf)
        return f
    for i in range(K): assert alpha(hs[i]) == A[i], 'step (iii): A_i = alpha(h_i)'
    Om = matinv(G)
    form = lambda u, v: sum(u[i] * Om[i][j] * v[j] for i in range(rho) for j in range(rho)) % p
    for i in range(K):
        for l in range(K): assert form(hs[i], hs[l]) == 0, 'step (iv): isotropy'
    # Witt completion
    hp = []
    for i in range(K):
        rows = [[sum(h[a_] * Om[a_][b_] for a_ in range(rho)) % p for b_ in range(rho)] for h in hs + hp]
        x = solve(rows, [int(l == i) for l in range(K)] + [0] * len(hp))
        assert x is not None, 'Witt'
        q = form(x, x) * inv(2) % p
        x = [(xx - q * hh) % p for xx, hh in zip(x, hs[i])]
        hp.append(x)
    for i in range(K):
        for l in range(K):
            assert form(hs[i], hp[l]) == int(i == l) and form(hp[i], hp[l]) == 0
    G0 = [r[:] for r in G]
    for i in range(K):
        for a_ in range(rho):
            for b_ in range(rho):
                G0[a_][b_] = (G0[a_][b_] - hs[i][a_] * hp[i][b_] - hp[i][a_] * hs[i][b_]) % p
    assert rank(G0) == rho - 2 * K, 'rank of Omega_0^{-1}'
    rhs = {}
    for i in range(rho):
        for j in range(rho):
            if G0[i][j]: rhs = padd(rhs, pmul(al[i], al[j]), G0[i][j])
    for i in range(K): rhs = padd(rhs, pmul(A[i], alpha(hp[i])), 2)
    assert rhs == QX, 'final identity'
    # rank of the relative lift (alpha (x) alpha) Omega_0^{-1}
    T0 = mm(mm(tr(am), G0), am)
    assert rank(T0) <= rho - 2 * K
    return 'ok'

cnt = {}; STAT = []
for _ in range(TR):
    r = one(); cnt[r] = cnt.get(r, 0) + 1
print('p =', p, 'rho = 10, k = 2, nx = 3, ny = 5:', cnt)
print('dim(D + M): min', min(STAT), 'max', max(STAT))

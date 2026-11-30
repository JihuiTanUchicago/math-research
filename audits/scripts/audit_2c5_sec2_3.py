#!/usr/bin/env python3
"""Audit tests for proofs/DIRECT_SUM_2C5.md, sections 2 and 3 (lemmas 2.1 to
2.4, 3.1 to 3.5). Standard library only. The lemmas hold for ANY cubic T, so
they are tested on random decompositions (t = 4) that satisfy (L) and (S) by
construction, with K = span of the first r variables.
Elements of the squarefree ring: frozensets of bitmask monomials."""
import random, itertools
random.seed(2026113015)
T4 = 4; DH = 8

def mul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if a & b == 0: out ^= {a | b}
    return frozenset(out)
def add(*Ps):
    out = set()
    for P in Ps: out ^= set(P)
    return frozenset(out)
Z = frozenset()
def sc(c, P): return P if c else Z
def b(x, y):
    s = 0
    for i in range(T4):
        s ^= ((x >> 2*i) & (y >> (2*i+1)) ^ (x >> (2*i+1)) & (y >> 2*i)) & 1
    return s
def bPsi(h, Psi):   # b(h, Psi), Psi = list of 8 components in the standard basis
    return add(*[sc(h >> 2*i & 1, Psi[2*i+1]) for i in range(T4)], *[sc(h >> (2*i+1) & 1, Psi[2*i]) for i in range(T4)])
def Qform(Psi): return add(*[mul(Psi[2*i], Psi[2*i+1]) for i in range(T4)])
def rand_sp():
    """images of the standard basis under a random product of transvections"""
    cols = [1 << c for c in range(DH)]
    for _ in range(40):
        v = random.randrange(1, 1 << DH)
        cols = [x ^ v if b(x, v) else x for x in cols]
    return cols
def apply(cols, Psi):   # g Psi: component c of the result
    return [add(*[Psi[d] for d in range(DH) if cols[d] >> c & 1]) for c in range(DH)]
def randq(n, p=.35): return frozenset((1 << i) | (1 << j) for i, j in itertools.combinations(range(n), 2) if random.random() < p)
def randl(n): return frozenset(1 << i for i in range(n) if random.random() < .5)
def inv(M):  # F2 matrix inverse, M list of rows (lists)
    k = len(M); A = [M[i][:] + [int(i == j) for j in range(k)] for i in range(k)]
    for c in range(k):
        p = next(i for i in range(c, k) if A[i][c]); A[c], A[p] = A[p], A[c]
        for i in range(k):
            if i != c and A[i][c]: A[i] = [x ^ y for x, y in zip(A[i], A[c])]
    return [row[k:] for row in A]
def dual(hs):
    G = [[b(x, y) for y in hs] for x in hs]; Gi = inv(G)
    out = []
    for k in range(len(hs)):
        v = 0
        for j in range(len(hs)):
            if Gi[j][k]: v ^= hs[j]
        out.append(v)
    for j, x in enumerate(hs):
        for k, y in enumerate(out): assert b(x, y) == (j == k)
    return out
def randbasis(vs):
    while True:
        k = len(vs); M = [[random.randint(0, 1) for _ in range(k)] for _ in range(k)]
        try: inv(M)
        except StopIteration: continue
        out = []
        for row in M:
            v = 0
            for j in range(k):
                if row[j]: v ^= vs[j]
            out.append(v)
        return out
def sol_Psi(n):
    """Psi with (S), then a random gauge"""
    A1, B1 = randq(n), randq(n); lam, p, q = randl(n), randl(n), randl(n)
    Psi = [A1, B1, A1, add(B1, A1), mul(lam, p), mul(lam, q), Z, randq(n)]
    assert Qform(Psi) == Z
    Psi = apply(rand_sp(), Psi)
    assert Qform(Psi) == Z           # Corollary 2.2 for (S)
    return Psi
def kdeg(P, r, d): return frozenset(m for m in P if bin(m & ((1 << r) - 1)).count("1") == d)
def var(i): return frozenset([1 << i])

# ---- Lemma 2.1 and Corollary 2.2 on arbitrary Psi
n = 9
for _ in range(60):
    Psi = [randq(n) for _ in range(DH)]
    w = randbasis([1 << c for c in range(DH)])           # any basis of H
    # coordinates q_p of Psi in the basis w: Psi = sum w_p (x) q_p
    Mw = [[w[p] >> c & 1 for p in range(DH)] for c in range(DH)]; Mi = inv(Mw)
    q = [add(*[Psi[c] for c in range(DH) if Mi[p][c]]) for p in range(DH)]
    rhs = add(*[mul(q[p], q[pp]) for p in range(DH) for pp in range(p + 1, DH) if b(w[p], w[pp])])
    assert rhs == Qform(Psi)
    g = rand_sp(); h = random.randrange(1 << DH)
    gh = 0
    for d in range(DH):
        if h >> d & 1: gh ^= g[d]
    assert Qform(apply(g, Psi)) == Qform(Psi) and bPsi(gh, apply(g, Psi)) == bPsi(h, Psi)
print("Lemma 2.1 and Corollary 2.2: 60 random Psi, random bases and gauges ok")

def check_L(hs, Psi, r, n):
    """phi = sum h_j (x) z_j. Returns T, Q_j; checks (L) both ways and Lemma 3.1."""
    Q = [bPsi(h, Psi) for h in hs]
    T = add(*[mul(var(j), Q[j]) for j in range(r)])
    l = [frozenset(1 << j for j in range(r) if hs[j] >> 2*i & 1) for i in range(T4)]
    m = [frozenset(1 << j for j in range(r) if hs[j] >> (2*i+1) & 1) for i in range(T4)]
    assert T == add(*[add(mul(l[i], Psi[2*i+1]), mul(m[i], Psi[2*i])) for i in range(T4)])
    assert kdeg(T, r, 0) == Z
    T1 = kdeg(T, r, 1)
    C = [frozenset(mm ^ (1 << j) for mm in T1 if mm >> j & 1) for j in range(r)]
    for j in range(r): assert C[j] == kdeg(Q[j], r, 0)            # Lemma 3.1
    return T, Q, C
def second_order(T, Q, r):
    T2 = kdeg(T, r, 2)
    tau = {(k, l): frozenset(mm ^ (1 << k) ^ (1 << l) for mm in T2 if mm >> k & 1 and mm >> l & 1)
           for k in range(r) for l in range(k + 1, r)}
    q = [[frozenset(mm ^ (1 << l) for mm in kdeg(Q[k], r, 1) if mm >> l & 1) for l in range(r)] for k in range(r)]
    s = [[add(q[k][l], tau[(k, l)] if k < l else Z) for l in range(r)] for k in range(r)]
    for k in range(r):
        for l in range(r): assert s[k][l] == s[l][k]               # q_kl + q_lk = tau_kl
    return tau, q, s

# ---- r = 8
n = 12; r = 8; cnt = 0
for _ in range(25):
    Psi = sol_Psi(n); hs = randbasis([1 << c for c in range(DH)])
    T, Q, C = check_L(hs, Psi, r, n)
    hd = dual(hs); B = [[b(hd[j], hd[k]) for k in range(r)] for j in range(r)]
    assert add(*[mul(Q[j], Q[k]) for j in range(r) for k in range(j + 1, r) if B[j][k]]) == Z      # 2.4 (r = 8)
    assert add(*[mul(C[j], C[k]) for j in range(r) for k in range(j + 1, r) if B[j][k]]) == Z      # 3.2
    tau, q, s = second_order(T, Q, r)
    D = [add(*[C[j] for j in range(r) if B[j][k]]) for k in range(r)]
    for l in range(r):                                                                          # 3.4 (SO)
        lhs = add(*[mul(s[l][k], D[k]) for k in range(r)])
        rhs = add(*[mul(tau[(k, l)], D[k]) for k in range(l)])
        assert lhs == rhs
    cnt += 1
print("r = 8: normal form, Lemmas 3.1, 3.2, 3.4 (SO with the s of the decomposition): %d random decompositions ok" % cnt)

# ---- r = 7 (rad 1), r = 6 (rad 0), r = 6 (rad 2): adapted bases as in Lemma 2.4
def std(g, idx): return [g[c] for c in idx]
cnt7 = cnt60 = cnt62 = 0
for _ in range(25):
    # r = 7
    n = 11; r = 7; Psi = sol_Psi(n); g = rand_sp()
    hs = randbasis(std(g, range(6))) + [g[6]]; hp = g[7]
    T, Q, C = check_L(hs, Psi, r, n)
    hd = dual(hs[:6]); B = [[b(hd[j], hd[k]) for k in range(6)] for j in range(6)]
    R = bPsi(hp, Psi)
    # Psi = sum h*_j Q_j + h' Q_7 + h_7 R : compare components
    comp = [add(*[sc(hd[j] >> c & 1, Q[j]) for j in range(6)], sc(hp >> c & 1, Q[6]), sc(hs[6] >> c & 1, R)) for c in range(DH)]
    assert comp == Psi
    PB = lambda X: add(*[mul(X[j], X[k]) for j in range(6) for k in range(j + 1, 6) if B[j][k]])
    assert add(PB(Q), mul(Q[6], R)) == Z                                    # (S), r = 7
    R0 = kdeg(R, r, 0); R1 = kdeg(R, r, 1)
    assert add(PB(C), mul(R0, C[6])) == Z                                   # 3.2, r = 7
    tau, q, s = second_order(T, Q, r)
    Dp = [add(*[C[j] for j in range(6) if B[j][k]]) for k in range(6)] + [R0]   # D'_k with R_p = R^(0), u = e_7
    for l in range(r):
        rho = frozenset(mm ^ (1 << l) for mm in R1 if mm >> l & 1)
        lhs = add(*[mul(s[l][k], Dp[k]) for k in range(r)], *[mul(tau[(k, l)], Dp[k]) for k in range(l)])
        assert lhs == mul(C[6], rho)                                        # 3.5 with N = 0
    cnt7 += 1
    # r = 6, rad 0
    n = 10; r = 6; Psi = sol_Psi(n); g = rand_sp()
    hs = randbasis(std(g, range(6))); p1, p2 = g[6], g[7]
    T, Q, C = check_L(hs, Psi, r, n)
    hd = dual(hs); B = [[b(hd[j], hd[k]) for k in range(6)] for j in range(6)]
    R1_, R2_ = bPsi(p2, Psi), bPsi(p1, Psi)
    assert add(*[mul(Q[j], Q[k]) for j in range(6) for k in range(j + 1, 6) if B[j][k]], mul(R1_, R2_)) == Z
    P0 = add(*[mul(C[j], C[k]) for j in range(6) for k in range(j + 1, 6) if B[j][k]])
    assert P0 == mul(kdeg(R1_, r, 0), kdeg(R2_, r, 0))
    assert mul(kdeg(R1_, r, 0), P0) == Z and mul(kdeg(R2_, r, 0), P0) == Z   # 3.3
    cnt60 += 1
    # r = 6, rad 2
    Psi = sol_Psi(n); g = rand_sp()
    hs = randbasis(std(g, range(4))) + [g[4], g[6]]; h5p, h6p = g[5], g[7]
    T, Q, C = check_L(hs, Psi, r, n)
    hd = dual(hs[:4]); B = [[b(hd[j], hd[k]) for k in range(4)] for j in range(4)]
    Ra, Rb = bPsi(h5p, Psi), bPsi(h6p, Psi)
    assert add(*[mul(Q[j], Q[k]) for j in range(4) for k in range(j + 1, 4) if B[j][k]], mul(Q[4], Ra), mul(Q[5], Rb)) == Z
    P0 = add(*[mul(C[j], C[k]) for j in range(4) for k in range(j + 1, 4) if B[j][k]])
    assert P0 == add(mul(C[4], kdeg(Ra, r, 0)), mul(C[5], kdeg(Rb, r, 0)))
    cnt62 += 1
print("r = 7: normal form, (S), 3.2, 3.5 (N = 0, R_p = R^(0)): %d ok;  r = 6 rad 0: %d ok;  r = 6 rad 2: %d ok" % (cnt7, cnt60, cnt62))

# ---- lift independence in 3.5: P(B + u^w) = P(B) + C(u) C(w), D changes by w_k C(u) + u_k C(w)
n = 6
for _ in range(200):
    r = 7; C = [randq(n, .5) for _ in range(r)]
    B = [[0]*r for _ in range(r)]
    for j in range(r):
        for k in range(j + 1, r): B[j][k] = B[k][j] = random.randint(0, 1)
    u = [random.randint(0, 1) for _ in range(r)]; w = [random.randint(0, 1) for _ in range(r)]
    B2 = [[B[j][k] ^ (u[j] & w[k]) ^ (u[k] & w[j]) for k in range(r)] for j in range(r)]
    P = lambda M: add(*[mul(C[j], C[k]) for j in range(r) for k in range(j + 1, r) if M[j][k]])
    Cu = add(*[C[j] for j in range(r) if u[j]]); Cw = add(*[C[j] for j in range(r) if w[j]])
    assert P(B2) == add(P(B), mul(Cu, Cw))
    for k in range(r):
        Dk = add(*[C[j] for j in range(r) if B[j][k]]); Dk2 = add(*[C[j] for j in range(r) if B2[j][k]])
        assert add(Dk, Dk2) == add(sc(w[k], Cu), sc(u[k], Cw))
print("lift independence identities of Lemma 3.5: 200 random cases ok")

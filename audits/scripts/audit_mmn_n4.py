#!/usr/bin/env python3
"""Second AI audit of proofs/MMN_N4_CLAUDE.md (R215 and the checks of rounds 881-885).
Standard library only.  Run: python3 audits/scripts/audit_mmn_n4.py
T1  round 882: divisibility det(Phi) | det R(Phi) at singular Phi (mod p, random X, Z).
T2  R215 key identity: det(X^T diag(Phi',..) Z') is invariant under Phi' -> Phi' g, g in SL_{n-1},
    and is multiplied by det(g)^n for g in GL_{n-1}.
T3  Dieudonne equality case over F_2, n = 3: all 6-dimensional linear subspaces of M_3(F_2)
    consisting of singular matrices (exhaustive over the 788035 subspaces).
T4  slices of <n,n,n-1> in the x direction have rank (n-1) rank(Y) (exhaustive over F_2, n = 3).
T5  counts of round 882.
T6  round 885(a): det of the n = 3 pattern; round 884(2) on random rank n-1 matrices (mod p).
"""
import random, itertools, sys
P = 10007
rnd = random.Random(20261205)

def det_mod(M, p=P):
    M = [r[:] for r in M]; n = len(M); d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % p; inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = M[r][c] * inv % p
            if f: M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
    return d % p

def mul(A, B, p=P):
    return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A]
def T(A): return [list(c) for c in zip(*A)]
def rand(m, n): return [[rnd.randrange(P) for _ in range(n)] for _ in range(m)]
def blockdiag(Phi, n):
    a, b = len(Phi), len(Phi[0]); D = [[0] * (n * b) for _ in range(n * a)]
    for s in range(n):
        for i in range(a):
            for j in range(b): D[s * a + i][s * b + j] = Phi[i][j]
    return D
def rand_rank(n, k):  # random n x n of rank <= k
    return mul(rand(n, k), rand(k, n))

# ---- T1
def t1(n, r, trials=20):
    nz = 0
    for _ in range(trials):
        X, Z = rand(n * n, r), rand(n * n, r)
        Phi = rand_rank(n, n - 1)
        R = mul(mul(T(X), blockdiag(Phi, n)), Z)
        nz += det_mod(R) != 0
    return nz
print("T1 nonzero det R at singular Phi (of 20): n=4,r=12:", t1(4, 12), " n=4,r=13:", t1(4, 13),
      " n=3,r=7:", t1(3, 7), " n=3,r=6:", t1(3, 6))

# ---- T2
def t2(n, trials=10):
    r = n * (n - 1); ok = True
    for _ in range(trials):
        X, Zp = rand(n * n, r), rand(r, r)
        Phi = rand(n, n - 1)
        g = rand(n - 1, n - 1); dg = det_mod(g)
        if dg == 0: continue
        d0 = det_mod(mul(mul(T(X), blockdiag(Phi, n)), Zp))
        d1 = det_mod(mul(mul(T(X), blockdiag(mul(Phi, g), n)), Zp))
        ok &= d1 == d0 * pow(dg, n, P) % P
        # SL: scale first column of g by 1/det
        inv = pow(dg, P - 2, P); h = [[row[0] * inv % P] + row[1:] for row in g]
        assert det_mod(h) == 1
        d2 = det_mod(mul(mul(T(X), blockdiag(mul(Phi, h), n)), Zp))
        ok &= d2 == d0 and d0 != 0
    return ok
print("T2 det R(Phi' g) = det(g)^n det R(Phi'):", "n=3", t2(3), "n=4", t2(4))

# ---- T3  (matrices of M_3(F_2) as 9-bit ints, bit 3*i+j)
def det2(m):
    a = [[(m >> (3 * i + j)) & 1 for j in range(3)] for i in range(3)]
    return (a[0][0] * (a[1][1] * a[2][2] ^ a[1][2] * a[2][1]) ^ a[0][1] * (a[1][0] * a[2][2] ^ a[1][2] * a[2][0])
            ^ a[0][2] * (a[1][0] * a[2][1] ^ a[1][1] * a[2][0])) & 1
NONSING = [m for m in range(512) if det2(m)]
par = [bin(i).count("1") & 1 for i in range(512)]
def subspaces3(nbits=9):
    """all 3-dimensional subspaces of F_2^9 as reduced echelon bases"""
    for piv in itertools.combinations(range(nbits), 3):
        free = []
        for k, pv in enumerate(piv):
            free.append([c for c in range(pv) if c not in piv])  # leading bit = highest: pivot pv, free bits below
        for f0 in range(1 << len(free[0])):
            v0 = (1 << piv[0]) | sum(1 << c for i, c in enumerate(free[0]) if f0 >> i & 1)
            for f1 in range(1 << len(free[1])):
                v1 = (1 << piv[1]) | sum(1 << c for i, c in enumerate(free[1]) if f1 >> i & 1)
                for f2 in range(1 << len(free[2])):
                    v2 = (1 << piv[2]) | sum(1 << c for i, c in enumerate(free[2]) if f2 >> i & 1)
                    yield v0, v1, v2
cnt = 0; sing = []
for k0, k1, k2 in subspaces3():
    cnt += 1
    # V = K^perp ; V singular iff no nonsingular m is orthogonal to k0,k1,k2
    if not any(not (par[m & k0] | par[m & k1] | par[m & k2]) for m in NONSING):
        sing.append((k0, k1, k2))
print("T3 number of 6-dim subspaces of M_3(F_2):", cnt, " all-singular ones:", len(sing))
def classify(K):
    V = [m for m in range(512) if not (par[m & K[0]] | par[m & K[1]] | par[m & K[2]])]
    assert len(V) == 64
    for u in range(1, 8):
        ub = [(u >> j) & 1 for j in range(3)]
        if all(all(sum(((m >> (3 * i + j)) & 1) * ub[j] for j in range(3)) % 2 == 0 for i in range(3)) for m in V):
            return "kernel"
        if all(all(sum(((m >> (3 * i + j)) & 1) * ub[i] for i in range(3)) % 2 == 0 for j in range(3)) for m in V):
            return "cokernel"
    return "OTHER"
cl = [classify(K) for K in sing]
print("   types:", {c: cl.count(c) for c in set(cl)})

# ---- T4: slice of <3,3,2> at Y (3x3 over F_2): map Z' (2x3) -> Z' Y^T ; rank must be 2 rank(Y)
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        v = rows.pop()
        if v:
            r += 1; hb = v.bit_length() - 1
            rows = [w ^ v if (w >> hb) & 1 else w for w in rows]
    return r
bad = 0; ranks = set()
for y in range(512):
    Y = [[(y >> (3 * i + j)) & 1 for j in range(3)] for i in range(3)]
    rows = []
    for a in range(2):
        for b in range(3):   # Z' = E_ab ; (Z' Y^T)[a][c] = Y[c][b]
            rows.append(sum(Y[c][b] << (3 * a + c) for c in range(3)))
    rk = rank2(rows); rY = rank2([sum(Y[i][j] << j for j in range(3)) for i in range(3)])
    ranks.add(rk); bad += rk != 2 * rY
print("T4 slice ranks of <3,3,2> over F_2:", sorted(ranks), " violations of rank = 2 rank(Y):", bad)

# ---- T5
def gauss(n, k, q=2):
    num = den = 1
    for i in range(k): num *= q ** (n - i) - 1; den *= q ** (i + 1) - 1
    return num // den
gl4 = 1
for i in range(4): gl4 *= 2 ** 4 - 2 ** i
print("T5 [16,4]_2 =", gauss(16, 4), " |GL_4(F_2)|^2 =", gl4 ** 2, " quotient (ceil) =", -(-gauss(16, 4) // gl4 ** 2),
      " [9,3]_2 =", gauss(9, 3))

# ---- T6a: det [[a,0,f],[b,d,0],[0,c,e]] = ade + bcf
ok = True
for _ in range(50):
    a, b, c, d, e, f = (rnd.randrange(P) for _ in range(6))
    ok &= det_mod([[a, 0, f], [b, d, 0], [0, c, e]]) == (a * d * e + b * c * f) % P
print("T6a det of the n=3 pattern = ade + bcf:", ok)
# ---- T6b: round 884 (2): det R(Phi)=0 iff col(Z) meets F^n(x)u or col(X) meets F^n(x)v ; test the two directions
def t6b(n, trials=10):
    r = n * n - n; ok = True
    for _ in range(trials):
        # generic X, Z, rank n-1 Phi: all three quantities nonzero
        X, Z = rand(n * n, r), rand(n * n, r)
        A, B = rand(n, n - 1), rand(n - 1, n); Phi = mul(A, B)
        # kernel u of Phi: solve B u = 0 ; cokernel v: v^T A = 0  (via cofactors)
        def nullvec(Mt):  # Mt: (n-1) x n, full rank: u_j = (-1)^j minor_j
            return [((-1) ** j) * det_mod([row[:j] + row[j + 1:] for row in Mt]) % P for j in range(n)]
        u, v = nullvec(B), nullvec(T(A))
        assert all(x == 0 for row in mul(Phi, [[c] for c in u]) for x in row)
        def ext(Mat, w):  # [Mat | I (x) w]
            return [Mat[s * n + i] + [w[i] if g == s else 0 for g in range(n)] for s in range(n) for i in range(n)]
        dz, dx = det_mod(ext(Z, u)), det_mod(ext(X, v))
        dR = det_mod(mul(mul(T(X), blockdiag(Phi, n)), Z))
        ok &= (dR == 0) == (dz == 0 or dx == 0)
        # force col(Z) to meet F^n (x) u: replace first column of Z by c (x) u
        c = [rnd.randrange(1, P) for _ in range(n)]
        Z2 = [[c[s] * u[i] % P] + Z[s * n + i][1:] for s in range(n) for i in range(n)]
        ok &= det_mod(mul(mul(T(X), blockdiag(Phi, n)), Z2)) == 0 and det_mod(ext(Z2, u)) == 0
        X2 = [[c[s] * v[i] % P] + X[s * n + i][1:] for s in range(n) for i in range(n)]
        ok &= det_mod(mul(mul(T(X2), blockdiag(Phi, n)), Z)) == 0 and det_mod(ext(X2, v)) == 0
    return ok
print("T6b round 884 (2) criterion:", "n=3", t6b(3), "n=4", t6b(4))

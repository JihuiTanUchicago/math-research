#!/usr/bin/env python3
"""Second AI audit, item 24c (part 1): independent checks for
proofs/EXPLICIT_LOWER_BOUNDS_PHASE_C_01.md (LB08-LB11) and _C_02.md (LB12-LB14).
Standard library only. Exterior algebra over F_2 = squarefree commutative
algebra; an element is a set of bitmask monomials."""
import itertools, random, sys
random.seed(20261204)

def mul(A, B):
    R = set()
    for a in A:
        for b in B:
            if a & b == 0:
                R ^= {a | b}
    return R

def rank_rows(rows):
    """rank over F_2 of a list of int bitmask rows"""
    piv = {}
    r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h]
            else:
                piv[h] = v; r += 1
                break
    return r

# ---------------- LB08 ----------------
def lb08(m, check_gamma=True):
    blk = [[0,0,1],[1,0,1],[0,1,0]]
    M = [[0]*m for _ in range(m)]
    for k in range(m // 3):
        for i in range(3):
            for j in range(3):
                M[3*k+i][3*k+j] = blk[i][j]
    T = lambda i,j,k,l: (1 if (i==j and k==l) else 0) ^ (M[j][l] if i==k else 0)
    def flat(perm):
        rows = []
        for r1 in range(m):
            for r2 in range(m):
                v = 0
                for c1 in range(m):
                    for c2 in range(m):
                        idx = [0]*4
                        idx[perm[0]], idx[perm[1]], idx[perm[2]], idx[perm[3]] = r1, r2, c1, c2
                        if T(*idx):
                            v |= 1 << (c1*m + c2)
                rows.append(v)
        return rank_rows(rows)
    ranks = (flat((0,1,2,3)), flat((0,2,1,3)), flat((0,3,1,2)))
    return ranks, M

print("== LB08: ranks of the 12|34, 13|24, 14|23 flattenings")
for m in (3, 6, 9, 12):
    ranks, M = lb08(m)
    print("  m =", m, "ranks", ranks, "m^2 =", m*m,
          "(claim only for 6 | m)" if m % 6 else "")
    if m % 6 == 0:
        assert ranks == (m*m,)*3
# gamma_2(Q) = ABCD coefficient for m = 6
m = 6
ranks, M = lb08(m)
X = lambda i: 1 << i
Y = lambda i: 1 << (m + i)
Zv = lambda i: 1 << (2*m + i)
Wv = lambda i: 1 << (3*m + i)
A = {X(i) | Y(i) for i in range(m)}
B = {Zv(i) | Wv(i) for i in range(m)}
C = {X(i) | Zv(i) for i in range(m)}
D = {Y(j) | Wv(l) for j in range(m) for l in range(m) if M[j][l]}
ABCD = mul(mul(A, B), mul(C, D))
target = X(0)|X(3)|Y(0)|Y(4)|Zv(1)|Zv(3)|Wv(1)|Wv(5)
print("  m = 6: ABCD has", len(ABCD), "monomials; stated monomial present:", target in ABCD)
assert target in ABCD
# gamma_2(Q) computed from the monomials of Q directly (independent of R010)
Q = mul(A, B) ^ mul(C, D)
Ql = sorted(Q)
g2 = set()
for a, b in itertools.combinations(Ql, 2):
    if a & b == 0:
        g2 ^= {a | b}
print("  gamma_2(Q) from monomials equals ABCD:", g2 == ABCD)
assert g2 == ABCD

# ---------------- Q_p ----------------
def code(p):
    return [(a, b, (a+b) % p, (a+2*b) % p) for a in range(p) for b in range(p)]
def var(p, g, u):
    return 1 << (g*p + u)
def mono(p, c):
    return var(p,0,c[0]) | var(p,1,c[1]) | var(p,2,c[2]) | var(p,3,c[3])

# ---------------- LB10 ----------------
def gamma_parity(p, j):
    """set of vertex masks covered by an odd number of j-matchings"""
    edges = [mono(p, c) for c in code(p)]
    byfirst = [[mono(p, c) for c in code(p) if c[0] == a] for a in range(p)]
    par = {}
    cnt = 0
    def rec(a, used, k):
        nonlocal cnt
        if k == j:
            par[used] = par.get(used, 0) ^ 1; cnt += 1
            return
        if p - a < j - k:
            return
        rec(a+1, used, k)
        for e in byfirst[a]:
            if e & used == 0:
                rec(a+1, used | e, k+1)
    rec(0, 0, 0)
    return sum(par.values()), cnt

print("== LB10: number of j-matchings and number of odd coefficients of gamma_j(Q_p)")
for p in (3, 5, 7):
    h = 0
    for j in range(1, p+1):
        odd, cnt = gamma_parity(p, j)
        if odd: h = j
        if j >= p-2:
            print("  p =", p, "j =", j, "matchings:", cnt, "odd coefficients:", odd)
        if j >= p-1: assert odd == 0
    print("  p =", p, "h_gamma =", h)
    assert h == p-2

# ---------------- LB11 (p = 3, K = F_4) ----------------
print("== LB11, p = 3")
p = 3
F4mul = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
zpow = [1, 2, 3]            # zeta^0, zeta^1, zeta^2
Cset = set(code(p))
Cperp = set(r for r in itertools.product(range(p), repeat=4)
            if all(sum(x*y for x, y in zip(r, c)) % p == 0 for c in Cset))
# x_{i,u} = sum_r zeta^{-ru} v_{i,r}; coefficient of v_r in Q = sum_c zeta^{-r.c}
ok = True
for r in itertools.product(range(p), repeat=4):
    s = 0
    for c in Cset:
        s ^= zpow[(-sum(x*y for x, y in zip(r, c))) % p]
    ok &= (s == (1 if r in Cperp else 0))
print("  Fourier coefficients of Q_3 are the indicator of C-perp:", ok, "|C-perp| =", len(Cperp))
assert ok and len(Cperp) == 9
for (i, j) in itertools.combinations(range(4), 2):
    assert len(set((r[i], r[j]) for r in Cperp)) == 9
# exhaustive minimum of the invariant balanced rank sum
orbits = {}
for pos in itertools.product(range(p), repeat=4):
    key = min(tuple((pos[i]+c[i]) % p for i in range(4)) for c in Cset)
    orbits.setdefault(key, []).append(pos)
orbs = sorted(orbits.values())
assert len(orbs) == 9 and all(len(o) == 9 for o in orbs)
def flat_rank(positions, perm):
    rows = [0]*(p*p)
    for pos in positions:
        rows[pos[perm[0]]*p + pos[perm[1]]] ^= 1 << (pos[perm[2]]*p + pos[perm[3]])
    return rank_rows(rows)
perms = [(0,1,2,3), (0,2,1,3), (0,3,1,2)]
rk = [[0]*512 for _ in range(3)]
for mask in range(512):
    positions = [pos for k in range(9) if mask >> k & 1 for pos in orbs[k]]
    for f in range(3):
        rk[f][mask] = flat_rank(positions, perms[f])
qmask = sum(1 << k for k in range(9) if orbs[k][0] in Cset or any(pos in Cset for pos in orbs[k]))
assert bin(qmask).count("1") == 1
best = min(rk[0][a] + rk[1][b] + rk[2][qmask ^ a ^ b] for a in range(512) for b in range(512))
print("  exhaustive min of r12 + r13 + r14 over the 2^18 invariant decompositions of Q_3:", best)
assert best == 9
# without invariance a smaller rank sum exists (repository reports 8): not tested here.

# ---------------- LB12 / LB13 ----------------
def lb12_13(p, full=True):
    N = p*p
    cs = code(p)
    Q = set(mono(p, c) for c in cs)
    F = []
    for c in cs:
        F.append(set(var(p,i,c[i]) | var(p,j,c[j]) for i in range(4) for j in range(i+1,4)))
    L = [set(var(p,g,u) for u in range(p)) for g in range(4)]
    B = mul(L[0], L[1]); D = mul(L[2], L[3])
    A = set()
    for f in F: A ^= f
    S2 = set()
    for i in range(4):
        for j in range(i+1, 4):
            S2 ^= mul(L[i], L[j])
    assert A == S2
    tot = mul(B, D)
    for i in range(N):
        for j in range(i+1, N):
            tot ^= mul(F[i], F[j])
    print("  p =", p, ": Q = BD + sum_{c<d} F_c F_d :", tot == Q)
    assert tot == Q
    if not full: return
    basis = F + [B, D]
    n = N + 2
    # dim S
    monos = {}
    def vec(el):
        v = 0
        for mo in el:
            if mo not in monos: monos[mo] = len(monos)
            v |= 1 << monos[mo]
        return v
    assert rank_rows([vec(b) for b in basis]) == n
    pairs = [(i, j) for i in range(n) for j in range(i+1, n)]
    # elimination with tags: each row = (image vector, tag bitmask over pairs)
    m4 = {}
    def vec4(el):
        v = 0
        for mo in el:
            if mo not in m4: m4[mo] = len(m4)
            v |= 1 << m4[mo]
        return v
    piv = {}
    kernel = []
    for k, (i, j) in enumerate(pairs):
        v = vec4(mul(basis[i], basis[j])); t = 1 << k
        while v:
            h = v.bit_length() - 1
            if h in piv:
                v ^= piv[h][0]; t ^= piv[h][1]
            else:
                piv[h] = (v, t); break
        if not v: kernel.append(t)
    print("  p =", p, ": dim S =", n, " dim ker(mu on Lambda^2 S) =", len(kernel))
    assert len(kernel) == 2
    # kernel restricted to Lambda^2 W
    wmask = sum(1 << k for k, (i, j) in enumerate(pairs) if j < N)
    inW = [t for t in (kernel[0], kernel[1], kernel[0] ^ kernel[1]) if t & ~wmask == 0]
    print("     kernel elements inside Lambda^2 W:", len(inW))
    assert not inW
    # one lift of Q, then the 4 lifts and their ranks
    v = vec4(Q); t = 0
    while v:
        h = v.bit_length() - 1
        assert h in piv, "Q not in the image"
        v ^= piv[h][0]; t ^= piv[h][1]
    ranks = []
    for add in (0, kernel[0], kernel[1], kernel[0] ^ kernel[1]):
        tt = t ^ add
        rows = [0]*n
        for k, (i, j) in enumerate(pairs):
            if tt >> k & 1:
                rows[i] |= 1 << j; rows[j] |= 1 << i
        ranks.append(rank_rows(rows))
    print("     ranks of the four lifts of Q in Lambda^2 S:", ranks, " N + 1 =", N + 1)
    assert ranks == [N + 1]*4

print("== LB12, LB13")
lb12_13(3)
lb12_13(5)
if "--p7" in sys.argv:
    lb12_13(7)

# ---------------- LB14 ----------------
print("== LB14: diagonal sparse-rank inequality e >= (d^2/r - d)/2 on random low-rank matrices")
bad = 0; trials = 0; tight = 0
for _ in range(3000):
    n = random.randint(4, 14)
    r0 = random.randint(1, 4)
    us = [random.getrandbits(n) for _ in range(r0)]
    vs = [random.getrandbits(n) for _ in range(r0)]
    rows = []
    for i in range(n):
        v = 0
        for u, w in zip(us, vs):
            if u >> i & 1: v ^= w
        rows.append(v)
    r = rank_rows(rows)
    if r == 0: continue
    d = sum(rows[i] >> i & 1 for i in range(n))
    e = sum(bin(rows[i]).count("1") for i in range(n)) - d
    trials += 1
    if 2*e*r < d*d - d*r: bad += 1
    if d > r: tight += 1
print("  trials:", trials, "violations:", bad, "(trials with d > r, where the bound is nontrivial:", tight, ")")
assert bad == 0
# Fourier-charge inequality N <= sum s_i r_i is checked on binary invariant
# decompositions implicitly (s_i <= 1 there) by the exhaustive LB11 minimum.
print("ALL CHECKS PASSED")

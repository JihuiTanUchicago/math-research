#!/usr/bin/env python3
"""Audit tests for proofs/PROBE_GADGET.md (R029). Standard library only.
Exterior algebra over F2 = squarefree commutative algebra; an element is a
frozenset of bitmask monomials."""
import random, itertools, sys
random.seed(20261130)

def mul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                out ^= {a | b}
    return frozenset(out)
def add(*Ps):
    out = set()
    for P in Ps: out ^= set(P)
    return frozenset(out)
def rand2(vars_):
    return frozenset((1 << i) | (1 << j) for i, j in itertools.combinations(vars_, 2) if random.random() < .5)
def rand4(vars_):
    return frozenset(sum(1 << i for i in c) for c in itertools.combinations(vars_, 4) if random.random() < .5)
def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; low = p & -p
            rows = [x ^ p if x & low else x for x in rows]
    return r
def rank2(F, n):
    rows = [0] * n
    for m in F:
        i, j = [b for b in range(n) if m >> b & 1]
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    return rank_rows(rows)
def ev(F, x, y):  # F(x,y) = iota_y iota_x F, x,y bitmask functionals
    s = 0
    for m in F:
        i, j = [b for b in range(m.bit_length()) if m >> b & 1]
        s ^= ((x >> i) & (y >> j) ^ (x >> j) & (y >> i)) & 1
    return s
def proj(F, mask):  # keep monomials inside mask (bidegree (0,2) part when mask = Y)
    return frozenset(m for m in F if m & ~mask == 0)

# (1) identity (1) and the upper bound decomposition of item 1
cnt = 0
for _ in range(300):
    nx, ny = random.randint(4, 6), random.randint(2, 5)
    X = range(nx); Y = range(nx, nx + ny)
    s, r = random.randint(0, 2), random.randint(0, 2); k = 2 * s + r
    QX = rand4(X); A = [rand2(X) for _ in range(k)]; B = [rand2(Y) for _ in range(k)]
    if r == 2 and random.random() < .5: A[-1] = A[-2]          # r0 < r
    Qh = add(QX, *[mul(A[i], B[i]) for i in range(k)], *[mul(B[2*j], B[2*j+1]) for j in range(s)])
    Qres = add(QX, *[mul(A[2*j], A[2*j+1]) for j in range(s)])
    m = []
    for j in range(s):
        m += [add(A[2*j+1], B[2*j]), add(A[2*j], B[2*j+1])]
    rhs = add(Qres, *[mul(m[2*j], m[2*j+1]) for j in range(s)], *[mul(A[i], B[i]) for i in range(2*s, k)])
    assert Qh == rhs
    C = [rand2(X) for _ in range(k)]
    rhs2 = add(add(Qres, *[mul(A[i], C[i]) for i in range(2*s, k)]),
               *[mul(m[2*j], m[2*j+1]) for j in range(s)],
               *[mul(A[i], add(B[i], C[i])) for i in range(2*s, k)])
    assert Qh == rhs2
    cnt += 1
print("(1) identity (1) and the item-1 decomposition: %d random instances ok" % cnt)

# (2) probe lemma: every nonzero combination has rank exactly 2*ell (exhaustive in c)
tot = 0
for ell in range(1, 6):
    for k in range(1, 7):
        n = 2 * ell + k - 1
        u = list(range(ell)); v = list(range(ell, n))
        # random change of basis is unnecessary: rank is basis independent
        B = [frozenset((1 << u[j]) | (1 << v[j + i]) for j in range(ell)) for i in range(k)]
        for c in range(1, 1 << k):
            F = add(*[B[i] for i in range(k) if c >> i & 1])
            assert rank2(F, n) == 2 * ell, (ell, k, c)
            tot += 1
print("(2) probe lemma, ell <= 5, k <= 6: %d nonzero combinations, all of rank 2*ell" % tot)

# (3) Step 1 with rho = 2: T = F ^ G, mu(T) = FG in Lambda^4 X.
# Claim: p(T(x^y)) = p(F(x,y)G + G(x,y)F) has rank <= 2*rho = 4.
# X = 2 or 3 variables, Y = 6 variables, so rank up to 6 is possible a priori.
def solve_G(F, n, Xmask):
    """basis of {G in Lambda^2 V : F*G in Lambda^4 X}"""
    pairs = [(1 << i) | (1 << j) for i, j in itertools.combinations(range(n), 2)]
    # column vector of constraints for each basis pair
    cols = []
    for q in pairs:
        prod = mul(F, frozenset([q]))
        cols.append(frozenset(m for m in prod if m & ~Xmask))
    # kernel of the map c -> sum c_q cols[q], by elimination with tracking
    piv = {}; ker = []
    for idx, col in enumerate(cols):
        vec = set(col); tr = 1 << idx
        while vec:
            lead = max(vec)
            if lead in piv:
                pv, pt = piv[lead]; vec ^= pv; tr ^= pt
            else:
                piv[lead] = (frozenset(vec), tr); break
        if not vec: ker.append(tr)
    return [frozenset(pairs[i] for i in range(len(pairs)) if t >> i & 1) for t in ker]
def randlin(n):
    return frozenset(1 << i for i in range(n) if random.random() < .5)
maxseen = 0; cases = 0; nontrivial = 0
for trial in range(120):
    nx = random.choice([2, 3]); ny = 6; n = nx + ny
    Xmask = (1 << nx) - 1; Ymask = ((1 << n) - 1) ^ Xmask
    kind = trial % 3
    if kind == 0: F = add(mul(randlin(n), randlin(n)), mul(randlin(n), randlin(n)))
    elif kind == 1: F = mul(randlin(n), randlin(n))
    else: F = add(mul(randlin(n), randlin(n)), mul(randlin(n), randlin(n)), mul(randlin(n), randlin(n)))
    if not F: continue
    basis = solve_G(F, n, Xmask)
    for _ in range(40):
        G = add(*[b for b in basis if random.random() < .5])
        if not G or G == F: continue
        assert all(m & ~Xmask == 0 for m in mul(F, G))
        cases += 1
        for x, y in itertools.combinations(range(1, 1 << n), 2) if n <= 0 else \
                [(random.randrange(1, 1 << n), random.randrange(1, 1 << n)) for _ in range(60)] + \
                [(1 << i, 1 << j) for i, j in itertools.combinations(range(n), 2)]:
            Txy = add(G if ev(F, x, y) else frozenset(), F if ev(G, x, y) else frozenset())
            rk = rank2(proj(Txy, Ymask), n)
            maxseen = max(maxseen, rk)
            assert rk <= 4, (F, G, x, y, rk)
        if rank2(proj(G, Ymask), n) >= 4: nontrivial += 1
print("(3) Step 1 for rho = 2 (dim Y = 6): %d pairs (F,G) with FG in Lambda^4 X, max rank of p(T(x^y)) = %d <= 4; "
      "%d pairs have rank p(G) >= 4" % (cases, maxseen, nontrivial))

# (4) Step 3 rank formula on synthetic block forms: rank(W0 + sum a_l^(m'_l+d_l) + sum m^m)
# = rank W0 + 2 r0 + 2 s when the listed vectors are independent of Z' and of each other.
def rank_alt(pairs_, dim):
    rows = [0] * dim
    for a, b in pairs_:   # a ^ b with a,b bitmask vectors in an abstract space of dimension dim
        for i in range(dim):
            if a >> i & 1: rows[i] ^= b
            if b >> i & 1: rows[i] ^= a
    return rank_rows(rows)
ok = 0
for _ in range(2000):
    zp, r0, s = random.randint(0, 5), random.randint(0, 3), random.randint(0, 3)
    dim = zp + 2 * r0 + 2 * s
    # abstract coordinates: Z' = first zp, a_l next r0, m'_l next r0, m_j last 2s; Z = Z' + <a_l>
    W0 = [(random.randrange(1 << zp), random.randrange(1 << zp)) for _ in range(random.randint(0, 3))] if zp else []
    a = [1 << (zp + l) for l in range(r0)]
    mp = [1 << (zp + r0 + l) for l in range(r0)]
    m = [1 << (zp + 2 * r0 + j) for j in range(2 * s)]
    d = [random.randrange(1 << (zp + r0)) for _ in range(r0)]   # d_l in Z
    H = W0 + [(a[l], mp[l] ^ d[l]) for l in range(r0)] + [(m[2*j], m[2*j+1]) for j in range(s)]
    assert rank_alt(H, dim) == rank_alt(W0, dim) + 2 * r0 + 2 * s
    ok += 1
print("(4) rank formula of Step 3 on %d synthetic block forms ok" % ok)

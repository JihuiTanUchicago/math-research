#!/usr/bin/env python3
"""Second AI audit, pass 2 (run 267) of proofs/KERNEL_SUPPORT_RANK.md (R003).
New angle: the proof chain is rederived from the explicit form of R001
    i_y i_x (A B) = A(x,y) B + B(x,y) A + (i_x A)(i_y B) + (i_y A)(i_x B)
and tested with generators of kernel elements that pass 1 did not use:
 (a) R001 in this explicit form for ARBITRARY x, y in V^* (not basis vectors);
 (b) s = 2, n = 5: random kernel elements of rank 4 from the null space of
     mu on Lambda^2 U, U a random 4-dimensional subspace of Lambda^2 V;
     normal form T = A1^B1 + A2^B2 computed, then for ALL 1024 forms beta:
     symplectic decomposition beta = sum x_k ^ y_k, C = T(phi) = sum L_k,
     L_k = E_k, rank E_k <= 4s, rank C <= 4s q(2s);
 (c) s = 2, n = 8: explicit family A2 = xy, B1 = xc+yd, A1 = xa+yb+cd,
     B2 = ad+bc+xe+yf after a random change of basis; same checks on random
     forms beta, and the maximal rank over the support.
Elements of the exterior algebra over F2 = sets of bitmask monomials."""
import random, itertools
random.seed(267)
def mul(a, b):
    out = set()
    for m in a:
        for k in b:
            if not m & k: out ^= {m | k}
    return frozenset(out)
def add(*xs):
    out = set()
    for x in xs: out ^= set(x)
    return frozenset(out)
def contract(x, a):            # x in V^* as bitmask of coordinates
    out = set()
    for m in a:
        t = m & x
        while t:
            b = t & -t; out ^= {m ^ b}; t ^= b
    return frozenset(out)
def ev(a, x, y):               # A(x,y) = i_y i_x A, a scalar
    return 1 if contract(y, contract(x, a)) else 0
def rank_rows(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [q ^ p if q & lb else q for q in rows]
    return r
def brank(a, n):               # rank of a bivector = rank of its Gram matrix
    rows = [0] * n
    for m in a:
        i = (m & -m).bit_length() - 1; j = m.bit_length() - 1
        rows[i] ^= 1 << j; rows[j] ^= 1 << i
    return rank_rows(rows)
def rand_biv(n, p=0.5):
    return frozenset((1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n) if random.random() < p)
def pair(beta, a):             # <beta, A>, beta = set of monomials z_i^* ^ z_j^*
    return len(beta & a) & 1
def symplectic(beta, n):
    """beta (alternating form as set of pair masks) -> list of (x,y), beta = sum x^y, len = rank/2."""
    M = [[0] * n for _ in range(n)]
    for m in beta:
        i = (m & -m).bit_length() - 1; j = m.bit_length() - 1; M[i][j] = M[j][i] = 1
    out = []
    while True:
        ij = next(((i, j) for i in range(n) for j in range(n) if M[i][j]), None)
        if ij is None: return out
        i, j = ij
        x = sum(M[i][k] << k for k in range(n))      # row i  (functional beta(e_i, .))
        y = sum(M[j][k] << k for k in range(n))      # row j
        out.append((x, y))
        # beta = x ^ y + beta', with x^y(u,v) = x(u)y(v)+x(v)y(u)
        for u in range(n):
            for v in range(n):
                M[u][v] ^= ((x >> u & 1) & (y >> v & 1)) ^ ((x >> v & 1) & (y >> u & 1))
def wedge_form(x, y, n):       # x ^ y as a set of pair masks
    return frozenset((1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)
                     if ((x >> i & 1) & (y >> j & 1)) ^ ((x >> j & 1) & (y >> i & 1)))
def q(d):
    r = 0
    while (r + 1) * (r + 2) // 2 <= d: r += 1
    return r

# (a) explicit R001 for arbitrary x, y
cnt = 0
for n in (5, 6, 7, 8):
    for _ in range(150):
        A, B = rand_biv(n), rand_biv(n)
        x, y = random.randrange(1, 1 << n), random.randrange(1, 1 << n)
        lhs = contract(y, contract(x, mul(A, B)))
        rhs = add(B if ev(A, x, y) else (), A if ev(B, x, y) else (),
                  mul(contract(x, A), contract(y, B)), mul(contract(y, A), contract(x, B)))
        assert lhs == rhs
        assert ev(A, x, x) == 0
        assert ev(A, x, y) == pair(wedge_form(x, y, n), A)      # pairing convention of the note
        cnt += 1
print("(a) explicit R001 with arbitrary x, y in V^* and pairing <x^y, A> = A(x,y):", cnt, "random cases ok")

def check_chain(pairs, n, betas, tag):
    s = len(pairs)
    assert not add(*[mul(A, B) for A, B in pairs]), "not in the kernel"
    maxC = maxE = 0; tested = 0
    for beta in betas:
        dec = symplectic(beta, n)
        assert add(*[wedge_form(x, y, n) for x, y in dec]) == beta and 2 * len(dec) == brank(beta, n)
        C = add(*[add(B if pair(beta, A) else (), A if pair(beta, B) else ()) for A, B in pairs])
        Ls = []
        for x, y in dec:
            L = add(*[add(B if ev(A, x, y) else (), A if ev(B, x, y) else ()) for A, B in pairs])
            E = add(*[add(mul(contract(x, A), contract(y, B)), mul(contract(y, A), contract(x, B))) for A, B in pairs])
            assert L == E, "L_k != E_k"
            rE = brank(E, n); assert rE <= 4 * s; maxE = max(maxE, rE); Ls.append(L)
        assert add(*Ls) == C
        rC = brank(C, n); assert rC <= 4 * s * q(2 * s); maxC = max(maxC, rC); tested += 1
    return tested, maxC, maxE

# (b) n = 5, random kernel elements of rank 4
n = 5; pairs_all = [(1 << i) | (1 << j) for i in range(n) for j in range(i + 1, n)]
allbeta = [frozenset(p for k, p in enumerate(pairs_all) if t >> k & 1) for t in range(1 << len(pairs_all))]
quartics = [m for m in range(1 << n) if bin(m).count("1") == 4]
done = 0; tot = 0; mC = mE = 0; tries = 0
while done < 12:
    tries += 1
    U = [rand_biv(n) for _ in range(4)]
    vec = lambda a: sum(1 << pairs_all.index(m) for m in a)
    if rank_rows([vec(u) for u in U]) < 4: continue
    idx = list(itertools.combinations(range(4), 2))
    prods = [sum(1 << quartics.index(m) for m in mul(U[i], U[j])) for i, j in idx]
    sols = [t for t in range(1, 64) if not __import__("functools").reduce(lambda a, b: a ^ b, [prods[k] for k in range(6) if t >> k & 1], 0)]
    for t in sols:
        c = [[0] * 4 for _ in range(4)]
        for k, (i, j) in enumerate(idx):
            if t >> k & 1: c[i][j] = c[j][i] = 1
        if rank_rows([sum(c[i][j] << j for j in range(4)) for i in range(4)]) != 4: continue
        # normal form: T = A1^B1 + A2^B2
        prs = []
        cc = [row[:] for row in c]
        while any(any(r) for r in cc):
            i, j = next((i, j) for i in range(4) for j in range(4) if cc[i][j])
            a = [cc[k][j] for k in range(4)]; b = [cc[i][k] for k in range(4)]
            prs.append((add(*[U[k] for k in range(4) if a[k]]), add(*[U[k] for k in range(4) if b[k]])))
            for u in range(4):
                for v in range(4): cc[u][v] ^= (a[u] & b[v]) ^ (a[v] & b[u])
        assert len(prs) == 2 and rank_rows([vec(z) for pr in prs for z in pr]) == 4
        te, a_, b_ = check_chain(prs, n, allbeta, "b"); tot += te; mC = max(mC, a_); mE = max(mE, b_); done += 1
        break
print("(b) s=2, n=5: %d random rank-4 kernel elements (from %d random U), all 1024 forms each: %d cases, chain ok; max rank C = %d, max rank E_k = %d (bounds 16 and 8 are vacuous at n=5: identities only)" % (done, tries, tot, mC, mE))

# (c) n = 8 family with random change of basis
n = 8; tot = 0; mC = mE = 0; msup = 0
for rep in range(25):
    while True:
        vs = [random.randrange(1, 1 << n) for _ in range(n)]
        if rank_rows(vs) == n: break
    V = [frozenset(1 << i for i in range(n) if v >> i & 1) for v in vs]
    x, y, a, b, c, d, e, f = V
    A2 = mul(x, y); B1 = add(mul(x, c), mul(y, d)); A1 = add(mul(x, a), mul(y, b), mul(c, d))
    B2 = add(mul(a, d), mul(b, c), mul(x, e), mul(y, f))
    prs = [(A1, B1), (A2, B2)]
    assert mul(A1, B1) == mul(A2, B2) and mul(A1, B1)
    sup = [add(*[z for k, z in enumerate((A1, B1, A2, B2)) if t >> k & 1]) for t in range(1, 16)]
    assert all(sup)                                   # the four bivectors are independent: rank T = 4
    msup = max(msup, max(brank(z, n) for z in sup))
    betas = [rand_biv(n, random.choice((0.1, 0.3, 0.5))) for _ in range(60)]
    te, a_, b_ = check_chain(prs, n, betas, "c"); tot += te; mC = max(mC, a_); mE = max(mE, b_)
print("(c) s=2, n=8 family, 25 random bases: %d (T, beta) cases, chain ok; max rank over supports = %d, max rank E_k = %d (bound 16 vacuous at n=8)" % (tot, msup, mE))

#!/usr/bin/env python3
"""Audit pass 2 of papers/fpt_theorem.tex (second AI audit, run 265).

Independent planted test of Sections 4, 6 and of step 2 (a)-(c) of the
algorithm of Section 7, with a projection pi that is NOT injective on V and a
complement X of ker pi that is NOT a coordinate subspace.  Written from the
text of the paper only (no code taken from experiments/a-strength/r318*.py).

Exterior algebra over F2 = squarefree commutative algebra; an element is a
Python set of bitmask monomials.  Standard library only.
    python3 audits/scripts/audit_fpt_paper_pass2.py        (about 1 minute)
"""
import random, sys, itertools

def add(P, Q): return P ^ Q
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                R ^= {a | b}
    return R
def vec(v):                       # vector mask -> degree one element
    return {1 << i for i in range(v.bit_length()) if v >> i & 1}
def unvec(P):
    m = 0
    for a in P: m |= a
    return m
def contract(P, x):               # x = functional mask, x(z_i) = bit i
    R = set()
    for a in P:
        b = a & x
        while b:
            low = b & -b
            R ^= {a ^ low}
            b ^= low
    return R
def apply_map(P, img):            # img[i] = image vector mask of z_i
    R = set()
    for a in P:
        T = {0}
        i = 0
        while a >> i:
            if a >> i & 1: T = mul(T, vec(img[i]))
            i += 1
        R ^= T
    return R
def rank(vs):
    piv = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; break
    return len(piv)
class Enc:                        # monomial sets -> ints
    def __init__(s): s.d = {}
    def __call__(s, P):
        r = 0
        for a in P: r |= 1 << s.d.setdefault(a, len(s.d))
        return r
def solve(cols, rhs):
    """coefficient mask c with sum_{i in c} cols[i] = rhs, or None; also rank."""
    piv = {}
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
    out = []
    for r in rhs:
        c = 0
        while r:
            h = r.bit_length() - 1
            if h not in piv: c = None; break
            r ^= piv[h][0]; c ^= piv[h][1]
        out.append(c)
    return out, len(piv)
def kernel(cols):
    piv = {}; ker = []
    for i, v in enumerate(cols):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        if v == 0: ker.append(c)
    return ker
def support(C, n):                # spanning list of S(C)
    return [unvec(contract(C, 1 << a)) for a in range(n)]
def rk2(C, n): return rank(support(C, n))
def indep_functionals(C, n):
    """coordinate functionals whose contractions of C are a basis of S(C)."""
    piv = {}; out = []
    for a in range(n):
        v = unvec(contract(C, 1 << a))
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h]
            else: piv[h] = v; out.append(a); break
    return out
def rnd2(n, rng, r):              # random 2-form that is a sum of r products
    C = set()
    for _ in range(r):
        C ^= mul(vec(rng.randrange(1, 1 << n)), vec(rng.randrange(1, 1 << n)))
    return C
def residual(M, F):
    R = set()
    for j in range(len(F)):
        for k in range(j + 1, len(F)):
            if M[j][k]: R ^= mul(F[j], F[k])
    return R

def Jcols(M, F, E, n):
    """columns of J (Section 4) on the basis (j, a), a in indep_functionals(E_j)."""
    idx = []; cols = []
    for j in range(len(E)):
        for a in indep_functionals(E[j], n):
            v = contract(E[j], 1 << a)
            col = set()
            for i in range(len(E)):
                if M[i][j]: col ^= mul(F[i], v)
            idx.append((j, a)); cols.append(col)
    return idx, cols

def gauge_reduce(M, G, E, Q, n, stats):
    """Proof of Proposition 10 run as an algorithm, until J is injective."""
    while True:
        F = [G[j] ^ E[j] for j in range(len(E))]
        idx, cols = Jcols(M, F, E, n)
        enc = Enc()
        ker = kernel([enc(c) for c in cols])
        if not ker: return E
        stats['gauge_steps'] += 1
        c = ker[0]
        ell = [0] * len(E)
        for b, (j, a) in enumerate(idx):
            if c >> b & 1: ell[j] |= 1 << a
        a_ = next(j for j in range(len(E)) if ell[j])
        # ell_a restricted to S_a is nonzero (functionals independent mod S_a^perp)
        y = next(s for s in spanall(support(E[a_], n)) if bin(s & ell[a_]).count('1') & 1)
        before = sum(rk2(e, n) for e in E)
        E = [E[j] ^ mul(vec(y), contract(E[j], ell[j])) for j in range(len(E))]
        assert residual(M, [G[j] ^ E[j] for j in range(len(E))]) == Q, 'G3 fails'
        after = sum(rk2(e, n) for e in E)
        assert after < before, 'rank did not drop'
def spanall(vs):
    basis = []
    piv = {}
    for v in vs:
        w = v
        while w:
            h = w.bit_length() - 1
            if h in piv: w ^= piv[h]
            else: piv[h] = w; basis.append(v); break
    for c in range(1, 1 << len(basis)):
        s = 0
        for i, b in enumerate(basis):
            if c >> i & 1: s ^= b
        yield s

def inv_images(B, n):
    """B = list of n independent vector masks (new basis b_0..b_{n-1} in old
    coordinates).  Return img with img[i] = coordinates of z_i in basis B."""
    # solve by elimination with tracking
    piv = {}
    for i, v in enumerate(B):
        c = 1 << i
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); break
        assert v, 'not a basis'
    img = []
    for i in range(n):
        r = 1 << i; c = 0
        while r:
            h = r.bit_length() - 1
            r ^= piv[h][0]; c ^= piv[h][1]
        img.append(c)
    return img

def adapted_basis(n, d, rng, kill=None):
    """random pi: F2^n -> F2^d of rank d given by its kernel O (dimension n-d,
    containing the vector `kill` if given) and a random complement X."""
    while True:
        O = [rng.randrange(1, 1 << n) for _ in range(n - d)]
        if kill is not None: O[0] = kill
        if rank(O) < n - d: continue
        Xb = [rng.randrange(1, 1 << n) for _ in range(d)]
        if rank(O + Xb) == n: return Xb + O      # new coordinates: x = bits < d

def algorithm_step2(M, Gn, Qn, e, n, d):
    """Steps (a), (b), (c) of Section 7 in adapted coordinates (x: bits < d,
    o_k: bit d+k).  e = candidate tuple in Lambda^2 X.  Returns (verdict, E)."""
    m = len(e); lowm = (1 << d) - 1
    GX = [{a for a in G if a & ~lowm == 0} for G in Gn]
    FX = [GX[j] ^ e[j] for j in range(m)]
    idx, cols = Jcols(M, FX, e, d)                       # J_X
    b = []
    for k in range(n - d):
        ok = 1 << (d + k)
        Qk = {a ^ ok for a in Qn if a & ~lowm == ok}
        bk = set(Qk)
        for j in range(m):
            gjk = {a ^ ok for a in Gn[j] if a & ~lowm == ok}
            for i in range(m):
                if M[i][j]: bk ^= mul(FX[i], gjk)
        b.append(bk)
    enc = Enc()
    sol, r = solve([enc(c) for c in cols], [enc(x) for x in b])
    if r < len(cols): return 'J_X not injective', None
    if any(s is None for s in sol): return 'b_k not in image', None
    E = []
    for j in range(m):
        img = [1 << a for a in range(d)]
        for k in range(n - d):
            for bi, (jj, a) in enumerate(idx):
                if jj == j and sol[k] >> bi & 1:
                    img[a] ^= 1 << (d + k)   # ell_j^k = sum of chosen e_a^*; value on x_a
        E.append(apply_map(e[j], img))
    ok = residual(M, [Gn[j] ^ E[j] for j in range(m)]) == Qn
    return ('accept' if ok else 'fails (c)'), E

def trial(n, d, m, rng, stats, forced=False, bad=False):
    while True:
        M = [[0] * m for _ in range(m)]
        for j in range(m):
            for k in range(j + 1, m):
                M[j][k] = M[k][j] = rng.randrange(2)
        if any(any(r) for r in M): break
    F = [rnd2(n, rng, 3) for _ in range(m)]
    E = [rnd2(n, rng, rng.choice([1, 1, 2])) for _ in range(m)]
    if forced:                    # F_2 = v a, E_1 = v w + ...: J has a kernel
        M = [[0] * m for _ in range(m)]; M[0][1] = M[1][0] = 1
        v = rng.randrange(1, 1 << n)
        F[1] = mul(vec(v), vec(rng.randrange(1, 1 << n)))
        E[0] = mul(vec(v), vec(rng.randrange(1, 1 << n))) ^ rnd2(n, rng, 1)
    Q = residual(M, F)
    G = [F[j] ^ E[j] for j in range(m)]
    if not Q: stats['Q=0 skipped'] += 1; return
    E = gauge_reduce(M, G, E, Q, n, stats)      # now J injective (Prop. 10 conclusion)
    Fm = [G[j] ^ E[j] for j in range(m)]
    tot = sum(rk2(x, n) for x in E)
    if tot == 0: stats['error rank 0 skipped'] += 1; return
    S = [s for x in E for s in support(x, n)]
    kill = None
    if bad:
        kill = next(s for s in S if s)          # pi kills a nonzero vector of sum S_j
    B = adapted_basis(n, d, rng, kill)
    img = inv_images(B, n)
    Qn = apply_map(Q, img); Gn = [apply_map(x, img) for x in G]
    En = [apply_map(x, img) for x in E]; Fn = [apply_map(x, img) for x in Fm]
    assert residual(M, Fn) == Qn
    lowm = (1 << d) - 1
    # goodness of pi for (sum S_j, im J)
    Sn = [s for x in En for s in support(x, n)]
    inj1 = rank([s & lowm for s in Sn]) == rank(Sn)
    idx, cols = Jcols(M, Fn, En, n)
    enc = Enc(); enc2 = Enc()
    rJ = rank([enc(c) for c in cols])
    assert rJ == len(cols) == tot, 'J not injective after gauge reduction'
    rJp = rank([enc2({a for a in c if a & ~lowm == 0}) for c in cols])
    good = inj1 and rJp == rJ
    e = [{a for a in x if a & ~lowm == 0} for x in En]      # Lambda^2 pi (E_j)
    verdict, Er = algorithm_step2(M, Gn, Qn, e, n, d)
    key = ('bad pi' if bad else ('good pi' if good else 'pi not good (random)'))
    stats[key] += 1
    if good:
        # Lemma 16: rank and support preserved
        for j in range(m):
            assert rk2(e[j], d) == rk2(En[j], n), 'X1 rank'
        assert verdict == 'accept', verdict          # Lemmas 17, 18
        assert Er == En, 'rebuilt tuple differs from the planted minimal one'
        stats['good pi: rebuilt = planted, (c) passes'] += 1
        # negative control: perturb one candidate e_j by a product of two vectors of X
        e2 = list(e); e2[0] = e2[0] ^ mul(vec(rng.randrange(1, 1 << d)), vec(rng.randrange(1, 1 << d)))
        if e2[0] != e[0]:
            v2, _ = algorithm_step2(M, Gn, Qn, e2, n, d)
            stats['control wrong e_1: ' + v2] += 1
    else:
        same = (Er == En) if Er is not None else False
        stats[key + ': ' + verdict + (', rebuilt = planted' if same else '')] += 1
        if bad: assert not same      # rank of rebuilt E_j = rank e_j < rank E_j for some j

def main():
    rng = random.Random(20261218)
    from collections import Counter
    for (n, d, m, N, forced, bad) in [(12, 8, 2, 150, False, False), (12, 7, 3, 150, False, False),
                                      (13, 6, 2, 150, False, False), (12, 8, 2, 60, True, False),
                                      (12, 8, 2, 100, False, True), (12, 5, 2, 150, False, False)]:
        stats = Counter()
        for _ in range(N): trial(n, d, m, rng, stats, forced, bad)
        print('n=%d d=%d m=%d trials=%d forced_kernel=%s bad_pi=%s' % (n, d, m, N, forced, bad))
        for k in sorted(stats): print('   %-60s %d' % (k, stats[k]))
    print('all assertions passed')
main()

#!/usr/bin/env python3
"""Audit run 271 (item 20, pass 2): scaled end-to-end run of the R008 chain.
Written from the STATEMENTS of FPT_STEP1_CLUSTERING.md, FPT_STEP3_GAUGE.md and
FPT_STEP5_EXTENSION.md; no author code.

What is faithful: greedy centers with the true threshold 8t on all coordinate
pairs; error bound rho = 12t; the gauge move of G4 executed until J is
injective; Lemmas X1 to X3 and the algorithm of step 5 section 3 for a given
projection and given tuple (e_j).
What is NOT faithful (oracle / scaling): (i) the skeleton is found with the
planted decomposition (the enumeration over 2^{O(t^2)} skeletons is replaced
by: all ordered bases of U for t = 1, the planted basis for t = 2); (ii) the
projection is a coordinate projection of a generic instance onto D
coordinates, not a member of the families of step 4; (iii) the enumeration of
all tuples (e_j) of rank <= rho in Lambda^2 X is replaced by the true tuple
plus perturbed controls.
Usage: python3 audit_fpt_end_to_end_scaled.py
"""
import random, itertools, sys, time

def bits(v):
    while v:
        b = v & -v; yield b.bit_length() - 1; v ^= b

def elim(vecs):
    """vecs: list of ints. Returns (basis [(vec, combo)], deps [combo])."""
    piv = {}; basis = []; deps = []
    for idx, v in enumerate(vecs):
        c = 1 << idx
        while v:
            h = v.bit_length() - 1
            if h in piv:
                pv, pc = piv[h]; v ^= pv; c ^= pc
            else:
                piv[h] = (v, c); basis.append((v, c)); break
        if not v: deps.append(c)
    return basis, deps, piv

def solve(piv, target):
    c = 0; v = target
    while v:
        h = v.bit_length() - 1
        if h not in piv: return None
        pv, pc = piv[h]; v ^= pv; c ^= pc
    return c

def rank(rows): return len(elim(rows)[0])
def fadd(F, G): return [a ^ b for a, b in zip(F, G)]
def wedge_add(F, v, w):
    F = list(F)
    for a in bits(v): F[a] ^= w
    for a in bits(w): F[a] ^= v
    return F
def monos(F):
    return [(1 << i) | (1 << j) for i in range(len(F)) for j in bits(F[i]) if j > i]
def prod22(F, G, acc):
    mg = monos(G)
    for a in monos(F):
        for b in mg:
            if not a & b: acc ^= {a | b}
    return acc
def prod21(F, v, acc):
    vb = [1 << a for a in bits(v)]
    for m in monos(F):
        for a in vb:
            if not m & a: acc ^= {m | a}
    return acc
def lam2(g, F, n):
    """Lambda^2 g applied to F; g = list of images of the basis vectors."""
    R = [0] * n
    for i in range(len(F)):
        for j in bits(F[i]):
            if j > i: R = wedge_add(R, g[i], g[j])
    return R
def support(F):
    """basis of S(F) as [(a, l)] with a = iota_l F."""
    b, _, _ = elim(F)
    return b
def par(x): return bin(x).count('1') & 1

class Enc:
    def __init__(s): s.d = {}
    def __call__(s, st):
        v = 0
        for m in st:
            if m not in s.d: s.d[m] = len(s.d)
            v |= 1 << s.d[m]
        return v

def total(M, F):
    acc = set()
    for i in range(len(F)):
        for j in range(i + 1, len(F)):
            if M[i][j]: prod22(F[i], F[j], acc)
    return acc

def Jcols(M, F, E):
    cols = []; meta = []
    for j in range(len(E)):
        for a, l in support(E[j]):
            acc = set()
            for i in range(len(F)):
                if M[i][j]: prod21(F[i], a, acc)
            cols.append(acc); meta.append((j, a, l))
    return cols, meta

def lcomb(E, combo):
    l = combo  # combo over rows of E = functional in V^*
    return l

def gauge_reduce(M, G, E, Q, rho):
    moves = 0
    while True:
        F = [fadd(g, e) for g, e in zip(G, E)]
        cols, meta = Jcols(M, F, E)
        enc = Enc(); _, deps, _ = elim([enc(c) for c in cols])
        if not deps: return E, moves, len(cols)
        dep = deps[0]; m = len(E)
        a = [0] * m; l = [0] * m
        for idx in bits(dep):
            j, aj, lj = meta[idx]; a[j] ^= aj; l[j] ^= lj
        j0 = next(j for j in range(m) if a[j])
        y = next(s for s, _ in support(E[j0]) if par(l[j0] & s))
        E2 = [wedge_add(E[j], y, a[j]) for j in range(m)]
        r0 = [rank(e) for e in E]; r1 = [rank(e) for e in E2]
        assert r1[j0] < r0[j0] and all(x <= z for x, z in zip(r1, r0)), "G2/G4 violated"
        assert max(r1) <= rho
        E = E2; moves += 1

def step5(M, G, e, Q, n, D):
    """Algorithm of step 5 section 3 for the coordinate projection onto the first
    D coordinates and a given tuple e. Returns ('accept', E) or a reason."""
    X = (1 << D) - 1; m = len(G)
    GX = [[r & X for r in g[:D]] for g in G]
    FX = [fadd(a, b) for a, b in zip(GX, e)]
    Q40 = {q for q in Q if not q & ~X}
    if total(M, FX) != Q40: return ('fail40', None)
    cols = []; meta = []
    for j in range(m):
        for a, l in support(e[j]):
            acc = set()
            for i in range(m):
                if M[i][j]: prod21(FX[i], a, acc)
            cols.append(acc); meta.append((j, l))
    enc = Enc(); _, deps, piv = elim([enc(c) for c in cols])
    if deps: return ('nonunique', None)
    Qk = {k: set() for k in range(D, n)}
    for q in Q:
        hi = q & ~X
        if hi and hi & (hi - 1) == 0: Qk[hi.bit_length() - 1].add(q & X)
    g = [[1 << i for i in range(D)] for _ in range(m)]
    for k in range(D, n):
        b = set(Qk[k])
        for i in range(m):
            for j in range(m):
                if M[i][j]: prod21(FX[i], G[j][k] & X, b)
        c = solve(piv, enc(b))
        if c is None: return ('nosolution', None)
        for idx in bits(c):
            j, l = meta[idx]
            for i in bits(l): g[j][i] ^= 1 << k
    E = [lam2(g[j], e[j], n) for j in range(m)]
    if total(M, [fadd(a, b) for a, b in zip(G, E)]) != Q: return ('finalfail', None)
    return ('accept', E)

def randform(n, rng):
    F = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.5: F[i] |= 1 << j; F[j] |= 1 << i
    return F

def run(n, t, seed, margin):
    rng = random.Random(seed); rho = 12 * t
    AB = [randform(n, rng) for _ in range(2 * t)]
    m = 2 * t
    Msym = [[0] * m for _ in range(m)]
    for i in range(t): Msym[2 * i][2 * i + 1] = Msym[2 * i + 1][2 * i] = 1
    Q = total(Msym, AB)
    # step 1: contractions and greedy centers (threshold 8t)
    c = {}
    for q in Q:
        bs = list(bits(q))
        for x, y in itertools.combinations(bs, 2):
            u, v = [z for z in bs if z not in (x, y)]
            F = c.setdefault((x, y), [0] * n)
            F[u] ^= 1 << v; F[v] ^= 1 << u
    centers = []
    for p in sorted(itertools.combinations(range(n), 2)):
        cp = c.get(p, [0] * n)
        if all(rank(fadd(cp, g)) > 8 * t for g in centers): centers.append(cp)
    assert len(centers) <= 2 ** (2 * t), "Proposition 1(1) violated"
    # check E_p rank <= 4t on all pairs (setting of step 1)
    worst = 0
    for (x, y), cp in c.items():
        L = [0] * n
        for i in range(t):
            if AB[2 * i][x] >> y & 1: L = fadd(L, AB[2 * i + 1])
            if AB[2 * i + 1][x] >> y & 1: L = fadd(L, AB[2 * i])
        worst = max(worst, rank(fadd(L, cp)))
    assert worst <= 4 * t
    # step 2 (oracle): skeletons from bases of U
    if t == 1:
        A, B = AB; AplusB = fadd(A, B)
        bases = [(A, B), (B, A), (A, AplusB), (AplusB, A), (B, AplusB), (AplusB, B)]
    else:
        bases = [tuple(AB)]
    out = dict(n=n, t=t, seed=seed, centers=len(centers), maxEp=worst, runs=[])
    for u in bases:
        G = []
        for uj in u:
            cand = [g for g in centers if rank(fadd(g, uj)) <= rho]
            if not cand: G = None; break
            G.append(cand[0])
        if G is None: out['runs'].append('no center within 12t'); continue
        E0 = [fadd(g, uj) for g, uj in zip(G, u)]
        assert total(Msym, [fadd(g, e) for g, e in zip(G, E0)]) == Q
        r0 = [rank(e) for e in E0]
        E, moves, dimJ = gauge_reduce(Msym, G, E0, Q, rho)
        assert total(Msym, [fadd(g, e) for g, e in zip(G, E)]) == Q, "G3 violated"
        r1 = [rank(e) for e in E]; assert dimJ == sum(r1)
        D = min(n, sum(r1) + margin); X = (1 << D) - 1
        # goodness of the coordinate projection
        inj = all(rank([a & X for a, _ in support(e)]) == rank(e) for e in E)
        cols, _ = Jcols(Msym, [fadd(g, e) for g, e in zip(G, E)], E)
        enc = Enc()
        inj3 = len(elim([enc({q for q in col if not q & ~X}) for col in cols])[0]) == len(cols)
        good = inj and inj3
        e = [[r & X for r in ej[:D]] for ej in E]
        res, Eout = step5(Msym, G, e, Q, n, D)
        same = (Eout == E) if Eout is not None else None
        # control 1: unreduced solution, if J was not injective
        ctl_unred = None
        if moves:
            ctl_unred = step5(Msym, G, [[r & X for r in ej[:D]] for ej in E0], Q, n, D)[0]
        # control 2: perturbed tuples
        ctl = {}
        for _ in range(20):
            e2 = [list(x) for x in e]
            j = rng.randrange(m); v = rng.randrange(1, 1 << D); w = rng.randrange(1, 1 << D)
            if v == w: continue
            e2[j] = wedge_add(e2[j], v, w)
            r = step5(Msym, G, e2, Q, n, D)[0]; ctl[r] = ctl.get(r, 0) + 1
        out['runs'].append(dict(rank0=r0, moves=moves, rank=r1, D=D, good=good, result=res,
                                rebuilt_equals_E=same, unreduced=ctl_unred, perturbed=ctl))
    return out

def gauge_unit(trials=400, n=7, seed=5):
    """Exercise the gauge move of G4 on small random legal solutions (generic
    large instances never need it): invariants are asserted inside gauge_reduce."""
    rng = random.Random(seed); M = [[0, 1], [1, 0]]; moved = 0; tot = 0; drop = 0
    for _ in range(trials):
        G = [[0] * n, [0] * n]
        if rng.random() < 0.5: G = [randform(n, rng), randform(n, rng)]
        E = []
        for j in range(2):
            F = [0] * n
            for _ in range(rng.randrange(1, 3)):
                F = wedge_add(F, rng.randrange(1, 1 << n), rng.randrange(1, 1 << n))
            E.append(F)
        Q = total(M, [fadd(g, e) for g, e in zip(G, E)])
        r0 = sum(rank(e) for e in E)
        E2, moves, dimJ = gauge_reduce(M, G, E, Q, 4)
        assert total(M, [fadd(g, e) for g, e in zip(G, E2)]) == Q
        assert dimJ == sum(rank(e) for e in E2)
        tot += 1; moved += moves > 0; drop += r0 - sum(rank(e) for e in E2)
    print('gauge unit test: %d random legal solutions (n=%d), %d needed moves, total rank drop %d; '
          'equation preserved, ranks never increased, J injective at the end' % (tot, n, moved, drop))

if __name__ == '__main__':
    t0 = time.time()
    gauge_unit()
    cfg = [(32, 1, s, 6) for s in range(4)] + [(32, 1, 10, 0), (32, 1, 11, 2)]
    if len(sys.argv) > 1 and sys.argv[1] == 't2': cfg = [(60, 2, 0, 6)]
    for n, t, s, mg in cfg:
        o = run(n, t, s, mg)
        print('n=%d t=%d seed=%d margin=%d: centers=%d (bound %d), max rank E_p=%d (bound %d)'
              % (n, t, s, mg, o['centers'], 4 ** t, o['maxEp'], 4 * t))
        for r in o['runs']: print('   ', r)
        sys.stdout.flush()
    print('time %.1f s' % (time.time() - t0))

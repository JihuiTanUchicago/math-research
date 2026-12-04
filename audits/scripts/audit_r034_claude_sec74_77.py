#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 74 to 77
(lemma of section 74, support lemma of section 75, R065).  Independent of
r431.py, r432.py.  Python 3 standard library only.

usage: audit_r034_claude_sec74_77.py R p lam [nsamp seed]   R065 and the lemmas of 75, 77
       audit_r034_claude_sec74_77.py E p lam nsamp [seed]   lemma of section 74 (eps = 1)

Conventions (as in audit_r034_claude_sec69_73.py): variables G*p + i, groups
0, 1, 2 = y, z, w, shift g with steps (1, 1, lam); classes = g-orbits of
3-sets; generators Tr(tQ) = sum of [t m], m in Q, t not in m, for Q = P, P';
rows = classes [y_0 z_a w_a].  'yzw-span of a set of generators' = the
vectors of their span that are supported on classes with one variable in
each group (computed by elimination with the other classes as pivots).

Test R.  P' = s(x + y), P = sigma (x + y), sigma = sum_{c in C} g^c s,
C a set of nonzero shifts.  For every assignment of groups, position of
x, y and C (all C if p <= 7, else nsamp random C per size) it checks:
  (a) |C| = 1: Y-group and X-group yzw-spans have dimension 3;
  (b) 2 <= |C| <= p - 2: Y-group yzw-span = X-group yzw-span = <K_0, E>,
      K_0 = [s x y], E = sum_c [s_c x y]; S-group has no yzw class; the
      yzw-span of ALL generators is <K_0, E>; rows covered <= 1 and the
      only possible row is K_0;
  (c) |C| = p - 1 (not covered by R065): reports the dimension and rows;
  (d) section 75: in every element of a basis of the Y-group combinations
      with vanishing non-yzw part, the set T of t with E_t present lies in
      y_0 + intersection_c (c - C_0)  (indices in Y-steps).
Test E.  Random normal forms with eps = 1: the Y-group yzw-span modulo
K_0 has dimension <= 1 (same for X), and it is <K_0, E_y + sum E'_l>.
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True

def setup(p, lam):
    sh = (1, 1, lam % p)
    var = lambda G, i: G * p + i % p
    def act(v, j): G = v // p; return G * p + (v % p + j * sh[G]) % p
    cid = {}; isyzw = {}
    def canon(vs):
        best = min(tuple(sorted(act(v, j) for v in vs)) for j in range(p))
        if best not in cid:
            cid[best] = len(cid); isyzw[cid[best]] = (len({v // p for v in best}) == 3)
        return cid[best]
    return sh, var, act, canon, isyzw

def mk(u, v): return (u, v) if u < v else (v, u)

def gen(canon, t, Q):
    v = set()
    for m in Q:
        if t not in m: v ^= {canon(m + (t,))}
    return v

def yzw_span(gens, isyzw):
    """gens: list of (label, set).  Returns list of (combination labels, yzw vector)
    spanning the yzw-vectors of the span, as a reduced basis."""
    piv = {}; rest = []
    for lab, v in gens:
        v = set(v); c = {lab}
        while True:
            non = [h for h in v if not isyzw[h]]
            if not non: break
            h = min(non)
            if h in piv: v ^= piv[h][0]; c ^= piv[h][1]
            else: piv[h] = (v, c); v = None; break
        if v is not None and v: rest.append((c, v))
    # reduce rest to a basis
    basis = {}; out = []
    for c, v in rest:
        v = set(v); c = set(c)
        while v:
            h = min(v)
            if h in basis: v ^= basis[h][0]; c ^= basis[h][1]
            else: basis[h] = (v, c); out.append((c, v)); break
    return out, basis

def inspan(v, basis):
    v = set(v)
    while v:
        h = min(v)
        if h in basis: v ^= basis[h][0]
        else: return False
    return True

def testR(p, lam, nsamp, seed):
    sh, var, act, canon, isyzw = setup(p, lam); rnd = random.Random(seed)
    stat = Counter(); nconf = 0
    rows = None
    for GS, GX, GY in itertools.permutations(range(3)):
        s = var(GS, 0)
        rowcls = None
        for i in range(p):
            for j in range(p):
                x, y = var(GX, i), var(GY, j)
                Pp = (mk(s, x), mk(s, y))
                K0 = {canon((s, x, y))}
                for k in range(1, p):
                    if p <= 7: Cs = list(itertools.combinations(range(1, p), k))
                    else: Cs = [tuple(rnd.sample(range(1, p), k)) for _ in range(nsamp)]
                    for C in Cs:
                        sc = {c: act(s, c) for c in C}
                        P = tuple(mk(sc[c], x) for c in C) + tuple(mk(sc[c], y) for c in C)
                        E = set()
                        for c in C: E ^= {canon((sc[c], x, y))}
                        G = {}
                        for H in (GS, GX, GY):
                            G[H] = []
                            for t in range(H * p, H * p + p):
                                for nm, Q in (('E', P), ("E'", Pp)):
                                    v = gen(canon, t, Q)
                                    if v: G[H].append(((nm, t), v))
                        bY, basY = yzw_span(G[GY], isyzw); bX, basX = yzw_span(G[GX], isyzw)
                        bS, _ = yzw_span(G[GS], isyzw)
                        bA, basA = yzw_span(G[GS] + G[GX] + G[GY], isyzw)
                        rowsc = [a for a in range(p) if inspan({canon((var(0, 0), var(1, a), var(2, a)))}, basA)]
                        nconf += 1
                        assert not bS and not any(isyzw[h] for _, v in G[GS] for h in v)
                        if k == 1:
                            assert len(bY) == 3 and len(bX) == 3, (len(bY), len(bX))
                            stat[('|C|=1', 'dim all', len(bA), 'rows', len(rowsc))] += 1
                        elif k <= p - 2:
                            for b, bas in ((bY, basY), (bX, basX), (bA, basA)):
                                assert len(b) == 2 and inspan(K0, bas) and inspan(E, bas), (C, len(b))
                            assert len(rowsc) <= 1
                            if rowsc: assert {canon((var(0, 0), var(1, rowsc[0]), var(2, rowsc[0])))} == K0
                            stat[('2<=|C|<=p-2', 'rows', len(rowsc))] += 1
                        else:
                            stat[('|C|=p-1', 'dimY', len(bY), 'dim all', len(bA), 'rows', len(rowsc))] += 1
                        # (d) section 75: Y-indices in Y-steps: index of var v in Y is (v % p) / sh[GY]; shift c moves by c
                        inv = pow(sh[GY], p - 2, p); y0 = (y % p) * inv % p
                        C0 = set(C) | {0}
                        allowed = None
                        for c in C:
                            A = {(c - d) % p for d in C0}
                            allowed = A if allowed is None else allowed & A
                        allowed = {(y0 + a) % p for a in allowed}
                        for comb, v in bY:
                            T = {(t % p) * inv % p for nm, t in comb if nm == 'E'}
                            assert T <= allowed, (C, T, allowed)
                            assert len(T) <= len(C) + 1
    print('R: p %d lambda %d: %d configurations (all group assignments, all positions of x, y); all assertions hold' % (p, lam, nconf))
    for kk, v in sorted(stat.items(), key=str): print('     ', kk, v)

def testE(p, lam, n, seed):
    sh, var, act, canon, isyzw = setup(p, lam); rnd = random.Random(seed)
    H = Counter()
    for _ in range(n):
        GS, GX, GY = rnd.sample(range(3), 3)
        s, x, y = var(GS, 0), var(GX, rnd.randrange(p)), var(GY, rnd.randrange(p))
        Pp = (mk(s, x), mk(s, y)); K0 = {canon((s, x, y))}
        P = set()
        for k in rnd.sample(range(1, p), rnd.randint(0, 3)): P ^= {mk(var(GS, k), x), mk(var(GS, k), y)}
        L = rnd.sample([var(G, k) for G in (GX, GY) for k in range(p)], rnd.randint(0, 4))
        if rnd.random() < .3 and y not in L: L.append(y)
        if rnd.random() < .3 and x not in L: L.append(x)
        for l in L: P ^= {mk(s, l)}
        P ^= {mk(x, y)}; P = tuple(P)
        for H_, z in ((GY, y), (GX, x)):
            G = []
            for t in range(H_ * p, H_ * p + p):
                for nm, Q in (('E', P), ("E'", Pp)):
                    v = gen(canon, t, Q)
                    if v: G.append(((nm, t), v))
            b, bas = yzw_span(G, isyzw)
            assert inspan(K0, bas) and len(b) <= 2, len(b)
            pred = gen(canon, z, P)
            for l in L:
                if l // p == H_ and l != z: pred ^= gen(canon, l, Pp)
            assert all(isyzw[h] for h in pred) and inspan(pred, bas)
            # dimension is exactly that of <K0, pred>
            d = 1 + (1 if pred and pred != K0 else 0)
            assert len(b) == d, (len(b), d)
            H[len(b)] += 1
    print('E: p %d lambda %d: %d random normal forms with eps = 1: Y- and X-group yzw-spans equal <K_0, E_z + sum E\'_l>; dimensions %s' % (p, lam, n, dict(H)))

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'R': testR(p, lam, int(sys.argv[4]) if len(sys.argv) > 4 else 2, int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    if T == 'E': testE(p, lam, int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 1)

#!/usr/bin/env python3
"""Auditor script, pass 2 of sections 81, 82 of
proofs/R034_GENERALIZATION_CLAUDE_01.md (run 292).  The Lemma of section 82
as an exact statement about the full solution space, and the fully coupled
case that the Lemma leaves open.  Uses only the class Model of
audit_r034_claude_sec69_73_pass2.py; no code shared with the pass 1 script
audit_r034_claude_sec81_82.py.

Setting: P' = s(x+y), P = sigma(x+y) + s L (eps = 0), sigma = sum_{c in C} g^c s,
s, x, y in three groups S, X, Y.  For t in Y: a_t = Tr(t P'), b_t = Tr(t P).
K = {(alpha, beta): the non-yzw part of sum alpha_t a_t + beta_t b_t is 0}.
supp = {t : beta_t = 1 for some element of K}  (exact, from a basis of K).

usage:
  ... S p lam [n]   all group assignments, all y_0, all C, all L_Y (y allowed in
                    L), or n random (C, L_Y) per assignment.  Asserts
                    supp inside the set of section 82 for EVERY uncoupled c;
                    records sharpness, and the support in the fully coupled case
                    together with the auditor's bound (see the audit file).
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True
from audit_r034_claude_sec69_73_pass2 import Model

mk = lambda u, v: (u, v) if u < v else (v, u)

def kernel_beta_support(M, P, Pp, Y, nonyzw):
    """Y-group generators; returns (dim K, set of t with beta_t != 0 somewhere in K,
    dim of the beta-projection of K)"""
    p = M.p
    vecs = []
    for i, t in enumerate(Y):
        a = 0; b = 0
        for m in Pp: a ^= M.G[m][t]
        for m in P: b ^= M.G[m][t]
        vecs.append((a & nonyzw, 1 << i))            # alpha_t tag
        vecs.append((b & nonyzw, 1 << (p + i)))      # beta_t tag
    basis = {}; ker = []
    for v, tag in vecs:
        while v:
            h = v.bit_length() - 1
            w = basis.get(h)
            if w is None: basis[h] = (v, tag); break
            v ^= w[0]; tag ^= w[1]
        else:
            ker.append(tag)
    sup = 0
    for k in ker: sup |= k >> p
    bb = {}
    for k in ker:
        v = k >> p
        while v:
            h = v.bit_length() - 1
            if h not in bb: bb[h] = v; break
            v ^= bb[h]
    v = (1 << p) - 1                                # is beta = all ones in the beta-projection?
    while v:
        h = v.bit_length() - 1
        if h not in bb: break
        v ^= bb[h]
    return len(ker), {i for i in range(p) if sup >> i & 1}, len(bb), v == 0

def testS(p, lam, nsamp=None, seed=1):
    M = Model(p, lam); rnd = random.Random(seed)
    keys = sorted(M.c3.items(), key=lambda kv: kv[1])
    nonyzw = 0
    for key, i in keys:
        if len({v // p for v in key}) < 3: nonyzw |= 1 << i
    H = Counter(); n = 0; worst = {}
    allC = [C for k in range(1, p) for C in itertools.combinations(range(1, p), k)]
    allL = [L for k in range(0, (p if not nsamp else 4) + 1) for L in itertools.combinations(range(p), k)]
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p; x = GX * p
        shY = M.sh[GY]; shS = M.sh[GS]
        Y = [GY * p + i for i in range(p)]
        for y0 in range(p):
            y = GY * p + y0; Pp = (mk(s, x), mk(s, y))
            if nsamp:
                todo = [(rnd.choice(allC), rnd.choice(allL)) for _ in range(nsamp // 2)]
                for _ in range(nsamp - nsamp // 2):          # forced coupling: L_Y contains y_0 - C
                    C = tuple(sorted(rnd.sample(range(1, p), rnd.randint(1, 3))))
                    L = {(y0 - c * shY) % p for c in C} | set(rnd.sample(range(p), rnd.randint(0, 2)))
                    todo.append((C, tuple(sorted(L))))
            else: todo = itertools.product(allC, allL)
            for C, LY in todo:
                # sigma = sum g^c s; in Y-steps the shift c is c * shY
                CY = {c * shY % p for c in C}
                sc = [M.act(s, c) for c in C]
                P = [mk(u, x) for u in sc] + [mk(u, y) for u in sc] + [mk(s, GY * p + l) for l in LY]
                # L_X has no Y^2 S class; add a random part to check it is irrelevant
                LX = [GX * p + l for l in range(1, p) if rnd.random() < 0.3]
                P2 = P + [mk(s, l) for l in LX]
                dimK, sup, dimb, ones = kernel_beta_support(M, P, Pp, Y, nonyzw)
                assert (dimK, sup, dimb, ones) == kernel_beta_support(M, P2, Pp, Y, nonyzw)
                LYs = set(LY); n += 1
                unc = [c for c in CY if (y0 - c) % p not in LYs]
                C0 = CY | {0}
                def set82(c):
                    T = {y0, (y0 + c) % p} | {(l + c) % p for l in LYs}
                    T |= {(y0 + d) % p for d in range(1, p) if (c - d) % p in CY}
                    return T
                if unc:
                    # all-ones criterion (auditor proposition): L_Y minus y is y_0 - C or its complement
                    comp = set(range(p)) - {y0} - {(y0 - c) % p for c in CY}
                    assert ones == ((LYs - {y0}) in ({(y0 - c) % p for c in CY}, comp)), ('all-ones criterion', C, LY)
                    if ones: H[('some c uncoupled', 'L_Y minus y = complement of g^{-C} y: beta = all ones is a solution')] += 1
                    I = set(range(p))
                    for c in unc:
                        T = set82(c)
                        assert sup <= T, ('Lemma 82 violated', GS, GX, GY, y0, C, LY, c, sup, T)
                        I &= T
                    H[('some c uncoupled', 'supp = intersection of the sets' if sup == I else 'supp strictly smaller')] += 1
                else:
                    # fully coupled: y0 - C inside L_Y
                    exact = (LYs - {y0}) == {(y0 - c) % p for c in CY}
                    if exact: assert ones and len(sup) == p, ('exact case: all-ones solution expected', C, LY)
                    else: assert not ones
                    H[('fully coupled', 'L_Y minus y = g^{-C} y: beta = all ones is a solution, supp = Y' if exact else
                       'L_Y larger: no all-ones solution, |supp| %s' % ('<= |C| + |L_Y| + 1' if len(sup) <= len(C) + len(LYs) + 1 else 'larger than |C| + |L_Y| + 1'))] += 1
                    if exact: continue
                    key = (len(C), len(LYs))
                    if len(sup) > worst.get(key, (-1,))[0]: worst[key] = (len(sup), dimb, C, LY, y0, (GS, GX, GY))
    print('S: p %d lambda %d: %d configurations%s' % (p, lam, n, ' (sampled)' if nsamp else ' (all C, all L_Y, all y_0, all group assignments)'))
    for kk, v in sorted(H.items()): print('     ', kk, v)
    print('   fully coupled, L_Y larger than g^{-C} y, largest beta-support by (|C|, |L_Y|): (|supp|, dim of beta-space, C, L_Y, y0, groups)')
    for kk in sorted(worst):
        if worst[kk][0] > kk[0] + kk[1] + 1 or kk[0] <= 1: print('     ', kk, worst[kk])

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'S': testS(p, lam, int(sys.argv[4]) if len(sys.argv) > 4 else None)

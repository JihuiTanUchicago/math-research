#!/usr/bin/env python3
"""Auditor script, pass 2 of sections 74 to 80 of
proofs/R034_GENERALIZATION_CLAUDE_01.md (run 291): R065 and R066 as exact
statements.  Uses only the class Model of audit_r034_claude_sec69_73_pass2.py
(orbit classes and generators as integer bit vectors); no code shared with the
pass 1 scripts audit_r034_claude_sec74_77.py, audit_r034_claude_sec78_80.py.

usage:
  ... G p lam [n]   R065: P' = s(x+y), P = sigma(x+y), sigma = sum of g^c s, c in C.
                    All group assignments, all positions of x, y, all C (or n random
                    C per size).  Asserts for 2 <= |C| <= p-2: (span of all generators)
                    cap (yzw classes) = <K_0, E_y0>, rows inside {K_0}.
  ... H p lam k     R066: P = s L + eps x y, all L with |L| <= k (x, y allowed in L).
                    Asserts rows <= 2; for eps = 0, x, y not in L, both parts of L
                    nonempty: yzw-span = <K_0, Y_1, Y_2>.
The yzw-span is computed exactly: Gaussian elimination with the non-yzw classes
as leading bits; the reduced vectors without non-yzw bit are a basis of the
intersection.
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True
from audit_r034_claude_sec69_73_pass2 import Model

def prep(M):
    p = M.p; n = len(M.c3)
    yzw = [len({v // p for v in key}) == 3 for key, _ in sorted(M.c3.items(), key=lambda kv: kv[1])]
    order = [i for i in range(n) if yzw[i]] + [i for i in range(n) if not yzw[i]]
    new = [0] * n
    for pos, i in enumerate(order): new[i] = pos
    ny = sum(yzw)
    def remap(v):
        r = 0
        while v:
            b = v & -v; r |= 1 << new[b.bit_length() - 1]; v ^= b
        return r
    M.H = {m: [remap(v) for v in M.G[m]] for m in M.monos}
    M.ny = ny; M.mask = (1 << ny) - 1
    M.bit3 = lambda vs: 1 << new[M.cls(M.c3, tuple(vs))]
    M.rows = [M.bit3((0, p + a, 2 * p + a)) for a in range(p)]
    assert len(M.c3) == n

def yzw_span(M, P, Pp):
    """reduced basis (dict leading bit -> vector) of span(generators) cap yzw-space"""
    basis = {}
    for Q in (P, Pp):
        for t in range(3 * M.p):
            v = 0
            for m in Q: v ^= M.H[m][t]
            while v:
                h = v.bit_length() - 1
                w = basis.get(h)
                if w is None: basis[h] = v; break
                v ^= w
    return {h: v for h, v in basis.items() if h < M.ny}

def inspan(B, v):
    while v:
        w = B.get(v.bit_length() - 1)
        if w is None: return False
        v ^= w
    return True

mk = lambda u, v: (u, v) if u < v else (v, u)

def testG(p, lam, nsamp=None, seed=1):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        for i in range(p):
            for j in range(p):
                x, y = GX * p + i, GY * p + j
                Pp = (mk(s, x), mk(s, y)); K0 = M.bit3((s, x, y))
                for k in range(1, p):
                    Cs = list(itertools.combinations(range(1, p), k))
                    if nsamp and len(Cs) > nsamp: Cs = rnd.sample(Cs, nsamp)
                    for C in Cs:
                        sc = [M.act(s, c) for c in C]
                        P = [mk(u, x) for u in sc] + [mk(u, y) for u in sc]
                        B = yzw_span(M, P, Pp)
                        r = [a for a in range(p) if inspan(B, M.rows[a])]
                        E = 0
                        for u in sc: E ^= M.bit3((u, x, y))
                        n += 1
                        if 2 <= k <= p - 2:
                            assert len(B) == 2 and inspan(B, K0) and inspan(B, E), ('R065 span', GS, GX, GY, i, j, C)
                            assert all(M.rows[a] == K0 for a in r) and len(r) <= 1, ('R065 rows', C)
                            H[('2<=|C|<=p-2', 'rows', len(r))] += 1
                        else:
                            assert inspan(B, K0) and inspan(B, E)
                            H[('|C|=%s' % ('1' if k == 1 else 'p-1'), 'dim', len(B), 'rows', len(r))] += 1
    print('G: p %d lambda %d: %d configurations; R065 holds as an equality of spaces in all with 2 <= |C| <= p-2' % (p, lam, n))
    for kk, v in sorted(H.items()): print('     ', kk, v)

def testH(p, lam, k):
    M = Model(p, lam); prep(M)
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        XY = [GX * p + a for a in range(p)] + [GY * p + a for a in range(p)]
        for i in range(p):
            for j in range(p):
                x, y = GX * p + i, GY * p + j
                Pp = (mk(s, x), mk(s, y)); K0 = M.bit3((s, x, y))
                for kk in range(0, k + 1):
                    for L in itertools.combinations(XY, kk):
                        LX = [l for l in L if l // p == GX]; LY = [l for l in L if l // p == GY]
                        for eps in (0, 1):
                            P = [mk(s, l) for l in L] + ([mk(x, y)] if eps else [])
                            if not P: continue
                            B = yzw_span(M, P, Pp)
                            r = sum(inspan(B, rb) for rb in M.rows)
                            assert r <= 2, ('R066', GS, GX, GY, i, j, L, eps)
                            n += 1
                            clean = x not in L and y not in L
                            if eps == 0 and clean and LX and LY:
                                Y1 = 0; Y2 = 0
                                for l in LY: Y1 ^= M.bit3((x, s, l))
                                for l in LX: Y1 ^= M.bit3((y, s, l))
                                for l in LX:
                                    for l2 in LY: Y2 ^= M.bit3((s, l, l2))
                                assert len(B) == 3 and inspan(B, K0) and inspan(B, Y1) and inspan(B, Y2), ('span K0 Y1 Y2', L)
                                assert r <= (2 if len(L) == 2 else 1)
                            H[(eps, 'x, y not in L' if clean else 'x or y in L', r)] += 1
    print('H: p %d lambda %d: %d configurations with |L| <= %d; rows <= 2 in all; span = <K0, Y1, Y2> whenever eps = 0, x, y not in L, both parts nonempty' % (p, lam, n, k))
    for kk, v in sorted(H.items()): print('     ', kk, v)

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if T == 'G': testG(p, lam, int(sys.argv[4]) if len(sys.argv) > 4 else None)
    if T == 'H': testH(p, lam, int(sys.argv[4]))

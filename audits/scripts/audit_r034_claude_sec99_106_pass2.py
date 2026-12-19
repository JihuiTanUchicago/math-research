#!/usr/bin/env python3
"""Auditor script, pass 2 of sections 99 to 106 (R068, R069, R070, R071) of
proofs/R034_GENERALIZATION_CLAUDE_01.md (run 293).  No code shared with the
pass 1 script audit_r034_claude_sec99_106.py.  Uses the class Model of
audit_r034_claude_sec69_73_pass2.py, prep / yzw_span / mk of
audit_r034_claude_sec74_80_pass2.py and units / line_point of
audit_r034_claude_sec98_pass2.py.  Standard library only.

P' = s(x+y), P = sigma(x+y) + s L + eps x y, sigma = g^d s, d != 0.

usage:
  ... U2 p lam [n]   R071 with the hypotheses of the run 31 notes as ONE exact
        statement on the joint yzw-span (no separation by group): every
        2-subset L of X u Y (x, y allowed), both eps, all x, y, d, all six
        group assignments (or n random configurations per assignment).
        Predicted unit set:
          x, y not in L:   K_0, and
             eps = 0, L = {g^-d x, g^-2d x}:  [s, g^-2d x, g^-d y]
             eps = 0, L = {g^-d y, g^-2d y}:  [s, g^-d x, g^-2d y]
             eps = 1, L = {g^d x, g^d y}:     [g^d s, x, y]
             eps = 1, L = {g^-d/2 x, g^-d/2 y}: [g^d/2 s, x, y]
          L = {x, y}:      K_0 and [sigma x y]
          exactly one of x, y in L:  K_0
        Predicted dimension (auditor, from the spans written in section 106),
        eps = 0, L = {l, m}, l in X - x, m in Y - y:
          2 + [l special] + [m special] - [same kind] - [both chains]
        where special = g^d a, g^-2d a or g^-d a (chain) of the own a.
        Rows: two unit rows only in the two eps = 0 families and there exactly
        when the displaced point is on the diagonal of the line map.
  ... K8 p lam [n]   R068 (run 31 form: L_X - x in place of L_X) as an exact
        statement on the kernel of the X-group equations (eps = 0): all L_X
        with |L_X| <= 3 (x allowed), L_Y random of size 0 to 2; the support of
        gamma off x is inside T*.  Also the two exceptional cases.
  ... K0 p lam [n]   R070 (a), (b) on the exact kernel of the S-group
        equations (eps = 1): all K_X, K_Y of size <= 3 (<= 2 for p > 7; n
        random positions of x, y per case; default 2).  Also the auditor
        sharpening (b'): in the uncoupled case a support point u outside
        {0, d} needs -u and u-d in K_X cap K_Y.
"""
import sys, itertools, random
from collections import Counter
sys.dont_write_bytecode = True
from audit_r034_claude_sec69_73_pass2 import Model
from audit_r034_claude_sec74_80_pass2 import prep, yzw_span, mk
from audit_r034_claude_sec98_pass2 import units, line_point

def testU2(p, lam, nsamp=None, seed=1):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    rowset = set(M.rows); half = (p + 1) // 2
    H = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        XY = [GX * p + a for a in range(p)] + [GY * p + a for a in range(p)]
        pairs = list(itertools.combinations(XY, 2))
        conf = [(i, j, d, L, eps) for i in range(p) for j in range(p) for d in range(1, p) for L in pairs for eps in (0, 1)]
        if nsamp:
            conf = rnd.sample(conf, nsamp)
            # planted members of the four families, so that sampling cannot miss them
            for _ in range(max(4, nsamp // 50)):
                i, j, d = rnd.randrange(p), rnd.randrange(p), rnd.randrange(1, p)
                x, y = GX * p + i, GY * p + j
                fam = rnd.randrange(4)
                if fam == 0: L, eps = (M.act(x, -d), M.act(x, -2 * d)), 0
                if fam == 1: L, eps = (M.act(y, -d), M.act(y, -2 * d)), 0
                if fam == 2: L, eps = (M.act(x, d), M.act(y, d)), 1
                if fam == 3: L, eps = (M.act(x, -d * half), M.act(y, -d * half)), 1
                conf.append((i, j, d, tuple(sorted(L)), eps))
        for i, j, d, L, eps in conf:
            x, y = GX * p + i, GY * p + j
            sg = M.act(s, d)
            Pp = (mk(s, x), mk(s, y))
            P = [mk(sg, x), mk(sg, y)] + [mk(s, l) for l in L] + ([mk(x, y)] if eps else [])
            B = yzw_span(M, P, Pp)
            got = units(B)
            K0 = M.bit3((s, x, y)); pred = {K0}; dim = None; fam2 = None
            LS = set(L)
            if LS == {x, y}:
                kind = 'L = {x,y}'; pred.add(M.bit3((sg, x, y)))
            elif x in LS or y in LS:
                kind = 'one of x, y in L'
            else:
                kind = 'x, y not in L'
                if not eps:
                    if LS == {M.act(x, -d), M.act(x, -2 * d)}:
                        pred.add(M.bit3((s, M.act(x, -2 * d), M.act(y, -d)))); fam2 = (x, y); kind = 'family eps 0'
                    if LS == {M.act(y, -d), M.act(y, -2 * d)}:
                        pred.add(M.bit3((s, M.act(x, -d), M.act(y, -2 * d)))); fam2 = (y, x); kind = 'family eps 0'
                    lx = [l for l in L if l // p == GX]; ly = [l for l in L if l // p == GY]
                    if len(lx) == 1:
                        def sp(l, a):
                            for tag, k in (('+1', d), ('-2', -2 * d), ('chain', -d)):
                                if l == M.act(a, k): return tag
                            return None
                        a, b = sp(lx[0], x), sp(ly[0], y)
                        dim = 2 + (a is not None) + (b is not None) - (a is not None and a == b) - (a == 'chain' and b == 'chain')
                        kind = '(1,1) types %s/%s' % tuple(sorted((str(a), str(b))))
                else:
                    if LS == {M.act(x, d), M.act(y, d)}:
                        pred.add(M.bit3((sg, x, y))); kind = 'family eps 1, k = d'
                    if LS == {M.act(x, -d * half), M.act(y, -d * half)}:
                        pred.add(M.bit3((M.act(s, d * half), x, y))); kind = 'family eps 1, k = -d/2'
            assert got == pred, ('units', (GS, GX, GY), i, j, d, L, eps, kind)
            if dim is not None: assert len(B) == dim, ('dimension', (GS, GX, GY), i, j, d, L, eps, kind, len(B), dim)
            r = len(got & rowset)
            if r == 2: assert fam2 is not None, ('two rows outside the eps = 0 families', kind)
            if fam2 is not None and K0 in rowset:
                a, b = fam2
                q = line_point(M, (s, M.act(a, -2 * d), M.act(b, -d)))
                assert (q[0] == q[1]) == (r == 2)
            n += 1
            H[(kind, 'eps %d' % eps, 'units %d' % len(got), 'dim %d' % len(B), 'rows %d' % r)] += 1
    tot2 = sum(v for k, v in H.items() if k[-1] == 'rows 2')
    two = sum(v for k, v in H.items() if k[2] == 'units 2' and k[0].startswith('family'))
    print('U2: p %d lambda %d: %d configurations%s; unit set (and dimension where predicted) as predicted in all; two units in the four families: %d; configurations with 2 rows: %d'
          % (p, lam, n, ' (sampled + planted)' if nsamp else '', two, tot2))
    for kk, v in sorted(H.items()): print('     ', kk, v)

def group_kernel(M, P, Pp, ts):
    """kernel of (gamma, alpha) -> non-yzw part of sum gamma_t t.P + alpha_t t.P',
    t in ts.  Returns list of (gamma mask, alpha mask) over positions in ts."""
    ny = M.ny; basis = {}; ker = []
    nt = len(ts)
    for which, Q in ((0, P), (1, Pp)):
        for pos, t in enumerate(ts):
            v = 0
            for m in Q: v ^= M.H[m][t]
            hi = v >> ny; tag = 1 << (pos + which * nt)
            while hi:
                h = hi.bit_length() - 1
                w = basis.get(h)
                if w is None: basis[h] = (hi, tag); break
                hi ^= w[0]; tag ^= w[1]
            else:
                ker.append((tag & ((1 << nt) - 1), tag >> nt))
    return ker

def testK8(p, lam, nsamp=None, seed=2):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    H = Counter(); D = Counter(); n = 0
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        X = [GX * p + a for a in range(p)]; Y = [GY * p + a for a in range(p)]
        cases = [(i, d, LX) for i in range(p) for d in range(1, p) for k in range(0, 4) for LX in itertools.combinations(X, k)]
        sampled = bool(nsamp) and nsamp < len(cases)
        if sampled: cases = rnd.sample(cases, nsamp)
        for i, d, LX in cases:
            x = GX * p + i; y = GY * p + rnd.randrange(p)
            LY = rnd.sample(Y, rnd.randrange(3))
            sg = M.act(s, d)
            Pp = (mk(s, x), mk(s, y))
            P = [mk(sg, x), mk(sg, y)] + [mk(s, l) for l in list(LX) + LY]
            ker = group_kernel(M, P, Pp, X)
            supp = 0
            for g, a in ker: supp |= g
            S = {X[k] for k in range(p) if supp >> k & 1} - {x}
            L0 = set(LX) - {x}
            # end of section 101: the X-group solution space has dimension <= |L_X| + 3
            assert len(ker) <= len(L0) + 3, ('dimension', i, d, LX, len(ker))
            D[len(L0)] = max(D[len(L0)], len(ker))
            xm, xp = M.act(x, -d), M.act(x, d)
            if len(L0) >= 2 or (len(L0) == 1 and L0 != {xm}):
                T = ({xm} | L0) & ({xp} | {M.act(l, d) for l in L0})
                assert S <= T, ('R068', (GS, GX, GY), i, d, LX)
                H[('|L_X - x| = %d' % len(L0), 'x in L_X' if x in LX else 'x not in L_X', 'supp = T*' if S == T else 'supp smaller than T*')] += 1
            elif not L0:
                assert S == {xp}, ('empty', i, d, LX)
                H[('L_X - x empty: support off x is {x+e}', 'x in L_X' if x in LX else 'x not in L_X')] += 1
            else:
                # chain: the gamma off x are the multiples of the constant vector
                assert S == set(X) - {x}
                full = sum(1 << k for k in range(p) if X[k] != x); xb = 1 << X.index(x)
                assert all((g & ~xb) in (0, full) for g, a in ker)
                H[('L_X - x = {x-e}: constant chain', 'x in L_X' if x in LX else 'x not in L_X')] += 1
            n += 1
    print('K8: p %d lambda %d: %d kernels%s, R068 (run 31 form) and the two exceptional cases hold in all' % (p, lam, n, ' (sampled)' if sampled else ''))
    print('      largest dimension of the X-group solution space by |L_X - x|:', dict(sorted(D.items())), '(bound |L_X - x| + 3)')
    for kk, v in sorted(H.items()): print('     ', kk, v)

def testK0(p, lam, npos=2, seed=3):
    M = Model(p, lam); prep(M); rnd = random.Random(seed)
    H = Counter(); n = 0
    Ks = [K for k in range(0, 4) for K in itertools.combinations(range(1, p), k)]
    if p > 7: Ks = [K for K in Ks if len(K) <= 2]
    for GS, GX, GY in itertools.permutations(range(3)):
        s = GS * p
        S = [M.act(s, j) for j in range(p)]           # position j <-> g^j s
        for d in range(1, p):
            for KX in Ks:
                for KY in Ks:
                    if not KX and not KY: continue
                    for _ in range(npos):
                        x, y = GX * p + rnd.randrange(p), GY * p + rnd.randrange(p)
                        sg = M.act(s, d)
                        Pp = (mk(s, x), mk(s, y))
                        P = [mk(sg, x), mk(sg, y), mk(x, y)] + [mk(s, M.act(x, k)) for k in KX] + [mk(s, M.act(y, k)) for k in KY]
                        ker = group_kernel(M, P, Pp, S)
                        supp = 0
                        for g, a in ker: supp |= g
                        sup = {j for j in range(p) if supp >> j & 1}
                        for k in set(KX) ^ set(KY): assert k not in sup, ('R070 (a)', d, KX, KY)
                        if (p - d) not in KX and (p - d) not in KY:
                            bound = {0, d} | {(-k) % p for k in set(KX) & set(KY)}
                            assert sup <= bound, ('R070 (b)', d, KX, KY)
                            # auditor sharpening (b'): u not in {0, d} in the support needs -u AND u-d in K_X cap K_Y
                            KK = set(KX) & set(KY)
                            b2 = {0, d} | {u for u in range(p) if (-u) % p in KK and (u - d) % p in KK}
                            assert sup <= b2, ("R070 (b')", d, KX, KY)
                            H[('uncoupled', '(b) attained' if sup == bound else '(b) not attained', "(b') attained" if sup == b2 else "(b') not attained: missing %s" % ('d' if b2 - sup == {d} else 'other'))] += 1
                        else:
                            H[('coupled', 'support size %d' % len(sup))] += 1
                        n += 1
    print('K0: p %d lambda %d: %d S-group kernels; R070 (a) in all, (b) in all uncoupled' % (p, lam, n))
    for kk, v in sorted(H.items()): print('     ', kk, v)

if __name__ == '__main__':
    T, p, lam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    a = int(sys.argv[4]) if len(sys.argv) > 4 else None
    if T == 'U2': testU2(p, lam, a)
    if T == 'K8': testK8(p, lam, a)
    if T == 'K0': testK0(p, lam, a or 2)

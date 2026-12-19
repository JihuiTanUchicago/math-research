#!/usr/bin/env python3
"""Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 35 to 39 (R051, R052).

Angle (different from pass 1, audit_r034_claude_sec35_39.py):
  A. The block list of section 37 is typed here a second time, directly from the displayed
     list (lines "Hence the pair blocks are ..."), as formal pairs (x-pair, class of the pure
     quadric under g).  It is compared, as a formal sum, with the x-degree-two residual
     computed by the run 282 implementation of sections 10, 11 (module
     audit_r034_claude_sec12_14_pass2: hub_spokes, mechanism), which was typed
     independently of pass 1 and works with classes, not with expansions.
  B. R052 is applied to tiles on which it was never evaluated: N = 32, 44, 59 (r375_l3.txt)
     and the auditor's tiles N = 80, N = 122 of run 282; for every tile at the smallest
     admissible prime p > w and at two larger primes.  Reported: number of distinct quadric
     classes in the residual (= corrections after grouping), the R052 count
     (1 + 2 mZ + 3 mS) J + 2 mZ + mS, the number of classes common to all copies, and the
     flattening rank of the residual (lower bound for corrections of the shape
     (quadric in x) times (pure quadric)).
  C. Full literal expansion (every product written out, grouped corrections, monomial rows)
     for N = 80 at p = 263 and N = 122 at p = 359, compared with Q_p; total against R052.
  D. The lemma of section 37 tested on all (i, j, s), and which other traces are invariant.
  E. Explicit linear terms: for each tile the R052 formula against
     (1+m)/N p^2 + ((2m+1) w + c)/N p + c + sh  (derived in the audit file), all primes up to
     60000; crossover between N = 68 and N = 122.
Python 3 standard library only.  usage: python3 audit_r034_claude_sec35_39_pass2.py [A|B|C|D|E ...]
"""
import sys, os, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r034_claude_sec12_14_pass2 as H
from fractions import Fraction as Fr

isp = lambda q: q > 1 and all(q % d for d in range(2, int(q ** .5) + 1))
LAM = 3
TILES = {5: (1, 'S1'), 8: (4, 'Z5 Z7'), 11: (8, 'Z3 Z5 S7'), 17: (12, 'S2 S5 Z6 S12 S15'),
         20: (7, 'Z1 S4 Z5 S11 Z13 Z17'),
         32: (5, 'Z1 Z4 S9 Z15 Z19 S20 Z21 Z25 Z27 Z29'),
         44: (35, 'Z1 S3 Z7 Z11 Z15 S16 Z21 Z24 Z25 Z27 Z31 Z32 Z35 Z39'),
         59: (17, 'S2 Z3 S8 S10 Z12 Z15 Z22 Z28 Z29 S32 Z35 S39 S40 S43 Z48 Z53 S54 S55 S58'),
         68: (31, 'Z1 S4 Z5 Z9 S12 Z15 Z17 Z19 Z25 Z29 S35 Z36 Z37 Z41 Z45 Z47 Z55 S56 Z57 Z61 S64 Z65'),
         80: (1, 'S53 Z13 Z33 Z7 Z1 Z39 Z25 Z15 Z29 Z11 Z3 Z37 Z23 Z17 Z31 Z9 Z76 S36 Z5 Z35 Z20 S64 Z28 Z12 Z21 Z19'),
         122: (61, 'Z41 Z51 Z5 Z33 Z47 Z7 Z27 S86 Z25 Z111 Z43 Z9 S110 Z49 Z37 Z35 S96 Z83 Z105 S44 Z13 S90 Z29 Z119 Z45 Z55 S118 '
                   'Z53 Z57 S30 Z91 S112 Z107 Z121 Z23 S42 Z63 Z103 S108 Z101')}

def red(u, N):
    u %= N
    return u - N if u > N // 2 else u

def tile(N, lam=LAM, tiles=TILES):
    gam, sp = tiles[N]; Ts, Vs = H.parse(sp)
    gam = red(gam, N); Ts = [red(t, N) for t in Ts]; Vs = [red(v, N) for v in Vs]
    R = H.tile_rows(lam, gam, Ts, Vs)
    assert len({r % N for r in R}) == N == 2 + 3 * (len(Ts) + len(Vs)), 'not a tile'
    return gam, Ts, Vs, max(R) - min(R)

def blocks37(p, lam, gam, Ts, Vs, s):
    """The pair blocks of section 37, copy translated by s (x, z, w + s; y fixed), typed from the text.
    Returns list of (kind, xs, class) with kind in 'hub', 'Zg', 'Zww', 'Sg', 'Syy', 'Syz'."""
    inv = pow(lam, -1, p); c = lam - 1
    beta = -(lam + 1) * inv; c1 = (lam * lam - 1) * inv; c2 = (lam - 1) ** 2 * inv
    X = lambda a, b: frozenset([(0, (a + s) % p), (0, (b + s) % p)])
    y = lambda i: (1, i % p); z = lambda i: (2, (i + s) % p); w = lambda i: (3, (i + s) % p)
    C = lambda u, v: H.cls(frozenset([u, v]), p, lam)
    out = [('hub', X(0, gam), C(z(0), w(gam)))]
    for v in Vs:
        out += [('Zg', X(-lam * v, gam), C(z(lam * v), w(gam))),
                ('Zg', X(lam * v, gam), C(z(-lam * v), w(gam))),
                ('Zww', X(-lam * v, (1 - lam) * v), C(w(0), w((1 - lam) * v))),
                ('Zww', X(lam * v, (1 - lam) * v), C(w(lam * v), w((1 - lam) * v)))]
    for t in Ts:
        out += [('Sg', X(c * t, gam), C(y(beta * t), w(gam))),
                ('Syy', X(c * t, lam * t), C(y(0), y(-t))),
                ('Syz', X(c * t, (lam + 1) * t), C(y(0), z(c2 * t))),
                ('Syz', X((lam + 1) * t, lam * t), C(z(c1 * t), y(-t)))]
    return out

def analyse(N, p, lam=LAM, tiles=TILES):
    gam, Ts, Vs, w = tile(N, lam, tiles); assert p > w and (lam * (lam * lam - 1)) % p
    r = H.mechanism(p, lam, N, gam, Ts, Vs)
    J = (p - 1 - w) // N + 1; assert J == len(r['copies']), (J, len(r['copies']))
    mZ, mS = len(Vs), len(Ts); m = mZ + mS
    typed = set(); per = []
    for s in r['copies']:
        bl = blocks37(p, lam, gam, Ts, Vs, s); assert len(bl) == 1 + 4 * m
        assert all(len(xs) == 2 for _, xs, _ in bl)
        for _, xs, c in bl: typed ^= {(xs, c)}
        per.append(bl)
    same = typed == set(r['d2'])
    # shared classes: the Zww and Syy classes must not depend on the copy
    sh = [set(c for k, _, c in bl if k in ('Zww', 'Syy')) for bl in per]
    shared_ok = all(x == sh[0] for x in sh) and len(sh[0]) <= 2 * mZ + mS
    classes = {c for _, c in r['d2']}
    count = (1 + 2 * mZ + 3 * mS) * J + 2 * mZ + mS
    formula = (1 + m) * p * J + (p - N * J) * p + count
    return dict(N=N, p=p, w=w, J=J, mZ=mZ, mS=mS, m=m, ok=r['ok'], same=same, shared_ok=shared_ok,
                nsh=len(sh[0]), classes=len(classes), count=count, rank=r['rank'], formula=formula,
                total=(1 + m) * p * J + (p - N * J) * p + len(classes), gam=gam, Ts=Ts, Vs=Vs)

def nextprime(n):
    n += 1
    while not isp(n): n += 1
    return n

if __name__ == '__main__':
    modes = sys.argv[1:] or list('ABCDE')
    if 'A' in modes or 'B' in modes:
        print('A, B. block list of section 37 (typed from the text) against the residual of the run 282 implementation; R052 count')
        bad = 0
        for N in sorted(TILES):
            gam, Ts, Vs, w = tile(N)
            p0 = nextprime(max(w, 6)); ps = [p0, nextprime(p0 + N), nextprime(p0 + 3 * N)]
            for p in ps:
                d = analyse(N, p)
                fine = d['ok'] and d['same'] and d['shared_ok'] and d['classes'] <= d['count'] and d['rank'] <= d['classes']
                bad += not fine
                print('  N %3d mZ,mS %2d,%2d w %3d | p %3d J %d | identity %s blocks = residual %s shared invariant %s (%d <= %d) | '
                      'classes %3d <= R052 count %3d | flattening rank %3d | total %6d <= formula %6d'
                      % (N, d['mZ'], d['mS'], w, p, d['J'], d['ok'], d['same'], d['shared_ok'], d['nsh'], 2 * d['mZ'] + d['mS'],
                         d['classes'], d['count'], d['rank'], d['total'], d['formula']))
        # lambda = 2 tiles (remark (iii) of section 14; N = 77 from run 282 is not typed here)
        T2 = {5: (4, 'S1')}
        for p in (7, 11, 13, 29):
            d = analyse(5, p, 2, T2); bad += not (d['ok'] and d['same'] and d['shared_ok'])
        print('  lambda = 2, N = 5 (gamma 4, S1), p = 7, 11, 13, 29: same checks hold:', bad == 0)
        # negative controls: a wrong block list must be detected
        gam, Ts, Vs, w = tile(11); p = 37
        r = H.mechanism(p, LAM, 11, gam, Ts, Vs); s = r['copies'][0]
        bl = blocks37(p, LAM, gam, Ts, Vs, s)
        typed = set()
        for sc in r['copies']:
            for _, xs, c in blocks37(p, LAM, gam, Ts, Vs, sc): typed ^= {(xs, c)}
        typed ^= {(bl[3][1], bl[3][2])}
        print('  negative control (one block removed, N = 11, p = 37): blocks = residual', typed == set(r['d2']))
        print('  failures:', bad)
    if 'C' in modes:
        print('C. literal expansion with grouped corrections and monomial rows')
        for N, p in ((80, 263), (122, 359)):
            t0 = time.time(); gam, Ts, Vs, w = tile(N)
            n, bound, eq, J, ncl = H.literal(p, LAM, N, gam, Ts, Vs)
            d = analyse(N, p)
            print('  N %3d p %3d (w %d, J %d): products %6d = (1+m) p J + (p - N J) p + %d classes | equals Q_p: %s | R052 formula %6d | %.0f s'
                  % (N, p, w, J, n, ncl, eq, d['formula'], time.time() - t0))
            assert n == d['total'] <= d['formula']
    if 'D' in modes:
        print('D. lemma of section 37: invariance of trace classes under a -> a + s')
        for lam, p in ((3, 7), (3, 11), (2, 11), (4, 13), (5, 17)):
            res = {}
            for (ga, gb) in ((1, 1), (3, 3), (2, 2), (1, 2), (1, 3), (2, 3)):
                inv = True
                for i in range(p):
                    for j in range(p):
                        if ga == gb and i == j: continue
                        m0 = frozenset([(ga, i), (gb, j)])
                        for s in range(1, p):
                            if H.cls(H.translate(m0, s, p), p, lam) != H.cls(m0, p, lam): inv = False
                res['yzw'[ga - 1] + 'yzw'[gb - 1]] = inv
            print('  lambda %d p %2d: Tr invariant for all i, j, s:' % (lam, p), res)
    if 'E' in modes:
        print('E. explicit bounds: formula(p) <= (1+m)/N p^2 + L p + K with L = ((2m+1) w + c)/N, K = c + sh')
        F = {}
        for N in sorted(TILES):
            gam, Ts, Vs, w = tile(N); mZ, mS = len(Vs), len(Ts); m = mZ + mS
            c = 1 + 2 * mZ + 3 * mS; sh = 2 * mZ + mS
            L = Fr((2 * m + 1) * w + c, N); K = c + sh; viol = 0; mx = Fr(0)
            def f(p, N=N, w=w, m=m, c=c, sh=sh):
                J = (p - 1 - w) // N + 1
                return (1 + m) * p * J + (p - N * J) * p + c * J + sh
            F[N] = (f, w)
            for p in range(w + 1, 60000):
                if not isp(p) or p in (2, 3): continue
                v = f(p); lead = Fr(1 + m, N) * p * p
                if v > lead + L * p + K: viol += 1
                mx = max(mx, (v - lead) / p)
            print('  N %3d (mZ,mS %2d,%2d; w %3d; per copy/shared %2d/%2d): leading %s = %.5f, L = %.2f, K = %d | violations for primes w < p < 60000: %d | largest (formula - leading)/p: %.2f'
                  % (N, mZ, mS, w, c, sh, Fr(1 + m, N), (1 + m) / N, float(L), K, viol, float(mx)))
        f68, w68 = F[68]; f122, w122 = F[122]; f80, w80 = F[80]
        first = None; last_bad = None; wins = 0; tot = 0
        for p in range(355, 200000):
            if not isp(p): continue
            tot += 1
            if f122(p) < f68(p):
                wins += 1
                if first is None: first = p
            else: last_bad = p
        print('  N = 122 against N = 68 (R052 formulas, primes 355 <= p < 200000): first prime where N = 122 is smaller: %s; last prime where it is not: %s; smaller at %d of %d primes'
              % (first, last_bad, wins, tot))
        for p in (359, 1009, 10007, 39989, 50021, 100003):
            print('    p %6d: N = 68: %d, N = 80: %d, N = 122: %d, (p^2+1)/2 = %d' % (p, f68(p), f80(p), f122(p), (p * p + 1) // 2))

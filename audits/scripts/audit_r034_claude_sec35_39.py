#!/usr/bin/env python3
"""Auditor script for proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 35 to 39
(R051, R052, table of section 38).  Independent of r370.py, r395.py, r396.py:
the hub-and-spoke factors are typed from sections 10, 11 and the corrections
are typed from the block list of section 37 (NOT read off the residual), then
everything is expanded and compared with the covered rows of Q_p.
Python 3 standard library only.

modes:
  r051 [pmax]      R051 (tile N = 5, lambda = 3) for all primes 5 <= p <= pmax (default 67);
                   also lambda = 2 (gamma = 4) through the same code
  tiles            R052 for the tiles N = 8, 11, 17, 20, 68: windows, table columns, full check
  random [n]       random hub-and-spoke systems, lambda = 2..5, one copy: block list of section 37
  table            arithmetic of the table of section 38 and the five witness files p = 47..67
"""
import sys, os, json, random
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_r034_claude_sec28_32 as M

isp = lambda q: q > 1 and all(q % d for d in range(2, int(q ** .5) + 1))

def system(C, gam, Vs, Ts, s):
    """One hub-and-spoke system translated by s (x, z, w indices + s; y fixed).
    Returns (base products, corrections) with corrections as list of
    (kind, key, x-pair monomial, pure quadric monomial); kind 'new' or 'shared'."""
    p, lam = C.p, C.lam; inv = pow(lam, -1, p)
    c = lam - 1; beta = -(lam + 1) * inv; c1 = (lam * lam - 1) * inv; c2 = (lam - 1) ** 2 * inv
    X = lambda a: C.v('x', a + s); Y = lambda b: C.v('y', b); Z = lambda q: C.v('z', q + s); W = lambda d: C.v('w', d + s)
    A0 = {X(0) | Z(0), Y(0) | Z(gam)}; B0 = {X(gam) | W(gam), Y(0) | W(0)}
    prods = [(A0, B0)]; corr = [('new', None, X(0) | X(gam), Z(0) | W(gam))]
    for v in Vs:
        A0 ^= {X(-lam * v) | Z(lam * v), X(lam * v) | Z(-lam * v)}
        A = {X(-lam * v) | W(0), X(lam * v) | W(lam * v), Y(0) | Z((1 - lam) * v)}
        B = {X((1 - lam) * v) | W((1 - lam) * v), Y(0) | Z(lam * v), Y(v) | Z((1 - lam) * v)}
        prods.append((A, B))
        corr += [('new', None, X(-lam * v) | X(gam), Z(lam * v) | W(gam)),
                 ('new', None, X(lam * v) | X(gam), Z(-lam * v) | W(gam)),
                 ('shared', ('Z', v, 0), X(-lam * v) | X((1 - lam) * v), W(0) | W((1 - lam) * v)),
                 ('shared', ('Z', v, 1), X(lam * v) | X((1 - lam) * v), W(lam * v) | W((1 - lam) * v))]
    for t in Ts:
        A0 ^= {X(c * t) | Y(beta * t)}
        A = {X(c * t) | Y(0), X((lam + 1) * t) | Z(c1 * t), Z(c * t) | W(0)}
        B = {X(lam * t) | Y(-t), X((lam + 1) * t) | Z(c2 * t), Y(beta * t) | W(0), Z(c * t) | W(c * t)}
        prods.append((A, B))
        corr += [('new', None, X(c * t) | X(gam), Y(beta * t) | W(gam)),
                 ('shared', ('S', t), X(c * t) | X(lam * t), Y(0) | Y(-t)),
                 ('new', None, X(c * t) | X((lam + 1) * t), Y(0) | Z(c2 * t)),
                 ('new', None, X((lam + 1) * t) | X(lam * t), Z(c1 * t) | Y(-t))]
    return prods, corr

def rows_of(lam, gam, Vs, Ts):
    R = [0, gam]
    for v in Vs: R += [lam * v, (1 - lam) * v, -lam * v]
    for t in Ts: R += [(lam - 1) * t, lam * t, (lam + 1) * t]
    return R

def tr(C, q): return frozenset(C.g(q, j) for j in range(C.p))

def decomposition(p, lam, gam, Vs, Ts, shifts, drop=None):
    """Orbit products of all copies + the corrections of section 37 (shared ones
    summed over the copies).  Returns (#orbit products, #corrections, equality
    with the covered rows of Q_p, #distinct quadrics among the corrections)."""
    C = M.Ctx(p, lam); R = rows_of(lam, gam, Vs, Ts)
    prods = []; cs = []; shared = {}; covered = []
    for s in shifts:
        base, corr = system(C, gam, Vs, Ts, s)
        covered += [(r + s) % p for r in R]
        for A, B in base:
            for j in range(p): prods.append((C.gS(A, j), C.gS(B, j)))
        for kind, key, xx, q in corr:
            if kind == 'new': cs.append(({xx}, tr(C, q)))
            else:
                E = tr(C, q)
                if key in shared: assert shared[key][1] == E, 'shared quadric differs between copies'
                else: shared[key] = (set(), E)
                shared[key][0].symmetric_difference_update({xx})
    cs += [(xs, E) for xs, E in shared.values()]
    assert len(set(covered)) == len(covered), 'rows not distinct mod p'
    if drop is not None: cs = cs[:drop] + cs[drop + 1:]
    ok = M.expand(prods + cs) == C.Q(covered)
    quad = all(bin(m).count('1') == 2 for A, B in prods + cs for m in A | B)
    return len(prods), len(cs), ok and quad, len({E for _, E in cs}), len(covered)

def normalize(N, lam, gam, sp):
    out = []
    for kind, v in sp:
        cands = [u for u in (v % N, v % N - N) if u]
        f = lambda u: max(abs(r) for r in (rows_of(lam, 0, [u], []) if kind == 'Z' else rows_of(lam, 0, [], [u])))
        out.append((kind, min(cands, key=f)))
    g = gam % N
    if g > N // 2: g -= N
    return g, [u for k, u in out if k == 'Z'], [u for k, u in out if k == 'S']

TILES = {5: (1, [('S', 1)]), 8: (4, [('Z', 5), ('Z', 7)]), 11: (8, [('Z', 3), ('Z', 5), ('S', 7)]),
         17: (12, [('S', 2), ('S', 5), ('Z', 6), ('S', 12), ('S', 15)]),
         20: (7, [('Z', 1), ('S', 4), ('Z', 5), ('S', 11), ('Z', 13), ('Z', 17)]),
         68: (31, [(k[0], int(k[1:])) for k in 'Z1 S4 Z5 Z9 S12 Z15 Z17 Z19 Z25 Z29 S35 Z36 Z37 Z41 Z45 Z47 Z55 S56 Z57 Z61 S64 Z65'.split()])}

def tile_run(N, p, lam=3, tile=None, drop=None):
    gam, Vs, Ts = normalize(N, lam, *(tile or TILES[N])); R = rows_of(lam, gam, Vs, Ts)
    assert len({r % N for r in R}) == N == 2 + 3 * (len(Vs) + len(Ts)), 'not a tile'
    lo, hi = min(R), max(R); w = hi - lo; assert p > w
    J = (p - 1 - w) // N + 1; mZ, mS = len(Vs), len(Ts); m = mZ + mS
    no, nc, ok, nq, cov = decomposition(p, lam, gam, Vs, Ts, [-lo + j * N for j in range(J)], drop)
    formula = (1 + m) * p * J + (p - N * J) * p + (1 + 2 * mZ + 3 * mS) * J + 2 * mZ + mS
    total = no + (p - cov) * p + nc
    return dict(N=N, p=p, lam=lam, w=w, J=J, mZ=mZ, mS=mS, orbit=no, corr=nc, distinct=nq, total=total, formula=formula, ok=ok)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'r051':
        pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 67
        for lam, tile in ((3, (1, [('S', 1)])), (2, (4, [('S', 1)]))):
            bad = []; good = []
            for p in range(5, pmax + 1):
                if not isp(p): continue
                d = tile_run(5, p, lam, tile); T = p // 5
                r051 = (2 * T + p % 5) * p + 4 * T + 1
                fine = d['ok'] and d['total'] == d['formula'] == r051 and d['J'] == T and d['corr'] == 4 * T + 1
                (good if fine else bad).append(p)
                if lam == 3 and p in (7, 11, 43, 61): print('   lambda 3 p', p, 'total', d['total'], 'corrections', d['corr'], 'distinct quadrics', d['distinct'])
            print('lambda', lam, ': orbit products + the 4T+1 displayed corrections = covered rows of Q_p, total = R051 formula, primes:', good, 'failures:', bad)
        d = tile_run(5, 31, 3, drop=3); print('negative control (one correction dropped, p = 31): equality', d['ok'])
    elif mode == 'tiles':
        for N, ps in ((8, (19, 31, 41, 61, 71)), (11, (37, 61, 67)), (17, (41, 43, 59)), (20, (59, 61, 79)), (68, (229, 233, 307))):
            for p in ps:
                d = tile_run(N, p)
                print('N %2d mZ,mS %d,%d window %3d | p %3d J %d | orbit %5d corrections %3d (distinct quadrics %3d) | total %6d formula %6d | per copy/shared %d/%d | equality %s'
                      % (N, d['mZ'], d['mS'], d['w'], p, d['J'], d['orbit'], d['corr'], d['distinct'], d['total'], d['formula'],
                         1 + 2 * d['mZ'] + 3 * d['mS'], 2 * d['mZ'] + d['mS'], d['ok']))
        from fractions import Fraction as F
        # linear-term claim for N = 68: formula <= 23/68 p^2 + 320 p + 39 for all primes 228 < p < 20000
        w = 228; N = 68; viol = []; mx = 0
        for p in range(229, 20000):
            if not isp(p): continue
            J = (p - 1 - w) // N + 1
            f = 23 * p * J + (p - N * J) * p + 50 * J + 39
            lin = F(f - 39, 1) - F(23, 68) * p * p
            mx = max(mx, lin / p)
            if f > F(23, 68) * p * p + 320 * p + 39: viol.append(p)
        print('N = 68 bound 23/68 p^2 + 320 p + 39: violations for primes 229..20000:', viol, '| largest (formula - 39 - 23/68 p^2)/p = %.2f' % float(mx))
    elif mode == 'random':
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 200; rnd = random.Random(52); done = 0; bad = 0; sizes = set()
        while done < n:
            lam = rnd.choice((2, 3, 4, 5)); p = rnd.choice([q for q in range(7, 60) if isp(q) and (lam * (lam * lam - 1)) % q])
            gam = rnd.randrange(1, p); Vs = []; Ts = []
            for _ in range(rnd.randrange(0, 5)):
                (Vs if rnd.random() < .5 else Ts).append(rnd.randrange(1, p))
            R = [r % p for r in rows_of(lam, gam, Vs, Ts)]
            if len(set(R)) != len(R): continue
            s = rnd.randrange(p)
            no, nc, ok, nq, cov = decomposition(p, lam, gam, Vs, Ts, [s]); done += 1; sizes.add((len(Vs), len(Ts)))
            if not (ok and nc == 1 + 4 * len(Vs) + 4 * len(Ts)): bad += 1; print('FAIL', lam, p, gam, Vs, Ts, s)
        print(done, 'random systems (lambda 2..5, p < 60, random shift), residual = the 1 + 4 mZ + 4 mS blocks of section 37; failures:', bad, '| (mZ, mS) seen:', sorted(sizes))
    elif mode == 'table':
        rows = [l.split('|')[1:-1] for l in '''| 7 | 24 | 24 | 33 | 25 |
| 11 | 48 | 56 | 64 | 61 |
| 13 | 70 | 76 | 100 | 85 |
| 17 | 108 | 120 | 149 | 145 |
| 19 | 140 | 151 | 203 | 181 |
| 23 | 192 | 228 | 270 | 265 |
| 29 | 300 | 347 | 427 | 421 |
| 31 | 352 | 369 | 428 | 481 |
| 37 | 494 | 519 | 621 | 685 |
| 41 | 588 | 658 | 730 | 841 |
| 43 | 660 | 691 | 850 | 925 |
| 47 | 768 | 850 | 977 | 1105 |
| 53 | 972 | 1065 | 1260 | 1405 |
| 59 | 1200 | 1253 | 1579 | 1741 |
| 61 | 1302 | 1350 | 1574 | 1861 |
| 67 | 1564 | 1597 | 1929 | 2245 |'''.splitlines()]
        bad = []
        for p, l2, l3, f, h in ([int(t) for t in r] for r in rows):
            T = p // 5
            if not (l2 == (p // 3 + 1) * (p + 1) and f == (2 * T + p % 5) * p + 4 * T + 1 and h == (p * p + 1) // 2): bad.append(p)
        print('table of section 38, columns R050, R051 formula, (p^2+1)/2: wrong rows:', bad)
        claimed = {47: 850, 53: 1065, 59: 1253, 61: 1350, 67: 1597}
        for p, tot in claimed.items():
            d = json.load(open(os.path.join(M.WDIR, 'witness_r373_lam3_p%d.json' % p))); C = M.Ctx(d['p'], d['lambda'])
            Fs = [({C.parse(t) for t in A}, {C.parse(t) for t in B}) for A, B in d['products']]
            print('witness p', d['p'], 'lambda', d['lambda'], '| products', len(Fs), '(table %d)' % tot, '| expansion equals Q_p:', M.expand(Fs) == C.Q(),
                  '| all factors quadratic:', all(bin(m).count('1') == 2 for A, B in Fs for m in A | B))

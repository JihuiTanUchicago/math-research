#!/usr/bin/env python3
"""Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md sections 12 to 14 (R042 to R044).

New implementation (does not import the pass 1 script or any experiments/ code).  A monomial is a frozenset of
variables (group, index), group 0 = x, 1 = y, 2 = z, 3 = w.  The translation g fixes x and acts freely on
nonempty pure monomials (p prime, lambda != 0), so the orbit sum Tr(x-part * pure) is recorded as the pair
(x-part, class of the pure part), class = least translate.  Parts:

 1. tiles: every tile printed by audit_r034_claude_sec14_pass2.c or listed in the proof file is re-checked
    (N = 2 + 3m integers, distinct mod N);
 2. mechanism of R044 on the author's three instances of r376_results.txt (same gamma, spokes, representatives):
    number of copies, covered rows, x-free part 0, x-linear part = covered rows, rest of x-degree 2, and the
    rank of the (pairs) x (classes) matrix: text says 15, 53, 71;  same for the new tile N = 80;
 3. literal decompositions for one tile: orbit products + corrections (one product per orbit class that
    occurs) + monomial rows, expanded term by term and compared with Q_p; number of products compared with the
    bound in the proof of R044, (1+m) p J + (p - J N) p + (9p-3)/2.
usage: python3 audit_r034_claude_sec12_14_pass2.py [output files of audit_r034_claude_sec14_pass2.c]
"""
import sys, itertools

def setup(p, lam):
    inv = pow(lam, -1, p)
    c = lam - 1
    return dict(p=p, lam=lam, c=c, beta=-(lam + 1) * inv % p, c1=(lam * lam - 1) * inv % p, c2=c * c * inv % p)

def V(grp, i, p): return (grp, i % p)
def mono(*vs): return frozenset(vs)

def hub_spokes(p, lam, gam, Ts, Vs):
    """list of (A, B), each a list of monomials, from the formulas of sections 10, 11."""
    P = setup(p, lam); c, beta, c1, c2 = P['c'], P['beta'], P['c1'], P['c2']
    x = lambda i: V(0, i, p); y = lambda i: V(1, i, p); z = lambda i: V(2, i, p); w = lambda i: V(3, i, p)
    A0 = [mono(x(0), z(0)), mono(y(0), z(gam))]
    B0 = [mono(x(gam), w(gam)), mono(y(0), w(0))]
    out = []
    for v in Vs:
        A = [mono(x(-lam * v), w(0)), mono(x(lam * v), w(lam * v)), mono(y(0), z((1 - lam) * v))]
        B = [mono(x((1 - lam) * v), w((1 - lam) * v)), mono(y(0), z(lam * v)), mono(y(v), z((1 - lam) * v))]
        A0 += [mono(x(-lam * v), z(lam * v)), mono(x(lam * v), z(-lam * v))]
        out.append((A, B))
    for t in Ts:
        A = [mono(x(c * t), y(0)), mono(x((lam + 1) * t), z(c1 * t)), mono(z(c * t), w(0))]
        B = [mono(x(lam * t), y(-t)), mono(x((lam + 1) * t), z(c2 * t)), mono(y(beta * t), w(0)),
             mono(z(c * t), w(c * t))]
        A0.append(mono(x(c * t), y(beta * t)))
        out.append((A, B))
    return [(A0, B0)] + out

def translate(m, s, p):           # a -> a + s: x, z, w shifted, y fixed
    return frozenset((g, (i + s) % p) if g != 1 else (g, i) for g, i in m)

def gact(m, j, p, lam):           # g^j: y+1, z+1, w+lam, x fixed
    sh = (0, 1, 1, lam)
    return frozenset((g, (i + j * sh[g]) % p) for g, i in m)

def cls(pure, p, lam):
    return min(tuple(sorted(gact(pure, j, p, lam))) for j in range(p))

def orbit_sum_classes(prods, p, lam):
    """dict: (xs, class) present with coefficient 1 in sum_j g^j sum A B; also the list of x-free terms."""
    tot = set(); cache = {}
    for A, B in prods:
        for a in A:
            for b in B:
                if a & b: continue
                m = a | b
                xs = frozenset(v for v in m if v[0] == 0); pure = m - xs
                if not pure: raise SystemExit('term without pure part')
                if pure not in cache: cache[pure] = cls(pure, p, lam)
                tot ^= {(xs, cache[pure])}
    return tot

def tile_rows(lam, gam, Ts, Vs):
    return [0, gam] + [r for t in Ts for r in ((lam - 1) * t, lam * t, (lam + 1) * t)] + \
           [r for v in Vs for r in (lam * v, (1 - lam) * v, -lam * v)]

def parse(sp):
    sp = sp.split()
    return [int(s[1:]) for s in sp if s[0] == 'S'], [int(s[1:]) for s in sp if s[0] == 'Z']

def gf2_rank(rows):
    basis = {}
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h not in basis: basis[h] = v; break
            v ^= basis[h]
    return len(basis)

def mechanism(p, lam, N, gam, Ts, Vs, maxcopies=None):
    R = tile_rows(lam, gam, Ts, Vs)
    assert len(R) == N and len({r % N for r in R}) == N, 'not a tile'
    lo, hi = min(R), max(R)
    copies = []; s = -lo
    while s + hi <= p - 1: copies.append(s); s += N
    if maxcopies: copies = copies[:maxcopies]
    base = hub_spokes(p, lam, gam, Ts, Vs)
    prods = [([translate(m, s, p) for m in A], [translate(m, s, p) for m in B]) for s in copies for A, B in base]
    tot = orbit_sum_classes(prods, p, lam)
    rows = sorted(r + s for s in copies for r in R)
    assert len(set(rows)) == len(rows) and all(0 <= a <= p - 1 for a in rows)
    target = {(frozenset([(0, a)]), cls(frozenset([(1, 0), (2, a), (3, a)]), p, lam)) for a in rows}
    deg = lambda t: len(t[0])
    ok = (not any(deg(t) == 0 for t in tot)) and {t for t in tot if deg(t) == 1} == target \
         and all(deg(t) <= 2 for t in tot)
    d2 = [t for t in tot if deg(t) == 2]
    cid = {}; mat = {}
    for xs, c in d2:
        mat[xs] = mat.get(xs, 0) | (1 << cid.setdefault(c, len(cid)))
    assert all(len(c) == 2 for c in cid)          # corrections are invariant pure quadrics
    assert len(cid) <= (9 * p - 3) // 2
    return dict(copies=copies, rows=rows, ok=ok, rank=gf2_rank(mat.values()), classes=len(cid), pairs=len(mat),
                prods=prods, d2=d2, lo=lo, hi=hi, m=len(Ts) + len(Vs))

def expand(F, G):
    out = set()
    for a in F:
        for b in G:
            if not (a & b): out ^= {a | b}
    return out

def literal(p, lam, N, gam, Ts, Vs):
    r = mechanism(p, lam, N, gam, Ts, Vs)
    products = []
    for A, B in r['prods']:
        for j in range(p):
            products.append(([gact(m, j, p, lam) for m in A], [gact(m, j, p, lam) for m in B]))
    byclass = {}
    for xs, c in r['d2']: byclass.setdefault(c, []).append(xs)
    for c, xss in byclass.items():
        products.append((list(xss), [gact(frozenset(c), j, p, lam) for j in range(p)]))
    unc = [a for a in range(p) if a not in r['rows']]
    for a in unc:
        for b in range(p):
            products.append(([frozenset([(0, a), (1, b)])], [frozenset([(2, (a + b) % p), (3, (a + lam * b) % p)])]))
    tot = set()
    for F, G in products:
        assert all(len(m) == 2 for m in F) and all(len(m) == 2 for m in G)
        tot ^= expand(F, G)
    Q = {frozenset([(0, a), (1, b), (2, (a + b) % p), (3, (a + lam * b) % p)]) for a in range(p) for b in range(p)}
    J = len(r['copies']); m = r['m']
    bound = (1 + m) * p * J + (p - J * N) * p + (9 * p - 3) // 2
    assert p - J * N <= N + r['hi'] - r['lo']
    return len(products), bound, tot == Q, J, len(byclass)

if __name__ == '__main__':
    print('1. tiles (N = 2 + 3m integers distinct mod N)')
    tiles3 = {5: (3, 'S3'), 8: (4, 'Z5 Z7'), 11: (8, 'Z3 Z5 S7'), 17: (12, 'S2 S5 Z6 S12 S15'),
              20: (7, 'Z1 S4 Z5 S11 Z13 Z17'),
              32: (5, 'Z1 Z4 S9 Z15 Z19 S20 Z21 Z25 Z27 Z29'),
              44: (35, 'Z1 S3 Z7 Z11 Z15 S16 Z21 Z24 Z25 Z27 Z31 Z32 Z35 Z39'),
              59: (17, 'S2 Z3 S8 S10 Z12 Z15 Z22 Z28 Z29 S32 Z35 S39 S40 S43 Z48 Z53 S54 S55 S58'),
              68: (31, 'Z1 S4 Z5 Z9 S12 Z15 Z17 Z19 Z25 Z29 S35 Z36 Z37 Z41 Z45 Z47 Z55 S56 Z57 Z61 S64 Z65'),
              # found by the auditor (audit_r034_claude_sec14_pass2.c), not in the proof file:
              80: (1, 'S53 Z13 Z33 Z7 Z1 Z39 Z25 Z15 Z29 Z11 Z3 Z37 Z23 Z17 Z31 Z9 Z76 S36 Z5 Z35 Z20 S64 Z28 Z12 Z21 Z19'),
              122: (61, 'Z41 Z51 Z5 Z33 Z47 Z7 Z27 S86 Z25 Z111 Z43 Z9 S110 Z49 Z37 Z35 S96 Z83 Z105 S44 Z13 S90 Z29 Z119 Z45 Z55 S118 '
                        'Z53 Z57 S30 Z91 S112 Z107 Z121 Z23 S42 Z63 Z103 S108 Z101')}
    for fn in sys.argv[1:]:    # tile lines of the C program: "lambda L N n ... gamma g spokes ..."
        for line in open(fn):
            if 'TILE' not in line: continue
            f = line.split(); lam = int(f[1]); N = int(f[3]); gam = int(f[f.index('gamma') + 1])
            Ts, Vs = parse(' '.join(f[f.index('spokes') + 1:]))
            R = tile_rows(lam, gam, Ts, Vs)
            print('   from the C program: lambda', lam, 'N', N, 'tile:', len(R) == N == len({r % N for r in R}))
    for N, (gam, sp) in tiles3.items():
        Ts, Vs = parse(sp); R = tile_rows(3, gam, Ts, Vs)
        print('   lambda 3 N %2d m %2d: %s, coefficient (1+m)/(2+3m) = %.5f, hi - lo = %d'
              % (N, len(Ts) + len(Vs), len(R) == N == len({r % N for r in R}), (1 + len(Ts) + len(Vs)) / N, max(R) - min(R)))
    print('2. mechanism (author instances: text says copies 3, 6, 5 and ranks 15, 53, 71)')
    for p, N in ((61, 8), (101, 11), (197, 20)):
        gam, sp = tiles3[N]; Ts, Vs = parse(sp); r = mechanism(p, 3, N, gam, Ts, Vs)
        print('   p %3d N %2d copies %d rows covered %d orbit products %d identity %s rank %d (pairs %d, classes %d)'
              % (p, N, len(r['copies']), len(r['rows']), len(r['prods']) * p, r['ok'], r['rank'], r['pairs'], r['classes']))
    for N, primes in ((80, (401, 499)), (122, (523, 647))):
        gam, sp = tiles3[N]; Ts, Vs = parse(sp)
        # representatives of the spoke parameters in (-N/2, N/2] to shorten the range
        red = lambda t: t - N if t > N // 2 else t
        Ts2, Vs2 = [red(t) for t in Ts], [red(v) for v in Vs]
        R = tile_rows(3, gam, Ts2, Vs2); assert len({r % N for r in R}) == N
        for p in primes:
            r = mechanism(p, 3, N, gam, Ts2, Vs2)
            print('   new tile N %d (m %d), p %d: hi - lo = %d, copies %d rows covered %d orbit products per orbit %d identity %s rank %d'
                  % (N, r['m'], p, r['hi'] - r['lo'], len(r['copies']), len(r['rows']), len(r['prods']), r['ok'], r['rank']))
    print('3. literal decompositions (every product multiplied out, sum compared with Q_p)')
    for p, N in ((29, 5), (31, 5), (37, 8), (43, 8), (53, 8), (61, 8), (67, 11)):
        gam, sp = tiles3[N]; Ts, Vs = parse(sp)
        n, bound, eq, J, nc = literal(p, 3, N, gam, Ts, Vs)
        print('   p %2d tile N %2d: copies %d, products %d (corrections %d) <= bound of the proof %d: %s; sum equals Q_p: %s'
              % (p, N, J, n, nc, bound, n <= bound, eq))
    # control: drop the hub addition of one spoke -> identity must fail
    gam, sp = tiles3[8]; Ts, Vs = parse(sp)
    base = hub_spokes(61, 3, gam, Ts, Vs); base[0] = (base[0][0][:-1], base[0][1])
    tot = orbit_sum_classes(base, 61, 3)
    print('   control (one hub addition removed): x-linear part has', sum(1 for t in tot if len(t[0]) == 1), 'classes instead of 8')

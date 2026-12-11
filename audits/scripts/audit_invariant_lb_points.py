#!/usr/bin/env python3
"""Second AI audit, run 160: papers/invariant_lower_bound.tex, Sections 5-7.
(1) Lemma 'pts': triangle configuration with random multipliers, all primes 3 <= p < 200, lambda = 2..5, every g.
(2) target slopes after normalizing the three small slopes to {0,1,infinity} (exact, over Q).
(3) entropies of the weighted grids of r361b_results.txt, re-evaluated; injectivity of the target.
(4) the unproved step |E_{N+N0}| <= |E|^{N0} |E_N| of Lemma 'types' (exact integers).
(5) six-point configuration of Remark 1.
Usage: python3 audit_invariant_lb_points.py   (standard library only)"""
import random, itertools, math, re, os
from fractions import Fraction as Fr
random.seed(1600)
INF = 'inf'

def setting_modp(p, forms, g):
    lg = forms[g]
    e = next(c for c in itertools.product(range(p), repeat=2) if (lg[0]*c[0]+lg[1]*c[1]) % p == 1)
    h = next(c for c in itertools.product(range(p), repeat=2) if (lg[0]*c[0]+lg[1]*c[1]) % p == 0 and c != (0, 0))
    ks = [k for k in range(4) if k != g]
    mu = [(forms[k][0]*e[0]+forms[k][1]*e[1]) % p for k in ks]
    nu = [(forms[k][0]*h[0]+forms[k][1]*h[1]) % p for k in ks]
    return mu, nu

def lemma_pts(p, forms, g):
    mu, nu = setting_modp(p, forms, g)
    inv = lambda x: pow(x, p-2, p)
    # coordinates (r1, r2) on the plane; r3 = -(nu1 r1 + nu2 r2)/nu3
    r3 = lambda x: (-(nu[0]*x[0]+nu[1]*x[1])*inv(nu[2])) % p
    rk = [lambda x: x[0], lambda x: x[1], r3]
    tau = lambda x: (mu[0]*x[0]+mu[1]*x[1]+mu[2]*r3(x)) % p
    d1, d2 = (0, 1), (1, 0)                      # kernels of r1, r2
    d3 = (nu[1], (-nu[0]) % p); assert r3(d3) == 0
    al, be = d3[1], d3[0]                        # d3 = al*d1 + be*d2
    v = [(0, 0), (0, al), ((-be) % p, 0)]
    for f in rk: assert len(set(f(x) for x in v)) == 2
    assert len(set(tau(x) for x in v)) == 3
    m = int(math.floor(math.log(p, 3) + 1e-12))
    while 3**(m+1) <= p: m += 1
    while 3**m > p: m -= 1
    target = (p**(1-math.log(2, 3)))/3
    best = 0
    for attempt in range(200):
        lam = [random.randrange(p) for _ in range(m)]
        seen = {}; P = []
        for eps in itertools.product(range(3), repeat=m):
            x = (sum(l*v[t][0] for l, t in zip(lam, eps)) % p, sum(l*v[t][1] for l, t in zip(lam, eps)) % p)
            if tau(x) not in seen: seen[tau(x)] = 1; P.append(x)
        mx = max(len(set(f(x) for x in P)) for f in rk)
        assert mx <= 2**m
        best = max(best, len(P)/mx)
        if 2*len(P) >= 3**m: break
    else:
        raise AssertionError(('no good multiplier', p, g))
    assert len(P)/mx >= target - 1e-12
    return len(P)/mx, target

def slopes(lam, g):
    """exact: forms on the plane over Q; slope of a form A*i + B*j is B/A (INF if A = 0)."""
    forms = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(1), Fr(1)), (Fr(1), Fr(lam))]
    lg = forms[g]
    # e, h over Q
    if lg[0] != 0: e = (1/lg[0], Fr(0)); h = (-lg[1], lg[0])
    else: e = (Fr(0), 1/lg[1]); h = (Fr(1), Fr(0))
    ks = [k for k in range(4) if k != g]
    mu = [forms[k][0]*e[0]+forms[k][1]*e[1] for k in ks]
    nu = [forms[k][0]*h[0]+forms[k][1]*h[1] for k in ks]
    # coordinates (r1, r2); r3 = -(nu1 r1 + nu2 r2)/nu3
    F = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (-nu[0]/nu[2], -nu[1]/nu[2])]
    T = (mu[0]+mu[2]*F[2][0], mu[1]+mu[2]*F[2][1])
    sl = lambda f: INF if f[0] == 0 else f[1]/f[0]
    s = [sl(f) for f in F]; t = sl(T)
    # Moebius map sending s[0], s[1], s[2] to 0, 1, infinity: cross ratio
    def cr(x, a, b, c):
        def d(u, w):
            if u == INF and w == INF: raise ZeroDivisionError
            if u == INF: return ('i', 1)
            if w == INF: return ('i', -1)
            return ('f', u-w)
        n1, n2, d1, d2 = d(x, a), d(b, c), d(x, c), d(b, a)
        val = Fr(1); inf = 0
        for q, sgn in ((n1, 1), (n2, 1), (d1, -1), (d2, -1)):
            if q[0] == 'i': inf += sgn; val *= q[1] if sgn == 1 else Fr(1, q[1])
            else: val = val*q[1] if sgn == 1 else val/q[1]
        assert inf == 0
        return val
    return cr(t, s[0], s[1], s[2])

def orbit6(s):
    return {s, 1-s, 1/s, 1-1/s, 1/(1-s), s/(s-1)}

def H(weights):
    tot = sum(weights); return -sum(w/tot*math.log(w/tot) for w in weights if w)

if __name__ == '__main__':
    primes = [p for p in range(3, 200) if all(p % q for q in range(2, int(p**.5)+1))]
    worst = 9
    for p in primes:
        for lam in (2, 3, 4, 5):
            if lam % p in (0, 1): continue
            for g in range(4):
                got, tgt = lemma_pts(p, [(1, 0), (0, 1), (1, 1), (1, lam % p)], g)
                worst = min(worst, got/tgt)
    print('(1) Lemma pts: all primes < 200, lambda 2..5, g 1..4: least (found ratio)/(claimed bound) =', round(worst, 3))
    for lam in range(2, 9):
        ss = [slopes(lam, g) for g in range(4)]
        ok = all(s in orbit6(Fr(1-lam)) for s in ss)
        print('(2) lambda', lam, 'normalized target slopes for g = 1..4:', [str(s) for s in ss], 'in orbit of 1-lambda:', ok)
        assert ok
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'experiments', 'a-strength', 'r361b_results.txt')
    txt = open(path).read()
    for mobj in re.finditer(r'lambda (\d+) grid (\S+) integer weights \(sum (\d+)\): (\{.*?\})', txt):
        lam = int(mobj.group(1)); w = eval(mobj.group(4))
        img = lambda f: list(collect(w, f).values())
        def collect(w, f):
            d = {}
            for pt, x in w.items(): d[f(pt)] = d.get(f(pt), 0) + x
            return d
        tgt = collect(w, lambda q: q[0]+(lam-1)*q[1])
        inj = len(tgt) == len(w)
        hs = [H(img(lambda q: q[0])), H(img(lambda q: q[1])), H(img(lambda q: q[0]+lam*q[1]))]
        h = H(list(w.values()))
        ratio = h/max(hs)
        print('(3) lambda', lam, 'grid', mobj.group(2), 'sum of weights', sum(w.values()), 'points', len(w), 'target injective', inj,
              'H:', [round(x, 6) for x in hs], round(h, 6), 'ratio %.5f exponent %.5f' % (ratio, 2-1/ratio))
        assert inj
    # (4) multinomial growth
    def M(N, w, N0):
        r = math.factorial(N)
        for x in w: r //= math.factorial(x*N//N0)
        return r
    bad = 0; cnt = 0
    for trial in range(400):
        k = random.randrange(2, 7); w = [random.randrange(1, 9) for _ in range(k)]; N0 = sum(w)
        for t in range(1, 12):
            cnt += 1
            if M((t+1)*N0, w, N0) > k**N0 * M(t*N0, w, N0): bad += 1
            # sharper: ratio <= exp(N0 * H(w))
            if M((t+1)*N0, w, N0) * math.prod(x**x for x in w) > N0**N0 * M(t*N0, w, N0): bad += 1   # exact form of e^{N0 h}
    print('(4) |E_{N+N0}| <= |E|^{N0} |E_N| and <= e^{N0 h} |E_N|:', cnt, 'cases, violations', bad)
    assert bad == 0
    S = [(0, 1), (0, 3), (1, 0), (1, 3), (3, 0), (3, 1)]
    print('(5) six points: sizes of x, y, x+y, x-y:', [len(set(f(a, b) for a, b in S)) for f in
          (lambda a, b: a, lambda a, b: b, lambda a, b: a+b, lambda a, b: a-b)],
          '; x-y distinct mod p for p >= 7:', all(len(set((a-b) % p for a, b in S)) == 6 for p in primes if p >= 7),
          '; mod 5:', len(set((a-b) % 5 for a, b in S)))
    # (6) INVARIANT_LOWER_BOUND.md, round 348: the two searched configurations
    for lam, A, B, Sset, m0, g0 in ((2, (0, 2, 6, 8), (0, 1, 2, 3), (2, 6, 8, 12), 4, 10), (3, (0, 3, 6), (0, 1, 2), (3, 6, 9), 3, 7)):
        G = [(i, j) for i in A for j in B if i+lam*j in Sset]
        sizes = [len(set(f(i, j) for i, j in G)) for f in (lambda i, j: i, lambda i, j: j, lambda i, j: i+lam*j, lambda i, j: i+(lam-1)*j)]
        print('(6) lambda', lam, 'points', len(G), 'sizes of i, j, i+lam j, target:', sizes, 'exponent %.4f' % (2-math.log(m0)/math.log(g0)),
              'constant 1/%g' % (6*2*g0/m0))
        assert sizes == [m0, m0, m0, g0] and len(G) == g0
    # (7) round 352: seven weighted points, lambda >= 3
    for lam in (3, 4, 5, 9):
        pts = [(0, 1), (0, 2), (lam, 0), (lam, 1), (lam, 2), (2*lam, 0), (2*lam, 1)]
        w = dict(zip(pts, (94, 94, 107, 355, 107, 121.5, 121.5)))
        def col(f):
            d = {}
            for q, x in w.items(): d[f(q)] = d.get(f(q), 0) + x
            return list(d.values())
        hs = [H(col(lambda q: q[0])), H(col(lambda q: q[1])), H(col(lambda q: q[0]+lam*q[1]))]
        ht = H(col(lambda q: q[0]+(lam-1)*q[1]))
        assert len(col(lambda q: q[0]+(lam-1)*q[1])) == 7
        print('(7) lambda', lam, 'entropies', [round(x, 6) for x in hs], 'target', round(ht, 6), 'ratio %.5f' % (ht/max(hs)), 'exponent %.5f' % (2-max(hs)/ht))
    # (8) R037 step 5: base-7 digits in the six-point set
    for k in (1, 2, 3):
        pts = []
        for dig in itertools.product(S, repeat=k):
            a = sum(d[0]*7**t for t, d in enumerate(dig)); b = sum(d[1]*7**t for t, d in enumerate(dig))
            pts.append((-2*a, a+b))
        p = next(q for q in range(7**k, 7**k+200) if all(q % r for r in range(2, int(q**.5)+1)))
        sz = [len(set(f(i, j) % p for i, j in pts)) for f in (lambda i, j: i, lambda i, j: j, lambda i, j: i+2*j, lambda i, j: i+j)]
        print('(8) k', k, 'p', p, 'sizes of i, j, i+2j, i+j mod p:', sz)
        assert sz[3] == 6**k and max(sz[:3]) <= 3**k
    print('ALL CHECKS PASSED')

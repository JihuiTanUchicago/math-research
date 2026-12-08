"""Round 1514: exact certificate for C1409 at nu = 2 on all s in [0, 1/2]. Each profile (counts prof[k][x] of patterns S of
   size k with X_S = x, from r1514_profiles.c) gives g(s) = (1 - s^3/2)^2 - sum prof[k][x] 2^(-x) s^k (1 - s)^(6 - k), a
   polynomial with rational coefficients. g >= 0 on [0, 1/2] is checked exactly: real roots of g in [0, 1/2] are isolated
   by sympy (exact rational intervals) and g is evaluated at rational points between consecutive roots and at the ends."""
import gzip, sys
import sympy as sp
s = sp.symbols('s')
target = sp.expand((1 - s ** 3 / 2) ** 2)
basis = [[sp.expand(sp.Rational(1, 2 ** x) * s ** k * (1 - s) ** (6 - k)) for x in range(4)] for k in range(7)]
polys = set()
for line in gzip.open(sys.argv[1], 'rt'):
    v = list(map(int, line.split()))
    if not v:
        continue
    prof = [v[4 * k:4 * k + 4] for k in range(7)]
    f = sum(prof[k][x] * basis[k][x] for k in range(7) for x in range(4) if prof[k][x])
    g = sp.Poly(sp.expand(target - f), s)
    polys.add(tuple(g.all_coeffs()))
print("distinct polynomials:", len(polys))
bad = 0
zero = 0
half = sp.Rational(1, 2)
for co in polys:
    g = sp.Poly(list(co), s)
    if g.is_zero:
        zero += 1
        continue
    roots = [r for r in g.intervals() if r[0][1] >= 0 and r[0][0] <= half]
    pts = [sp.Integer(0), half]
    for (a, b), m in roots:
        pts += [sp.Rational(a), sp.Rational(b)]
    pts = sorted(set(p for p in pts if 0 <= p <= half))
    tests = pts + [(pts[i] + pts[i + 1]) / 2 for i in range(len(pts) - 1)]
    if min(g.eval(p) for p in tests) < 0:
        bad += 1
print("identically zero: %d; negative somewhere on [0, 1/2]: %d" % (zero, bad))

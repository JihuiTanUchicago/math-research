"""Round 1620 (R662 / F341): test of the split strategy for C1478 on all two-slice forms with 3 x 3 slices
(x/y-coordinates {0,1,2}, z-coordinates c, c1 outside):
  (I1) x/y part: sum over v in {0,1,2} of (a - a(S - v)) <= 2 a;
  (I2) z part:   sum over g in {c, c1} of (a - a(S - g)) <= a,
       equivalently prod over g of P_p(z_g = 0) <= p(0) for p(z) proportional to 2^(-rank M_z) (z in F2^2);
  (I3) per-member: for every z != 0, the single-slice bound of R659 on M_z (x/y part <= 2 f(rank M_z)).
Also the weaker averaged statement (I1') sum over v in {0,1,2} of (a - a(S - v)) <= 2 a holds? (same as I1)."""
import math, sys
sys.path.insert(0, '.')
from r1619_pencil import a_closed, rk

def f(r): return 1 - math.log2(1 + 2.0 ** (-r))

def _main():
    stats = {'I1': [0, 0.0], 'I2': [0, 0.0], 'I3': [0, 0.0]}; n = 0
    for mb in range(1 << 9):
        M = [[mb >> (3 * i + j) & 1 for j in range(3)] for i in range(3)]
        for nb in range(1 << 9):
            N = [[nb >> (3 * i + j) & 1 for j in range(3)] for i in range(3)]
            full = [0, 1, 2]
            A = a_closed(M, N, full, True, True)
            if A < 1e-12: continue
            n += 1
            xy = sum(A - a_closed(M, N, [u for u in full if u != v], True, True) for v in full)
            zz = (A - a_closed(M, N, full, False, True)) + (A - a_closed(M, N, full, True, False))
            for key, val, bound in (('I1', xy, 2 * A), ('I2', zz, A)):
                stats[key][1] = max(stats[key][1], val / bound)
                if val > bound + 1e-9: stats[key][0] += 1
            MN = [[M[i][j] ^ N[i][j] for j in range(3)] for i in range(3)]
            for Q in (M, N, MN):
                r = rk(Q, full)
                if r == 0: continue
                loss = sum(f(r) - f(rk(Q, [u for u in full if u != v])) for v in full)
                stats['I3'][1] = max(stats['I3'][1], loss / (2 * f(r)))
                if loss > 2 * f(r) + 1e-9: stats['I3'][0] += 1
    print('forms', n)
    for k, (bad, worst) in stats.items():
        print(k, 'violations', bad, 'max ratio to bound', round(worst, 4))

if __name__ == '__main__':
    _main()

def i2_three(rng, trials=3000, n=3):
    """(I2) for k = 3 slices on n x n matrices: prod over g of P_p(z_g = 0) <= p(0), p(z) ~ 2^(-rank M_z)."""
    import itertools
    from r1594_apexfactor import rank2
    bad = 0; worst = 0.0; fkg_fail = 0
    for _ in range(trials):
        Ms = [[rng.randrange(1 << n) for _ in range(n)] for _ in range(3)]
        w = {}
        for z in itertools.product((0, 1), repeat=3):
            rows = [0] * n
            for g in range(3):
                if z[g]: rows = [rows[i] ^ Ms[g][i] for i in range(n)]
            w[z] = 2.0 ** (-rank2(rows, n))
        Z = sum(w.values()); p = {z: w[z] / Z for z in w}
        prod = 1.0
        for g in range(3):
            prod *= sum(p[z] for z in p if z[g] == 0)
        worst = max(worst, prod / p[(0, 0, 0)])
        bad += prod > p[(0, 0, 0)] + 1e-12
        for z in p:
            for y in p:
                lo = tuple(a & b for a, b in zip(z, y)); hi = tuple(a | b for a, b in zip(z, y))
                if p[lo] * p[hi] < p[z] * p[y] - 1e-12: fkg_fail += 1; break
            else: continue
            break
    return bad, worst, fkg_fail

if __name__ == '__main__':
    import random as _r
    b, wst, ff = i2_three(_r.Random(16200))
    print('(I2, k = 3 slices, 3 x 3) violations', b, 'of 3000; max ratio', round(wst, 4), '; FKG lattice condition fails in', ff, 'instances')

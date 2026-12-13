"""Auditor script, run 207 second unit (audit pass 46), 2026-12-13.  python3 audit_r1685_r1704_pass46_adv.py
Independent re-run of table 560.2 (R733): largest planted advantage of (-1)^f over GF(2) polynomials f of degree <= D in the
edge variables of K_n; null = uniform graph, planted = a uniform k-set K with all edges inside K set to 1.
Truth tables are Python integers (bit x = value at graph x), so Adv needs 1 + C(n,k) popcounts.
Explicit degree-2 candidates (MAJ3 = e_2 of three edges on a matching, triangle, star, path), then steepest-ascent hill
climbing over single-monomial flips from small random supports (n = 6 only)."""
import itertools, random, sys
from fractions import Fraction
def setup(n, k):
    E = list(itertools.combinations(range(n), 2)); m = len(E); N = 1 << m
    var = []
    for i in range(m):
        t = 0; blk = ((1 << (1 << i)) - 1) << (1 << i); per = 1 << (i + 1)
        for s in range(0, N, per): t |= blk << s
        var.append(t)
    full = (1 << N) - 1
    Ks = []
    for K in itertools.combinations(range(n), k):
        msk = full
        for i, e in enumerate(E):
            if e[0] in K and e[1] in K: msk &= var[i]
        Ks.append(msk)
    return E, m, N, var, full, Ks
def adv(tt, N, Ks, kk):
    null = Fraction(N - 2 * tt.bit_count(), N); sz = N >> kk
    pl = sum(Fraction(sz - 2 * (tt & M).bit_count(), sz) for M in Ks) / len(Ks)
    return abs(pl - null)
def maj3(var, full, idx):
    a, b, c = (var[i] for i in idx)
    return (a & b) ^ (a & c) ^ (b & c)
def run(n, k, D, restarts, seed):
    E, m, N, var, full, Ks = setup(n, k); kk = k * (k - 1) // 2; rng = random.Random(seed)
    rho = Fraction(kk * 2, n * (n - 1))
    mons = []; names = []
    for dg in range(1, D + 1):
        for S in itertools.combinations(range(m), dg):
            t = full
            for i in S: t &= var[i]
            mons.append(t); names.append('.'.join('%d%d' % E[i] for i in S))
    best = Fraction(0); bestpoly = None
    for r in range(restarts):
        tt = 0; sup = set()
        for i in rng.sample(range(len(mons)), rng.choice((1, 1, 2, 3, 4, 6))): tt ^= mons[i]; sup ^= {i}      # small supports, as R733 recommends
        cur = adv(tt, N, Ks, kk)
        while True:
            bi = -1; bv = cur
            for i, t in enumerate(mons):
                v = adv(tt ^ t, N, Ks, kk)
                if v > bv: bv = v; bi = i
            if bi < 0: break
            tt ^= mons[bi]; cur = bv; sup ^= {bi}
        if cur > best: best = cur; bestpoly = ' + '.join(names[i] for i in sorted(sup))
    print('   maximizer found (monomials as products of edges ij):', bestpoly)
    return best, rho, len(mons)
if __name__ == '__main__':
    for n, k in ((6, 3), (7, 3)):
        E, m, N, var, full, Ks = setup(n, k); kk = 3; rho = Fraction(2 * kk, n * (n - 1))
        ix = lambda e: E.index(e)
        cands = {'single edge': var[0], 'MAJ3 on a matching 01, 23, 45': maj3(var, full, (ix((0, 1)), ix((2, 3)), ix((4, 5)))),
                 'MAJ3 on a triangle 01, 02, 12': maj3(var, full, (ix((0, 1)), ix((0, 2)), ix((1, 2)))),
                 'MAJ3 on a star 01, 02, 03': maj3(var, full, (ix((0, 1)), ix((0, 2)), ix((0, 3)))),
                 'MAJ3 on a path 01, 12, 23': maj3(var, full, (ix((0, 1)), ix((1, 2)), ix((2, 3))))}
        for name, tt in cands.items():
            a = adv(tt, N, Ks, kk); print('n = %d k = %d: %-32s Adv = %s = %.4f = %.4f rho' % (n, k, name, a, float(a), float(a / rho)))
        sys.stdout.flush()
    for n, k, D, rs in ((6, 3, 2, 40), (6, 3, 3, 4)):
        b, rho, nm = run(n, k, D, rs, 1693 + D)
        print('n = %d k = %d D = %d: hill climbing best %s = %.4f = %.4f rho (%d restarts, steepest ascent over %d monomials)' % (n, k, D, b, float(b), float(b / rho), rs, nm)); sys.stdout.flush()

"""Round 1506: the cubic of r1506_rule.py where no pivot satisfies C1405; check C1404 (on-D domination by 1 + Bin(nu-1, s^3))
   for each pivot and C1403 itself."""
import itertools, random, sys
sys.path.insert(0, 'experiments/s41')
from r1504_onD import mat, rk, max_families
from r1502_cubic import binom_tail
from r1506_rule import analyse

random.seed(1506)
for trial in range(320):
    n = 8 if trial < 220 else 9
    mons = random.sample(list(itertools.combinations(range(n), 3)), random.choice([2, 3, 4, 6, 8]))
    allp = list(itertools.combinations(range(n), 2))
    Q = random.sample(allp, random.choice([0, 1, 3, 6, 10]))
    nu, fams = max_families(mons)
    pivots = sorted({m for f in fams for m in f})
    res = {p: analyse(mons, Q, n, p) for p in pivots}
    if any(ok for ok, _ in res.values()):
        continue
    print("trial %d, n = %d, nu = %d, monomials %s, Q %s" % (trial, n, nu, mons, Q))
    for (i, j, k) in pivots:
        piv = (1 << i) | (1 << j) | (1 << k)
        rest = [x for x in range(n) if not piv >> x & 1]
        worst = 9.0
        for st in range(1, 11):
            s = 0.05 * st
            PX = [0.0] * (n + 3)
            for sub in range(1 << len(rest)):
                Tp = sum(1 << rest[t] for t in range(len(rest)) if sub >> t & 1)
                T = Tp | piv
                X = rk(mat(mons, Q, n, T), T, n) // 2
                sz = bin(Tp).count('1')
                PX[X] += s ** sz * (1 - s) ** (len(rest) - sz)
            for jj in range(1, nu + 1):
                b = binom_tail(nu - 1, s ** 3, jj - 1)
                if b > 0:
                    worst = min(worst, sum(PX[jj:]) / b)
        print("  pivot %s: C1404 min ratio %.4f" % ((i, j, k), worst))
    H = {}
    for T in range(1 << n):
        key = (bin(T).count('1'), rk(mat(mons, Q, n, T), T, n) // 2)
        H[key] = H.get(key, 0) + 1
    worst = 9.0
    for st in range(1, 11):
        s = 0.05 * st
        P = [0.0] * (n + 2)
        for (sz, x), c in H.items():
            P[x] += c * s ** sz * (1 - s) ** (n - sz)
        for jj in range(1, nu + 1):
            b = binom_tail(nu, s ** 3, jj)
            if b > 0:
                worst = min(worst, sum(P[jj:]) / b)
    print("  C1403 min ratio %.4f" % worst)

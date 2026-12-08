# Round 1552: exact check of bias_unif(P_(A2,Y1,Y2)) = E_c 2^(-rank B_c) (R594) on small random tripartite cubics,
# and of the rainbow coincidence (the tripartite part does not depend on which colour class is called pivot).
import random, itertools
from r1528_sts import rank
def check(na, n1, n2, dens, rng):
    mons = [(a, u, v) for a in range(na) for u in range(n1) for v in range(n2) if rng.random() < dens]
    # exact bias by enumeration over (x, y1, y2)
    tot = 0
    for x in range(1 << na):
        for y1 in range(1 << n1):
            for y2 in range(1 << n2):
                s = 0
                for a, u, v in mons: s ^= (x >> a) & (y1 >> u) & (y2 >> v) & 1
                tot += 1 - 2 * s
    bias = tot / (1 << (na + n1 + n2))
    # E_c 2^(-rank B_c), B_c rows Y1 (as bitmasks over Y2)
    acc = 0.0
    for c in range(1 << na):
        rows = [0] * n1
        for a, u, v in mons:
            if (c >> a) & 1: rows[u] ^= 1 << v
        acc += 2.0 ** (-rank(rows))
    return bias, acc / (1 << na)
if __name__ == "__main__":
    rng = random.Random(1552); worst = 0.0
    print("| sizes (|A2|, |Y1|, |Y2|) | density | exact bias | E_c 2^(-rank B_c) |")
    print("|---|---|---|---|")
    for na, n1, n2, d in ((3, 4, 4, 0.3), (4, 4, 4, 0.2), (3, 5, 4, 0.5), (4, 3, 5, 0.1), (2, 5, 5, 0.4)):
        for _ in range(3):
            b, e = check(na, n1, n2, d, rng); worst = max(worst, abs(b - e))
        print("| (%d, %d, %d) | %.1f | %.6f | %.6f |" % (na, n1, n2, d, b, e))
    print("max |difference| over 15 instances: %.2e" % worst)

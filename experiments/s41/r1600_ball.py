"""Round 1600 (R643): the Bernoulli(p) measure (p <= 1/2) of a Hamming ball of radius r is maximal at the
all-zeros center, so it is at most P(Bin(n,p) <= r). Exact enumeration over all centers, n <= 10."""
from math import comb

def ball(n, p, center, r):
    tot = 0.0
    for g in range(1 << n):
        if bin(g ^ center).count('1') <= r:
            k = bin(g).count('1')
            tot += p ** k * (1 - p) ** (n - k)
    return tot

def _main():
    bad = 0; cases = 0
    for n in (6, 8, 10):
        for p in (0.1, 0.2, 0.35, 0.5):
            for r in range(0, n):
                b0 = sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(r + 1))
                worst = max(ball(n, p, c, r) for c in range(1 << n)) if n <= 8 else max(ball(n, p, (1 << w) - 1, r) for w in range(n + 1))
                cases += 1
                if worst > b0 + 1e-12: bad += 1
    print('R643 ball check: cases', cases, 'violations', bad)
    for p in (0.1, 0.2, 0.3, 0.5):
        print('p', p, 'n = 200, beta = 0.15: P(Bin <= beta n) =', '%.3g' % sum(comb(200, k) * p ** k * (1 - p) ** (200 - k) for k in range(31)))

if __name__ == '__main__':
    _main()

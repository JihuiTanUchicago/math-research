# Lemma BIN-DIFF check: for B = Bin(M, p), x = Mp + z sigma, the normalized j-th forward difference
#   Q_j = |Delta^j Pr[B = x]| / max_{0<=i<=j} Pr[B = x + i] * (sigma / (1 + |z| + sqrt(j)))^j
# should satisfy Q_j <= C^j with a modest C, uniformly for j up to 40. Arbitrary precision via mpmath (200 digits).
import mpmath as mp
mp.mp.dps = 200

def pmf(M, p, x):
    return mp.binomial(M, x) * mp.mpf(p) ** x * (1 - mp.mpf(p)) ** (M - x)

for M in [10**4, 10**6]:
    p = 0.5
    sg = mp.sqrt(M * p * (1 - p))
    for z in [0, 1, 3]:
        x0 = int(M * p + z * sg)
        worst = 0
        rows = []
        for j in [1, 2, 4, 8, 16, 24, 32, 40]:
            vals = [pmf(M, p, x0 + i) for i in range(j + 1)]
            d = sum((-1) ** (j - i) * mp.binomial(j, i) * vals[i] for i in range(j + 1))
            Q = abs(d) / max(vals) * (sg / (1 + abs(z) + mp.sqrt(j))) ** j
            c = float(Q ** (mp.mpf(1) / j)) if Q > 0 else 0.0
            rows.append(f"j={j}:C={c:.3f}")
            worst = max(worst, c)
        print(f"M={M} sigma={float(sg):.1f} z={z}: " + " ".join(rows) + f"  max C={worst:.3f}")

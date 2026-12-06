# Round 1099: Monte Carlo check of the block-restriction lemma: for an LTF g = [w.x + v.a >= theta] with k blocks of
# length L (one live variable per block, everything else uniform), Pr[g|R non-constant] <= C k^2 / sqrt(L).
# Weight families: gaussian, heavy-tailed (Cauchy), geometric within blocks (worst case for LO), and x-heavy.
import random, math
def trial(rnd, k, L, T, fam):
    if fam == 'gauss': v = [[rnd.gauss(0, 1) for _ in range(L)] for _ in range(k)]; w = [rnd.gauss(0, 1) for _ in range(T)]
    elif fam == 'cauchy': v = [[math.tan(math.pi * (rnd.random() - 0.5)) for _ in range(L)] for _ in range(k)]; w = [0.0] * T
    elif fam == 'geom': v = [[2.0 ** (-j) for j in range(L)] for _ in range(k)]; w = [0.0] * T
    else: v = [[rnd.gauss(0, 1) for _ in range(L)] for _ in range(k)]; w = [rnd.gauss(0, 10) for _ in range(T)]
    theta = sum(sum(r) for r in v) / 2 + sum(w) / 2  # threshold at the mean (hardest place)
    live = [rnd.randrange(L) for _ in range(k)]
    S = sum(wi for wi in w if rnd.random() < 0.5)
    D = 0.0
    for i in range(k):
        for j in range(L):
            if j == live[i]: D += abs(v[i][j]); continue
            if rnd.random() < 0.5: S += v[i][j]
    lo = S + sum(min(0, v[i][live[i]]) for i in range(k)); hi = S + sum(max(0, v[i][live[i]]) for i in range(k))
    return lo < theta <= hi
rnd = random.Random(7); out = []
for fam in ('gauss', 'cauchy', 'geom', 'xheavy'):
    for k in (1, 2, 4):
        row = []
        for L in (16, 64, 256, 1024):
            n = 4000 if L <= 256 else 1500
            p = sum(trial(rnd, k, L, 32, fam) for _ in range(n)) / n
            row.append(f"L={L}: p={p:.4f}, p*sqrt(L)/k^2={p*math.sqrt(L)/k**2:.3f}")
        out.append(f"{fam} k={k}: " + "; ".join(row)); print(out[-1], flush=True)
open('r1099_out.txt', 'w').write("\n".join(out) + "\n")

# Round 1546: restricted uniform bias E_S |bias_unif(P_S)| (S q-random, q = 2p) for cubics with known small r3 (sum of R terms x_a Q_a)
# versus high-r3 cubics; evidence for a quantitative null half of C1417 (restricted bias about exp(-c r3)).
import math, random
import numpy as np
p = math.exp(-2); q = 2 * p
def ubias(mons, idx):
    k = len(idx)
    if k == 0: return 1.0
    pos = {v: i for i, v in enumerate(idx)}
    X = np.arange(1 << k, dtype=np.int64); val = np.zeros(1 << k, dtype=np.int64)
    for mon in mons:
        if all(v in pos for v in mon):
            t = np.ones(1 << k, dtype=np.int64)
            for v in mon: t &= (X >> pos[v]) & 1
            val ^= t
    return float(np.mean(1 - 2 * val))
def restricted(mons, N, T, rng, qq=q):
    acc = 0.0
    for _ in range(T):
        while True:
            S = [i for i in range(N) if rng.random() < qq]
            if len(S) <= 22: break
        acc += abs(ubias(mons, S))
    return acc / T
def lowrank(N, R, rng):
    # P = sum_(i < R) x_i Q_i, Q_i random quadratic forms (each pair present with prob 1/2) on coordinates R..N-1
    mons = set()
    for i in range(R):
        for a in range(R, N):
            for b in range(a + 1, N):
                if rng.random() < 0.5:
                    m = (i, a, b)
                    mons ^= {m}
    return sorted(mons)
if __name__ == "__main__":
    rng = random.Random(1546); N = 60; T = 150
    print("| cubic (N = 60) | r3 upper bound | E_S |bias_unif(P_S)| (q = 0.271) |")
    print("|---|---|---|")
    for R in (1, 2, 4, 8, 16, 30):
        mons = lowrank(N, R, rng)
        print("| sum_(i<%d) x_i Q_i, Q_i random | %d | %.4f |" % (R, 2 * R, restricted(mons, N, T, rng)))
    rnd = set()
    while len(rnd) < 3 * N: rnd.add(tuple(sorted(rng.sample(range(N), 3))))
    print("| random cubic, density 3 | high | %.4f |" % restricted(sorted(rnd), N, T, rng))
    dense = [m for m in __import__('itertools').combinations(range(N), 3) if rng.random() < 0.5]
    print("| random dense cubic (each triple w.p. 1/2) | high | %.4f |" % restricted(dense, N, T, rng))

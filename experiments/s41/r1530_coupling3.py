# Round 1530: coupling bound for any degree: |bias_p(P)| <= E_S |bias_unif(P|_S)|, S a q-random set, q = 2p.
# Compares exact p-bias, the coupling bound and the CUBIC-BIAS bound, and tracks E_S |bias_unif(P|_S)| as N grows.
import numpy as np, math, random, itertools, sys
from r1528_sts import sigma as sts_sigma, rank
p = math.exp(-2); q = 2 * p; s = 2 * p * (1 - p); ps = p * p / (p * p + (1 - p) ** 2); pi0 = 2 * ps * (1 - ps)
def ubias(mons, idx):
    k = len(idx)
    if k == 0: return 1.0
    if k > 24: raise SystemExit("too large")
    pos = {v: i for i, v in enumerate(idx)}
    X = np.arange(1 << k, dtype=np.int64)
    val = np.zeros(1 << k, dtype=np.int64)
    for mon in mons:
        if all(v in pos for v in mon):
            t = np.ones(1 << k, dtype=np.int64)
            for v in mon: t &= (X >> pos[v]) & 1
            val ^= t
    return float(np.mean(1 - 2 * val))
def pbias(mons, N):
    X = np.arange(1 << N, dtype=np.int64)
    w = np.zeros(1 << N)
    pc = np.zeros(1 << N, dtype=np.int64)
    for i in range(N): pc += (X >> i) & 1
    pr = (p ** pc) * ((1 - p) ** (N - pc))
    val = np.zeros(1 << N, dtype=np.int64)
    for mon in mons:
        t = np.ones(1 << N, dtype=np.int64)
        for v in mon: t &= (X >> v) & 1
        val ^= t
    return float(np.sum(pr * (1 - 2 * val)))
def coupling(mons, N, T, rng):
    acc = []
    for _ in range(T):
        while True:
            S = [i for i in range(N) if rng.random() < q]
            if len(S) <= 23: break
        acc.append(abs(ubias(mons, S)))
    a = np.array(acc); return a.mean(), a.std() / math.sqrt(T)
def cubic_sigma(mons, N, h):
    rows = {}
    for mon in mons:
        if len(mon) != 3: continue
        for i in range(3):
            c = mon[i]; a, b = [mon[j] for j in range(3) if j != i]
            if h[c]:
                rows[a] = rows.get(a, 0) ^ (1 << b); rows[b] = rows.get(b, 0) ^ (1 << a)
    return rank([rows.get(j, 0) for j in range(N) if h[j]])
def cubicbias_bound(mons, N, T, rng):
    acc = 0.0
    for _ in range(T):
        h = [1 if rng.random() < s else 0 for _ in range(N)]
        acc += (1 - pi0) ** (cubic_sigma(mons, N, h) / 2)
    return acc / T
def triangles(n):
    E = {e: i for i, e in enumerate(itertools.combinations(range(n), 2))}
    return [(E[(a, b)], E[(a, c)], E[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)], len(E)
def sts(m):
    G = 1 << m
    L = sorted({tuple(sorted((a, b, a ^ b))) for a in range(1, G) for b in range(1, G) if a != b})
    return [tuple(v - 1 for v in l) for l in L], G - 1
def randcubic(N, dens, rng):
    M = int(dens * N); out = set()
    while len(out) < M: out.add(tuple(sorted(rng.sample(range(N), 3))))
    return sorted(out)
if __name__ == "__main__":
    rng = random.Random(1530)
    print("Table A (exact p-bias available)")
    print("| polynomial | N | monomials | |bias_p| exact | coupling bound E_S|b_u(P_S)| (+- se) | CUBIC-BIAS bound sqrt(E_h(1-pi0)^(sigma/2)) |")
    print("|---|---|---|---|---|---|")
    cases = [("triangle parity K_6",) + triangles(6), ("triangle parity K_7",) + triangles(7), ("STS m=4",) + sts(4)]
    for d in (1, 3):
        cases.append(("random cubic N=20 dens %d" % d, randcubic(20, d, rng), 20))
    for name, mons, N in cases:
        b = pbias(mons, N); c, se = coupling(mons, N, 2000, rng); cb = math.sqrt(cubicbias_bound(mons, N, 2000, rng))
        print("| %s | %d | %d | %.4f | %.4f (%.4f) | %.4f |" % (name, N, len(mons), abs(b), c, se, cb))
    print()
    print("Table B (coupling bound as N grows)")
    print("| family | parameter | N | E|S| | E_S|b_u(P_S)| | se |")
    print("|---|---|---|---|---|---|")
    for n in (8, 10, 12):
        mons, N = triangles(n); c, se = coupling(mons, N, 300, rng)
        print("| triangle parity | n=%d | %d | %.1f | %.4f | %.4f |" % (n, N, q * N, c, se))
    for m in (5, 6):
        mons, N = sts(m); c, se = coupling(mons, N, 300, rng)
        print("| STS | m=%d | %d | %.1f | %.4f | %.4f |" % (m, N, q * N, c, se))
    for N in (40, 60, 70):
        mons = randcubic(N, 3, rng); c, se = coupling(mons, N, 300, rng)
        print("| random cubic dens 3 | N=%d | %d | %.1f | %.4f | %.4f |" % (N, N, q * N, c, se))

# Round 1555: exact check of SPARSE-CUBIC: |bias_p P| <= (1 - q^3/4)^t, t = size of a 3-separated pivot family
# (pivots pairwise at distance >= 3 in the primal graph), q = 2p, for small random bounded-degree cubics.
import random, math, itertools
import numpy as np
def exact_bias(mons, N, p):
    X = np.arange(1 << N, dtype=np.int64)
    pc = np.zeros(1 << N, dtype=np.int64)
    for i in range(N): pc += (X >> i) & 1
    pr = (p ** pc) * ((1 - p) ** (N - pc))
    val = np.zeros(1 << N, dtype=np.int64)
    for m in mons:
        t = np.ones(1 << N, dtype=np.int64)
        for v in m: t &= (X >> v) & 1
        val ^= t
    return float(np.sum(pr * (1 - 2 * val)))
def separated(mons, N):
    adj = [set() for _ in range(N)]
    for m in mons:
        for a in m:
            for b in m:
                if a != b: adj[a].add(b)
    alive = set(i for i in range(N) if adj[i]); t = 0
    while alive:
        a = min(alive); t += 1
        ball = {a} | adj[a]
        for b in list(adj[a]): ball |= adj[b]
        alive -= ball
    return t
if __name__ == "__main__":
    rng = random.Random(1555)
    print("| N | monomials | t (3-separated pivots) | p | exact |bias_p| | bound (1 - q^3/4)^t | ok |")
    print("|---|---|---|---|---|---|---|")
    bad = 0
    for N, M in ((14, 5), (16, 6), (18, 6), (20, 7), (20, 10)):
        mons = set()
        while len(mons) < M: mons.add(tuple(sorted(rng.sample(range(N), 3))))
        mons = sorted(mons); t = separated(mons, N)
        for p in (math.exp(-2), 0.25, 0.45):
            q = 2 * p; b = abs(exact_bias(mons, N, p)); bd = (1 - q ** 3 / 4) ** t
            ok = b <= bd + 1e-12; bad += not ok
            print("| %d | %d | %d | %.3f | %.5f | %.5f | %s |" % (N, M, t, p, b, bd, "yes" if ok else "NO"))
    print("violations: %d" % bad)

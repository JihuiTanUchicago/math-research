# Round 1543: SPLIT-PIVOT functional Psi = E (1 - q1p^2/2)^(rank M_h[T,T]/2), S1 of density p, h uniform in S1, T = complement of S1,
# q1p = p/(1 - p); compared with the sparse functional (R574) on the same cubics.
import math, random, itertools
from r1528_sts import rank
from r1542_avgdel import phi
p = math.exp(-2); qq = p / (1 - p); base = 1 - qq * qq / 2
def psi(mons, N, T, rng):
    acc = 0.0; rk = 0
    for _ in range(T):
        S1 = set(i for i in range(N) if rng.random() < p)
        H = set(i for i in S1 if rng.random() < 0.5)
        rows = {}
        for mon in mons:
            if any(v in S1 and v not in H for v in mon): pass
            for i in range(3):
                c = mon[i]; a, b = [mon[j] for j in range(3) if j != i]
                if c in H and a not in S1 and b not in S1:
                    rows[a] = rows.get(a, 0) ^ (1 << b); rows[b] = rows.get(b, 0) ^ (1 << a)
        r = rank(list(rows.values())); rk += r
        acc += base ** (r / 2)
    return acc / T, rk / T
if __name__ == "__main__":
    rng = random.Random(1543)
    print("| cubic | n | N | mean rank M_h[T,T] | rank/N | Psi (SPLIT-PIVOT bound on bias^2) | sparse functional Phi (R574) | ln(Psi)/N |")
    print("|---|---|---|---|---|---|---|---|")
    for n in (12, 16, 20, 24):
        E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}; N = len(E)
        tri = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        rnd = set()
        while len(rnd) < 3 * N: rnd.add(tuple(sorted(rng.sample(range(N), 3))))
        for name, mons in (("triangle parity", tri), ("random cubic, density 3", sorted(rnd))):
            ps, rk = psi(mons, N, 60, rng); ph = phi(mons, N, set(), 60, rng)
            print("| %s | %d | %d | %.1f | %.3f | %.4g | %.4g | %.5f |" % (name, n, N, rk, rk / N, ps, ph, math.log(ps) / N))

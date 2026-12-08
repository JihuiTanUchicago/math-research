# Round 1542: null functional with directions avoiding E(K): Phi(D_K) = E 2^(-rank(sum_(g in h) C_g)[S,S]/2), h uniform in S - E(K).
import math, random, itertools
from r1528_sts import rank
p = math.exp(-2)
def phi(mons, N, nodir, T, rng):
    acc = 0.0
    for _ in range(T):
        S = []; H = set()
        for i in range(N):
            u = rng.random()
            if u < 2 * p:
                S.append(i)
                if i not in nodir and rng.random() < 0.5: H.add(i)
        Ss = set(S); rows = {}
        for mon in mons:
            if all(v in Ss for v in mon):
                for i in range(3):
                    c = mon[i]; a, b = [mon[j] for j in range(3) if j != i]
                    if c in H:
                        rows[a] = rows.get(a, 0) ^ (1 << b); rows[b] = rows.get(b, 0) ^ (1 << a)
        acc += 2 ** (-rank(list(rows.values())) / 2)
    return acc / T
if __name__ == "__main__":
    rng = random.Random(1542)
    print("| cubic | n | k | Phi(all directions) | E_K Phi(D_K) | ratio | (1 + 3q)^(C(k,2)/2) |")
    print("|---|---|---|---|---|---|---|")
    for n, k in ((16, 3), (20, 4), (24, 4)):
        E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}; N = len(E)
        tri = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        rnd = set()
        while len(rnd) < 3 * N: rnd.add(tuple(sorted(rng.sample(range(N), 3))))
        for name, mons in (("triangle parity", tri), ("random cubic, density 3", sorted(rnd))):
            a = phi(mons, N, set(), 120, rng); b = 0.0
            for _ in range(8):
                K = rng.sample(range(n), k); EK = {idx[tuple(sorted(e))] for e in itertools.combinations(K, 2)}
                b += phi(mons, N, EK, 30, rng) / 8
            print("| %s | %d | %d | %.3g | %.3g | %.2f | %.1f |" % (name, n, k, a, b, b / a, (1 + 6 * p) ** (k * (k - 1) / 4)))

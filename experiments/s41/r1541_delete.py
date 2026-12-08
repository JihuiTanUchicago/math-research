# Round 1541: effect of deleting E(K) on the sparse functional E 2^(-rank M_h[S,S]/2) for cubics in edge variables.
# Compares null functional, planted functional (S' = S - E(K)), and the worst-case factor E_K 2^(L_K/2) of RANK-DELETION.
import math, random, itertools
from r1528_sts import rank
p = math.exp(-2)
def functional(mons, N, forbid, T, rng):
    acc = 0.0
    for _ in range(T):
        S = []; H = set()
        for i in range(N):
            if i in forbid: continue
            u = rng.random()
            if u < p: S.append(i); H.add(i)
            elif u < 2 * p: S.append(i)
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
    rng = random.Random(1541)
    print("| cubic | n | k | null functional | planted functional (E_K) | ratio | worst-case factor log2 E_K 2^(L_K/2) |")
    print("|---|---|---|---|---|---|---|")
    for n, k in ((16, 3), (20, 4), (24, 4)):
        E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}; N = len(E)
        tri = [(idx[(a, b)], idx[(a, c)], idx[(b, c)]) for a, b, c in itertools.combinations(range(n), 3)]
        rnd = set()
        while len(rnd) < 3 * N: rnd.add(tuple(sorted(rng.sample(range(N), 3))))
        for name, mons in (("triangle parity", tri), ("random cubic, density 3", sorted(rnd))):
            deg = [0] * N
            for m in mons:
                for v in m: deg[v] += 1
            T = 120
            nul = functional(mons, N, set(), T, rng)
            pl = 0.0; fac = []
            for _ in range(8):
                K = rng.sample(range(n), k); EK = {idx[tuple(sorted(e))] for e in itertools.combinations(K, 2)}
                pl += functional(mons, N, EK, T // 4, rng) / 8
                fac.append(sum(2 + 2 * deg[g] for g in EK) / 2)
            mx = max(fac); lf = mx + math.log2(sum(2 ** (f - mx) for f in fac) / len(fac))
            print("| %s | %d | %d | %.3g | %.3g | %.2f | %.1f |" % (name, n, k, nul, pl, pl / nul if nul > 0 else float('nan'), lf))

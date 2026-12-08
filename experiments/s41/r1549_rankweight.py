# Round 1549: rank-weight ratio min over nonzero c in F2^(A2) of rank M_c[Y,Y]/|c| for random cubics and a random pivot set A.
import random, itertools, math
from r1528_sts import rank
def slices(mons, A, Y):
    Aset = set(A); Ys = set(Y); B = set()
    for m in mons:
        inA = [v for v in m if v in Aset]
        if len(inA) >= 2: B |= set(inA)
    A2 = [a for a in A if a not in B]
    pos = {y: i for i, y in enumerate(Y)}
    C = {a: {} for a in A2}
    for m in mons:
        inA = [v for v in m if v in Aset]
        if len(inA) == 1 and inA[0] in C:
            u, v = [w for w in m if w not in Aset]
            d = C[inA[0]]
            d[pos[u]] = d.get(pos[u], 0) ^ (1 << pos[v]); d[pos[v]] = d.get(pos[v], 0) ^ (1 << pos[u])
    return A2, C, len(Y)
def ratio(A2, C, ny):
    best = None; tot = 0.0
    for mask in range(1, 1 << len(A2)):
        rows = [0] * ny
        for i, a in enumerate(A2):
            if mask >> i & 1:
                for r, v in C[a].items(): rows[r] ^= v
        rk = rank(rows); w = bin(mask).count('1')
        val = rk / w; best = val if best is None else min(best, val)
    return best
if __name__ == "__main__":
    rng = random.Random(1549)
    print("| N | density | alpha | mean |A| | mean |A2| | min over trials of min_c rank M_c / |c| | mean of min_c rank M_c / |c| |")
    print("|---|---|---|---|---|---|---|")
    for N, dens, alpha in ((40, 3, 0.25), (60, 3, 0.2), (60, 6, 0.15), (80, 3, 0.15)):
        res = []; As = []; A2s = []
        for _ in range(20):
            mons = set()
            while len(mons) < dens * N: mons.add(tuple(sorted(rng.sample(range(N), 3))))
            A = [i for i in range(N) if rng.random() < alpha]
            Y = [i for i in range(N) if i not in set(A)]
            A2, C, ny = slices(sorted(mons), A, Y)
            if len(A2) == 0 or len(A2) > 14: continue
            As.append(len(A)); A2s.append(len(A2)); res.append(ratio(A2, C, ny))
        print("| %d | %d | %.2f | %.1f | %.1f | %.2f | %.2f |" % (N, dens, alpha, sum(As)/len(As), sum(A2s)/len(A2s), min(res), sum(res)/len(res)))

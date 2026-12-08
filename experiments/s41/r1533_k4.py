# Round 1533: SPARSE-VDC functional for the 4-clique parity (degree 6, four uniform directions in S).
# M(e, f) = sum over 4-cliques C in S containing e, f of det_F2 [h_j(g)] (g in C - {e, f}, j = 1..4).
import math, random, itertools, sys
from r1528_sts import rank
p = math.exp(-2)
def det4(rows):
    # rows: list of 4 ints (4-bit), determinant over F2 = rank == 4
    return 1 if rank(list(rows)) == 4 else 0
def sample(n, rng):
    S = {}; hb = {}
    for e in itertools.combinations(range(n), 2):
        if rng.random() < 2 * p:
            S[e] = len(S); hb[e] = rng.getrandbits(4)
    adj = [set() for _ in range(n)]
    for (a, b) in S: adj[a].add(b); adj[b].add(a)
    rows = [0] * len(S); ncl = 0
    for a in range(n):
        for b in adj[a]:
            if b <= a: continue
            common = sorted(x for x in adj[a] & adj[b] if x > b)
            for i, c in enumerate(common):
                for d in common[i + 1:]:
                    if d not in adj[c]: continue
                    ncl += 1
                    E = [(a, b), (a, c), (a, d), (b, c), (b, d), (c, d)]
                    for x in range(6):
                        for y in range(x + 1, 6):
                            rest = [hb[E[z]] for z in range(6) if z not in (x, y)]
                            if det4(rest):
                                ex, ey = S[E[x]], S[E[y]]
                                rows[ex] ^= 1 << ey; rows[ey] ^= 1 << ex
    return len(S), ncl, rank(rows)
if __name__ == "__main__":
    rng = random.Random(1533)
    print("| n | samples | mean |S| | mean #4-cliques in S | mean rank M[S,S] | rank/|S| | ln E 2^(-rank/2) | bound on |bias|: (E)^(1/16) |")
    print("|---|---|---|---|---|---|---|---|")
    for n, T in ((30, 20), (50, 20), (70, 12), (90, 8), (110, 5)):
        res = [sample(n, rng) for _ in range(T)]
        mS = sum(r[0] for r in res) / T; mc = sum(r[1] for r in res) / T; mr = sum(r[2] for r in res) / T
        mx = max(-r[2] / 2 * math.log(2) for r in res)
        lE = mx + math.log(sum(math.exp(-r[2] / 2 * math.log(2) - mx) for r in res) / T)
        print("| %d | %d | %.0f | %.0f | %.1f | %.3f | %.2f | %.4g |" % (n, T, mS, mc, mr, mr / mS, lE, math.exp(lE / 16)))
        sys.stdout.flush()

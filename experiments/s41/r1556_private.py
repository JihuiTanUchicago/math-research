# Round 1556: PRIVATE-PIVOT check: random pivot set, good pivots = chosen pivots with a witness monomial {a,u,v} whose u, v are private
# (no other chosen pivot adjacent) and no chosen pivot adjacent to a; verify rank M_c >= 2|c| for all c and |bias_p P| <= (1 - q^3/4)^|G|.
import random, math
import numpy as np
from r1528_sts import rank
from r1555_sparsecheck import exact_bias
def good_pivots(mons, N, A):
    adj = [set() for _ in range(N)]
    for m in mons:
        for a in m:
            for b in m:
                if a != b: adj[a].add(b)
    Aset = set(A); G = []
    for a in A:
        if adj[a] & Aset: continue
        for m in mons:
            if a in m:
                u, v = [x for x in m if x != a]
                if not ((adj[u] | adj[v]) & (Aset - {a})): G.append(a); break
    return G, adj
def rank_weight_ok(mons, N, G):
    Gs = set(G); Y = [i for i in range(N) if i not in Gs]; pos = {y: i for i, y in enumerate(Y)}
    C = {a: [0] * len(Y) for a in G}
    for m in mons:
        inG = [x for x in m if x in Gs]
        if len(inG) == 1:
            a = inG[0]; u, v = [x for x in m if x != a]
            C[a][pos[u]] ^= 1 << pos[v]; C[a][pos[v]] ^= 1 << pos[u]
    for mask in range(1, 1 << len(G)):
        rows = [0] * len(Y)
        for i, a in enumerate(G):
            if mask >> i & 1:
                for r in range(len(Y)): rows[r] ^= C[a][r]
        if rank(rows) < 2 * bin(mask).count('1'): return False
    return True
if __name__ == "__main__":
    rng = random.Random(1556); bad = 0; rows_out = []
    print("| N | monomials | Delta | |G| | rank-weight holds | p | exact |bias| | (1 - q^3/4)^|G| |")
    print("|---|---|---|---|---|---|---|---|")
    for N, M in ((16, 10), (18, 14), (20, 16), (20, 24)):
        mons = set()
        while len(mons) < M: mons.add(tuple(sorted(rng.sample(range(N), 3))))
        mons = sorted(mons)
        best = []
        for _ in range(200):
            A = [i for i in range(N) if rng.random() < 0.15]
            G, adj = good_pivots(mons, N, A)
            if len(G) > len(best): best = G
        Delta = max(len(s) for s in adj)
        rw = rank_weight_ok(mons, N, best)
        for p in (math.exp(-2), 0.45):
            q = 2 * p; b = abs(exact_bias(mons, N, p)); bd = (1 - q ** 3 / 4) ** len(best)
            ok = rw and b <= bd + 1e-12; bad += not ok
            print("| %d | %d | %d | %d | %s | %.3f | %.5f | %.5f |" % (N, M, Delta, len(best), rw, p, b, bd))
    print("violations: %d" % bad)

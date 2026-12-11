# Audit run 147 (R775 (i)): the cyclic form C_L of dimension d = L with B(e_i, e_(i+1)) = e_i (indices mod L), all
# other mixed values 0, has arcs e_1 -> e_2 -> ... -> e_L -> e_1. This script computes R_2, the arc graph on R_2,
# its shortest directed cycle and the rank of N over F2, for L = 3..8. No code shared with the C program.
import sys
def run(L):
    d = L; bee = {}
    for i in range(L):
        j = (i + 1) % L; bee[(i, j)] = bee[(j, i)] = 1 << i
    def B(x, y):
        r = 0
        for i in range(d):
            if (x >> i) & 1:
                for j in range(d):
                    if (y >> j) & 1: r ^= (1 << i) if i == j else bee.get((i, j), 0)
        return r
    def rank(vs):
        piv = {}; k = 0
        for v in vs:
            while v:
                h = v.bit_length()
                if h not in piv: piv[h] = v; k += 1; break
                v ^= piv[h]
        return k
    R2 = [x for x in range(1 << d) if rank([B(x, 1 << j) for j in range(d)]) <= 2]   # column rank of M_x
    arcs = {x: [y for y in R2 if y != x and B(x, y) == x] for x in R2}
    best = None                                  # shortest directed cycle by BFS from every vertex
    for s in R2:
        dist = {s: 0}; q = [s]
        while q:
            u = q.pop(0)
            for v in arcs[u]:
                if v == s: best = min(best or 99, dist[u] + 1)
                elif v not in dist: dist[v] = dist[u] + 1; q.append(v)
    N = [sum(1 << k for k, y in enumerate(R2) if B(x, y) == x) for x in R2]
    print("L = d = %d: R_2 = %s, shortest cycle %s, rank N = %d of %d" % (L, R2, best, rank(N), len(R2)))
for L in range(3, 9): run(L)

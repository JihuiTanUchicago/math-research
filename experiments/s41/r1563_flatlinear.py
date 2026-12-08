"""Round 1563: exact check of the diagonal-block identity behind R606 FLAT-LINEAR.

For a matching (c_j, d_j) of C and D with G_R[c_j, d_j] = 1, rows
A_j = {a : ac_j in S, U[a,d_j] = 1, V[a,d_j] = 0} and columns
B_j = {b : bd_j in S, bc_j in S, V[b,c_j] = 1, U[b,c_j] = 0} (ad_j in S is implied by U[a,d_j] = 1)
of F (indexed (a,c_j), (b,d_j)) equal G_L[A_j, B_j] exactly.
Also reports min_j sizes and rank F against the lower bound max_j rank G_L[A_j, B_j].
"""
import random, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big

def instance(m, p, q, rng):
    A = list(range(m)); B = list(range(m, 2 * m)); C = list(range(m)); D = list(range(m, 2 * m))
    GL = {(a, b): rng.random() < p for a in A for b in B}
    GR = {(c, d): rng.random() < p for c in C for d in D}
    S = {(x, y): rng.random() < q for x in range(2 * m) for y in range(2 * m)}
    U = {e: S[e] and rng.random() < 0.5 for e in S}
    V = {e: S[e] and rng.random() < 0.5 for e in S}
    def F(a, c, b, d):
        return S[(a, c)] and S[(b, d)] and GL[(a, b)] and GR[(c, d)] and ((U[(a, d)] and V[(b, c)]) != (V[(a, d)] and U[(b, c)]))
    return A, B, C, D, GL, GR, S, U, V, F

rng = random.Random(1563)
bad = 0; checked = 0; out = []
for m in (4, 6, 8):
    for _ in range(30):
        A, B, C, D, GL, GR, S, U, V, F = instance(m, 0.5, 0.5, rng)
        best = 0
        for j in range(m):
            c, d = C[j], D[j]
            if not GR[(c, d)]:
                continue
            Aj = [a for a in A if S[(a, c)] and U[(a, d)] and not V[(a, d)]]
            Bj = [b for b in B if S[(b, d)] and S[(b, c)] and V[(b, c)] and not U[(b, c)]]
            for a in Aj:
                for b in Bj:
                    checked += 1
                    if F(a, c, b, d) != GL[(a, b)]:
                        bad += 1
            rows = []
            for a in Aj:
                x = 0
                for i, b in enumerate(Bj):
                    if GL[(a, b)]:
                        x |= 1 << i
                rows.append(x)
            best = max(best, rank_big(rows))
        rows = []
        cols = [(b, d) for b in B for d in D]
        for a in A:
            for c in C:
                x = 0
                for i, (b, d) in enumerate(cols):
                    if F(a, c, b, d):
                        x |= 1 << i
                rows.append(x)
        rF = rank_big(rows)
        if rF < best:
            bad += 1
        out.append((m, best, rF))
print('entries checked', checked, 'failures', bad)
for m in (4, 6, 8):
    L = [(b, r) for mm, b, r in out if mm == m]
    print('m=%d mean block lower bound %.2f  mean rank F %.2f' % (m, sum(b for b, _ in L) / len(L), sum(r for _, r in L) / len(L)))
